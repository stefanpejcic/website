---
title: "Find the real IP behind Cloudflare and close the proxy bypass"
description: "How to find the origin IP of a website behind Cloudflare through TXT, MX and subdomain DNS records, and how to lock the server so only Cloudflare can reach it."
date: "2026-12-27T10:00:00+01:00"
categories: ["linux"]
tags: ["Cloudflare", "DNS", "Security", "Firewall"]
---

The Cloudflare proxy (the orange cloud) protects a website only while nobody knows the real IP of the server. Whoever finds it can open the website directly and skip the WAF, the rate limits and the DDoS protection.

I recently checked a hosting setup where the origin IP was in a public DNS record, and the firewall accepted connections from everywhere. Here is how to find the IP, and how to close both holes.

## Check the TXT records

This is the easiest leak. The SPF record lists the IPs that send mail for the domain, and one of them is often the web server:

```bash
dig +short TXT example.com
```

```
"v=spf1 a mx ip4:203.0.113.10 include:_spf.google.com ~all"
```

Here `203.0.113.10` is the origin. Check the mail subdomain too:

```bash
dig +short TXT mail.example.com
```

## Check the MX records

Mail doesn't go through the Cloudflare HTTP proxy, so the MX hostname normally shows a real IP. If web and mail are on the same server, that is the origin:

```bash
dig +short MX example.com
# mail.example.com.

dig +short A mail.example.com
# 203.0.113.10
```

## Check the subdomains

People proxy `example.com` and `www`, then leave `cpanel.`, `dev.` or the server hostname as "DNS only". Those answer with the real IP:

```bash
# sweep the obvious names
for s in cpanel direct origin backup dev staging test old ftp ns1 server node1; do
  ip=$(dig +short A "$s.example.com" | tail -1)
  [ -n "$ip" ] && echo "$s.example.com -> $ip"
done
```

If the server runs its own nameserver, ask it directly. It can return the real IP of a record that is proxied on Cloudflare:

```bash
# find the nameserver, then ask it straight
dig +short NS example.com
dig @ns1.example.com example.com A +short
```

## Check certificates and old DNS records

- **Certificates.** Search [crt.sh](https://crt.sh) for `%.example.com` to get the subdomains that ever had a public TLS certificate.
- **DNS history.** SecurityTrails and similar services keep old A records. If the server didn't change its IP when the domain moved to Cloudflare, the old record is still the origin.

## Confirm that it is the origin

Ask that IP for the website:

```bash
curl -sI --resolve example.com:443:203.0.113.10 https://example.com/
```

If you get the normal response of the website, the server answers without Cloudflare. A timeout or "connection refused" means that the firewall blocks you.

## Allow only Cloudflare in the firewall

Ports 80 and 443 should accept only the [Cloudflare IP ranges](https://www.cloudflare.com/ips/). Don't whitelist the ranges of your hosting provider: that was the mistake on the setup I checked, and any VPS from the same provider could skip the proxy.

This script downloads the current ranges and puts the rules in their own `nftables` table, so your other rules stay as they are:

```bash
#!/bin/bash
set -euo pipefail

v4=$(curl -fsS https://www.cloudflare.com/ips-v4 | paste -sd,)
v6=$(curl -fsS https://www.cloudflare.com/ips-v6 | paste -sd,)

nft -f - <<RULES
table inet cloudflare_only
delete table inet cloudflare_only
table inet cloudflare_only {
  chain input {
    type filter hook input priority -10; policy accept;
    iif lo accept
    ip saddr { $v4 } tcp dport { 80, 443 } accept
    ip6 saddr { $v6 } tcp dport { 80, 443 } accept
    tcp dport { 80, 443 } drop
    udp dport 443 drop
  }
}
RULES
```

Run it from cron once a day, and at boot. If the download fails, the script stops and the old rules stay.

It covers a web server that listens on the host. Ports published by Docker or rootful Podman usually go through the `forward` chain, so they need the same rules there.

## Remove the IP from DNS

- **Proxy every record that points to the origin.** If one has to stay "DNS only", give it a different IP.
- **Fix the SPF record.** Send mail through another server or a relay and use its `include:`, not the `ip4:` of the web server.
- **Don't run a public nameserver on the origin.** Use Cloudflare's, and block port 53 if you don't need it.

Old records stay in the DNS history, so if the IP was public for a long time, change it after the cleanup.

## On OpenPanel

[OpenPanel](https://openpanel.com) has a **Restrict to Cloudflare** action for each domain, also for many at once. Requests that don't come through Cloudflare get a `403`. The Security center also lists domains that are proxied but not restricted, and the other way around. See [Manage domains](https://openpanel.com/docs/admin/domains/).

The check is in the web server, so the firewall rules above are still the stronger option, and you still have to clean up DNS.

## Check that it works

From a computer outside the server, this should now time out:

```bash
curl -sI --connect-timeout 5 --resolve example.com:443:203.0.113.10 https://example.com/
```

Then run the `dig` commands again. None of them should return the origin IP.
