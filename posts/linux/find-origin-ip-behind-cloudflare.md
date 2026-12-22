---
title: "Find the real IP behind Cloudflare and close the proxy bypass"
description: "How a server's origin IP leaks through TXT, MX and extra DNS records even with the Cloudflare proxy on, and how to lock the origin so only Cloudflare can reach it."
date: "2026-12-27T10:00:00+01:00"
categories: ["linux"]
tags: ["Cloudflare", "DNS", "Security", "Firewall"]
---

Putting a site behind the orange cloud only helps if nobody can reach the origin server directly. The proxy hides your IP, filters bad traffic and rate-limits the floods, but every one of those benefits disappears the moment an attacker learns the real IP and talks to it straight. On one hosting setup I looked at recently the origin IP was sitting in plain sight in a DNS record, and the firewall happily accepted connections from anything that was not Cloudflare. Here is how an origin IP leaks, how to confirm the server answers off-proxy, and how to shut both holes.

The examples use `example.com`, placeholder hostnames and the documentation IP ranges (`203.0.113.0/24`, `198.51.100.0/24`), not any real server.

## Why the origin IP is the whole game

With the proxy on, a visitor resolves `example.com` to a Cloudflare IP, the request hits Cloudflare, and Cloudflare forwards it to your origin over a connection the visitor never sees. The attacker's problem is finding that origin IP. If they do, they can:

- hit the site directly on the IP and skip the WAF, rate limiting and bot rules entirely,
- aim a DDoS at the origin instead of at Cloudflare's network,
- probe other services on the box (SSH, mail, panels) that were never meant to be public.

So the first thing worth doing against your own infrastructure is trying to find that IP the way an attacker would. Most of the time you do not need anything clever: the IP is published in a DNS record that was never proxied.

## Check the TXT records first

This is the easiest leak and the one people forget. SPF records spell out the IPs allowed to send mail for the domain, and very often one of them is the web/mail server itself, which is the origin.

```bash
dig +short TXT example.com
```

A leaking SPF record looks like this:

```
"v=spf1 a mx ip4:203.0.113.10 include:_spf.google.com ~all"
```

That `ip4:203.0.113.10` is the origin, handed to you in one query. The `a` and `mx` mechanisms are a hint too: they tell you to go look at the A and MX records next. Also pull the SPF on the mail subdomain and on `_dmarc`, since those sometimes carry an IP as well:

```bash
dig +short TXT mail.example.com
dig +short TXT _dmarc.example.com
```

## No TXT hit? Check the MX records

Mail cannot run through the HTTP proxy, so the MX hostname almost always resolves to a real IP, and that IP is frequently the same box the site runs on (shared web and mail server) or at least the same subnet.

```bash
dig +short MX example.com
# mail.example.com.

dig +short A mail.example.com
# 203.0.113.10
```

If `mail.example.com` comes back with a non-Cloudflare IP, you likely have the origin, or something one hop away from it. Autodiscover, webmail and smtp hostnames (`autodiscover.`, `webmail.`, `smtp.`, `imap.`) are worth the same look.

## The classic leak: a subdomain that shares the zone

The widest hole I see is an unproxied subdomain that resolves straight to the origin. Someone proxies `example.com` and `www`, then leaves `cpanel.`, `direct.`, `backup.`, `dev.` or a server hostname like `node1.example.com` on grey-cloud (DNS only). All of those answer with the real IP, and because they live in the same zone on the same server, they point at the exact box you are trying to hide.

```bash
# sweep the obvious names
for s in cpanel direct origin backup dev staging test old ftp ns1 server node1; do
  ip=$(dig +short A "$s.example.com" | tail -1)
  [ -n "$ip" ] && echo "$s.example.com -> $ip"
done
```

It gets worse if the server runs its own authoritative DNS. In that case the nameserver itself is reachable on the origin IP, and if it answers for the zone it will tell you the IP of the proxied record too. You can ask the server's own nameserver directly, bypassing the public resolvers:

```bash
# find the nameserver, then ask it straight
dig +short NS example.com
dig @ns1.example.com example.com A +short
```

If that returns a real IP for the apex, the nameserver is leaking the very record the proxy is supposed to hide.

## Certificate Transparency and old history

Two more sources worth a look when DNS is clean:

