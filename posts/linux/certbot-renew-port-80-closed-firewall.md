---
title: "Certbot renew: \"Timeout during connect (likely firewall problem)\" when port 80 is closed"
description: "Certbot can't renew a Let's Encrypt certificate when the firewall blocks port 80. Two small hooks open the port only during the renewal and close it after."
date: "2026-01-14T10:20:00+01:00"
categories: ["linux"]
tags: ["Let's Encrypt", "SSL/TLS", "Firewall", "Ubuntu"]
---

If `certbot renew` fails with `Timeout during connect (likely firewall problem)`, Let's Encrypt can't reach port 80 on your server. You don't have to leave the port open or turn the firewall off every 90 days: two small Certbot hooks can open port 80 when the renewal starts and close it when it ends.

I ran into this on an internal tool that only our own IP addresses can open. The certificate had expired, even though the Certbot timer was running twice a day as it should. Before that, someone had been stopping UFW by hand for every renewal.

## The error

It is in `/var/log/letsencrypt/letsencrypt.log`:

```
Type:   connection
Detail: 203.0.113.10: Fetching http://tool.example.com/.well-known/acme-challenge/...: Timeout during connect (likely firewall problem)
```

With the HTTP-01 challenge, which `certbot --nginx`, `--apache` and `--webroot` use, Let's Encrypt opens a file on your domain over port 80. If the firewall allows only your office or VPN, that request never arrives.

Allowing only the Let's Encrypt addresses is not an option. They [don't publish a list](https://letsencrypt.org/docs/faq/), the addresses can change at any time, and the check comes from several places at once.

## Open port 80 only during the renewal

Certbot runs every script in `/etc/letsencrypt/renewal-hooks/pre` before a renewal and every script in `/etc/letsencrypt/renewal-hooks/post` after it, also when the renewal fails. It runs them [only when a certificate is due](https://eff-certbot.readthedocs.io/en/stable/using.html#renewing-certificates), not every time the timer starts.

The script that opens the port:

```bash
cat > /etc/letsencrypt/renewal-hooks/pre/port80.sh <<'EOF'
#!/bin/sh
iptables -C INPUT -p tcp --dport 80 -j ACCEPT 2>/dev/null || iptables -I INPUT -p tcp --dport 80 -j ACCEPT
EOF
```

The script that closes it:

```bash
cat > /etc/letsencrypt/renewal-hooks/post/port80.sh <<'EOF'
#!/bin/sh
while iptables -D INPUT -p tcp --dport 80 -j ACCEPT 2>/dev/null; do :; done
exit 0
EOF
```

Make both executable, otherwise Certbot skips them:

```bash
chmod 755 /etc/letsencrypt/renewal-hooks/pre/port80.sh /etc/letsencrypt/renewal-hooks/post/port80.sh
```

I used `iptables` and not `ufw allow` on purpose. The rule goes to the top of the `INPUT` chain, above the UFW rules, and it is never saved. If the server restarts in the middle of a renewal, the port is closed again.

If you already have your own rule that is exactly `-p tcp --dport 80 -j ACCEPT`, the second script removes that one too. But then port 80 is open and you don't need any of this.

## Test it and renew

```bash
certbot renew --dry-run
```

The dry run uses the hooks too, so it tests the firewall part as well. When it says `all simulated renewals succeeded`, renew for real:

```bash
certbot renew
```

I tested this with Certbot 1.21.0, Nginx and UFW on Ubuntu 22.04.

## What is open in the meantime

Port 80 is open to everyone while the renewal runs, usually less than a minute. Port 443 stays closed.

Check what your server answers on port 80. Mine only redirects to HTTPS, so the tool itself is never visible. If your application runs directly on port 80, visitors can open it during that time.

- **IPv6:** if the domain has an AAAA record, Let's Encrypt tries IPv6 first. Add the same lines with `ip6tables` to both scripts.
- **No open port at all:** use the [DNS-01 challenge](https://letsencrypt.org/docs/challenge-types/#dns-01-challenge). It checks a TXT record, but Certbot then needs an API token for your DNS, stored on the server.

## Check that it works

The new expiry date:

```bash
certbot certificates
```

The temporary rule should be gone, so this prints nothing:

```bash
iptables -S INPUT | grep -- '--dport 80 -j ACCEPT'
```

And from a machine that is not on your allowed list, port 80 should time out again:

```bash
curl -m 6 -I http://tool.example.com/
```