- **Certificate Transparency logs.** Every TLS certificate issued for the domain is public. Search [crt.sh](https://crt.sh) for `%.example.com` and you get a list of every subdomain anyone ever got a cert for, including the internal ones people forgot. Each is a new name to resolve.
- **Historical DNS.** Services that archive DNS (SecurityTrails, DNSdumpster and similar) often hold the A record from before the domain moved behind Cloudflare. If the server never changed IP, that old record is still the origin.

## Confirm the server actually answers off-proxy

Finding a candidate IP is not proof. Confirm it by asking that IP for the site directly, with the real `Host` header, and see whether it serves the same content:

```bash
curl -sI --resolve example.com:443:203.0.113.10 https://example.com/
```

If you get back the site's normal response (a `200`, the right redirect, the login page), the origin is answering anyone who knocks, and the proxy is decorative. If the connection times out or is refused, the firewall is doing its job. That single command is the test you run again at the end to prove you fixed it.

## Lock the origin down

Finding the IP is only a problem because the origin accepts connections from the whole internet. Two fixes, both needed.

### 1. Only let Cloudflare reach the web ports

The origin should accept `80` and `443` **only** from Cloudflare's published ranges, and nothing else. The mistake I ran into was the opposite of this: whole provider IP ranges had been whitelisted on the origin, so any VPS in those ranges could bypass the proxy and hit the site straight. Whitelisting broad ranges defeats the point. Allow Cloudflare, deny the rest.

Cloudflare publishes its ranges at [cloudflare.com/ips](https://www.cloudflare.com/ips/). Here is a small script that pulls the current list and rebuilds a dedicated firewall chain with `nftables` (adjust for your firewall):

```bash
#!/bin/bash
set -euo pipefail

TABLE=inet filter
# fetch current Cloudflare ranges
v4=$(curl -s https://www.cloudflare.com/ips-v4)
v6=$(curl -s https://www.cloudflare.com/ips-v6)

nft list set inet filter cloudflare4 >/dev/null 2>&1 || \
  nft add set inet filter cloudflare4 '{ type ipv4_addr; flags interval; }'
nft list set inet filter cloudflare6 >/dev/null 2>&1 || \
  nft add set inet filter cloudflare6 '{ type ipv6_addr; flags interval; }'

nft flush set inet filter cloudflare4
nft flush set inet filter cloudflare6
for ip in $v4; do nft add element inet filter cloudflare4 "{ $ip }"; done
for ip in $v6; do nft add element inet filter cloudflare6 "{ $ip }"; done
```

Then the rules: accept `80`/`443` from those sets, drop the rest.

```bash
nft add rule inet filter input tcp dport { 80, 443 } ip saddr @cloudflare4 accept
nft add rule inet filter input tcp dport { 80, 443 } ip6 saddr @cloudflare6 accept
nft add rule inet filter input tcp dport { 80, 443 } drop
```

On a cPanel box with CSF the same idea is `CC_ALLOW`-style allow lists plus a deny, and CSF ships `/etc/csf/csfpre.sh` hooks where you can load the Cloudflare list. The rule to remember either way: allow Cloudflare's ranges, do not allow your provider's ranges.

Run the fetch script from `cron` (daily is fine) so new Cloudflare ranges do not lock you out.

### 2. Stop the DNS from leaking the IP

The firewall stops direct HTTP, but the IP can still leak through DNS as shown above. Close those too:

- **Proxy every record that resolves to the origin,** or move it off the box. If `mail.`, `cpanel.` or a node hostname must stay DNS-only, give it a separate IP that is not the web origin.
- **Rewrite the SPF record** so it does not name the origin IP. Use `include:` for your mail provider instead of a bare `ip4:` of the web server, or send mail through a relay that is not the origin.
- **Do not run a public authoritative nameserver on the origin.** If the box answers DNS for its own zones on its public IP, it will hand out the records you are hiding. Use your registrar's or Cloudflare's nameservers, and if a local DNS service is not needed, disable it or block port `53` at the firewall.
- **Close every port you are not using.** Default-deny inbound, open only what the service needs, and keep SSH and panel ports off the public internet or behind an allow list.

The principle is the same as the firewall one: open and publish only what has to be reachable, and nothing wider.

## On OpenPanel

If you run [OpenPanel](https://openpanel.com), you do not have to assemble the firewall rules by hand for the web layer. OpenPanel ships a built-in Cloudflare-only mode: per domain there is a **Restrict to Cloudflare** action (also available as a bulk action), and once it is on, the server only lets requests in through Cloudflare's proxy and answers everything else with a `403`. That closes the direct-to-origin path for that domain without you touching a single rule. It is documented under [Manage domains](https://openpanel.com/docs/admin/domains/), and the Security center even flags the mismatches for you: domains that are proxied through Cloudflare but not restricted, and domains that are restricted but not actually proxied (whose visitors would get a `403`).

Two things it does not do, so keep them in mind: the toggle enforces at the web server with a `403`, so for the strongest setup you still want the firewall rule above dropping `80`/`443` from non-Cloudflare IPs, and it does nothing about the DNS leaks, so the TXT, MX and subdomain cleanup in the previous sections still applies.

## Verify

Re-run the direct request against the origin IP. After the firewall change it should no longer serve the site:

```bash
curl -sI --connect-timeout 5 --resolve example.com:443:203.0.113.10 https://example.com/
# expect: timeout, or "Connection refused"
```

Then confirm the IP is no longer sitting in DNS:

```bash
dig +short TXT example.com      # no ip4: of the origin
dig +short A mail.example.com    # not the web origin, or proxied
for s in cpanel direct backup dev ns1 node1; do dig +short A "$s.example.com"; done
```

If the direct request fails and none of the records hand back the origin IP, the proxy is finally doing what it was put there to do.
