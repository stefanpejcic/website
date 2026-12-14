---
title: "How to check a website's security from the command line (and the traps that give false results)"
description: "The curl, openssl and dig commands behind a website security check: TLS versions, headers, exposed files, WordPress plugins, email, blocklists and takeovers."
date: "2026-12-14T14:00:00+01:00"
categories: ["linux", "openpanel"]
tags: ["Security", "SSL/TLS", "DNS", "Email", "WordPress"]
image: "/blog/media/2026/12/website-security-check-report-summary.png"
---

You can check most of a website's security from the outside with `curl`, `openssl` and `dig`: the TLS versions, the security headers, files that should not be public, outdated WordPress plugins, SPF, DKIM and DMARC, blocklists and subdomains someone could take over. This post has the command for each check, and the traps I hit while building a scanner that runs all of them, because several of the obvious checks give wrong answers.

If you only want the result, the free [Website Security Check](https://openpanel.com/security/audit/) on openpanel.com runs everything below in 5 to 20 seconds and explains every finding. It is passive: it only requests public pages and files, reads DNS and opens a connection to a few ports.

![Website security check report for example.com with a score of 25 out of 100 and 19 findings: 1 critical, 5 warnings and 13 info](/blog/media/2026/12/website-security-check-report-summary.png)

## TLS versions and the certificate

Make one handshake per TLS version. If it fails, that version is off:

```bash
for v in tls1 tls1_1 tls1_2 tls1_3; do
  printf '%s: ' $v
  openssl s_client -connect example.com:443 -servername example.com -$v -cipher 'DEFAULT:@SECLEVEL=0' </dev/null 2>/dev/null | grep -q '^New, TLS' && echo accepted || echo refused
done
```

**Trap 1:** without `-cipher 'DEFAULT:@SECLEVEL=0'` a current OpenSSL refuses TLS 1.0 and 1.1 by itself, and you report the server as fine when it still accepts them. The client must be willing to speak the old version for the test to mean anything.

**Trap 2:** don't look for the `Protocol :` line to decide. `s_client` prints it even when the handshake failed; a handshake that worked prints `New, TLSv1.2, Cipher is ...`, a failed one `New, (NONE), Cipher is (NONE)`.

**Trap 3:** if the site is behind Cloudflare you are testing Cloudflare's edge, not your server. The fix is then in the Cloudflare dashboard (**SSL/TLS > Edge Certificates > Minimum TLS Version**), not in `nginx.conf`.

![Warning that TLS 1.0 and TLS 1.1 are still enabled, with a table of each TLS version accepted or refused and the Cloudflare setting that fixes it](/blog/media/2026/12/website-security-check-old-tls.png)

On your own server, Nginx needs `ssl_protocols TLSv1.2 TLSv1.3;` and Apache `SSLProtocol -all +TLSv1.2 +TLSv1.3`. The certificate dates and the chain:

```bash
echo | openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | openssl x509 -noout -subject -issuer -dates
echo | openssl s_client -connect example.com:443 -servername example.com 2>&1 | grep 'Verify return code'
```

`Verify return code: 20 (unable to get local issuer certificate)` usually means the server sends only its own certificate without the intermediate. Browsers often hide it, `curl`, mail servers and many APIs don't.

## Security headers and CORS

```bash
curl -sI https://example.com | grep -iE 'strict-transport|content-security|x-frame|x-content-type|referrer-policy|permissions-policy|set-cookie'
```

Missing `Strict-Transport-Security` and `X-Content-Type-Options` are the usual findings. Also look at the cookies: a session cookie without `Secure`, `HttpOnly` and `SameSite` is worth fixing.

For CORS, send a made-up origin and see if it is reflected back together with credentials:

```bash
curl -sI -H 'Origin: https://cors-test.example' https://example.com | grep -i '^access-control'
```

`Access-Control-Allow-Origin: https://cors-test.example` with `Access-Control-Allow-Credentials: true` means any website can read logged-in responses from yours.

## Exposed files

```bash
for p in .git/HEAD .env .svn/entries wp-config.php.bak backup.sql .DS_Store phpinfo.php server-status; do
  printf '%-20s %s\n' "$p" "$(curl -s -o /dev/null -w '%{http_code}' https://example.com/$p)"
done
```

**Trap 4:** a `200` doesn't mean the file is there. Many sites (WordPress with some plugins, most single-page apps) answer `200` with the home page for any path (a "soft 404"). Check the content instead of the status code: a real `.git/HEAD` starts with `ref: refs/heads/`, a real `.env` has `KEY=value` lines, a real SQL dump has `CREATE TABLE` or `INSERT INTO`.

```bash
curl -s https://example.com/.git/HEAD | head -1
```

A public `.git` folder is the worst of these: the whole source code, often with database passwords in the history, can be downloaded with tools made for it.

## WordPress plugins and JavaScript libraries

Plugins ship a `readme.txt` with the version in the `Stable tag` line, and themes have it in `style.css`:

```bash
curl -s https://example.com/wp-content/plugins/contact-form-7/readme.txt | grep -i '^stable tag'
curl -s https://example.com/wp-content/themes/twentytwentyfour/style.css | grep -i '^version'
```

Which plugins are there you can see from the page source (`/wp-content/plugins/<name>/` in script and style URLs). Then compare each version with the vulnerability databases (Wordfence, Patchstack, WPScan). This is where most critical findings come from:

![A critical finding for a WordPress plugin with 3 known vulnerabilities, CVSS 9.9, 6.4 and 6.1, the version that fixes each one, and every plugin and theme found with the file the version was read from](/blog/media/2026/12/website-security-check-wordpress-vulnerabilities.png)

JavaScript libraries are the same story: an old jQuery, Bootstrap or Lodash bundled by a theme. WordPress adds `?ver=` to the files it loads, which gives the version away, and the [Retire.js](https://github.com/RetireJS/retire.js) database lists which versions have known vulnerabilities. I wrote earlier about [WordPress security from a hacker's perspective](/blog/wp/wordpress-security-from-a-hackers-perspective/), it is the same list of things an attacker reads first.

## Email: SPF, DKIM, DMARC and STARTTLS

```bash
dig +short TXT example.com | grep spf
dig +short TXT _dmarc.example.com
dig +short TXT default._domainkey.example.com
dig +short TXT _mta-sts.example.com
```

The DKIM selector is not public, so `default` is only a guess (`google`, `selector1`, `k1` and `mail` are other common ones). No DMARC record is the most common finding, and Gmail and Yahoo require one from bulk senders.

![Warning that the domain has no DMARC record, showing _dmarc with no value and why DMARC matters](/blog/media/2026/12/website-security-check-no-dmarc.png)

Then check that the mail server offers STARTTLS with a valid certificate:

```bash
openssl s_client -connect mail.example.com:25 -starttls smtp -servername mail.example.com </dev/null 2>/dev/null | grep -E '^New|Verify return'
```

**Trap 5:** if you write your own check with a raw socket, wait for the full greeting before you send `EHLO`. Postfix with postscreen sends a multi-line greeting (`220-` lines, then a final `220 `) with a pause in between, and a client that talks before the last line is treated as a spambot and dropped. My first version did exactly that and reported "no STARTTLS" for servers that have it. `openssl s_client -starttls smtp` waits correctly and prints `New, TLSv1.3, Cipher is ...` and `Verify return code: 0 (ok)` for a good mail server.

## Blocklists and Safe Browsing

A DNSBL lookup is a DNS query with the IP reversed:

```bash
dig +short 4.3.2.1.bl.spamcop.net    # checks 1.2.3.4
```

No answer means not listed; `127.0.0.x` means listed.

**Trap 6:** Spamhaus (and URIBL, SURBL) don't answer queries that come through public resolvers like 8.8.8.8 or 1.1.1.1, and Spamhaus returns `127.255.255.254` for them instead. If you read any `127.x` as "listed", every IP looks blocklisted. Always query the list's own test entry first:

```bash
dig +short 2.0.0.127.zen.spamhaus.org
```

If that doesn't return a `127.0.0.x` code (Spamhaus answers its test entry with `127.0.0.2`, `127.0.0.4` and `127.0.0.10`), the list isn't answering you, so its result doesn't count. From a server with its own resolver Spamhaus works; from a public one you need their free DQS key.

Google Safe Browsing (the red "Deceptive site ahead" page in Chrome) needs an API key; without one, look the domain up on the [Google Transparency Report](https://transparencyreport.google.com/safe-browsing/search).

## Subdomain takeover

Certificates are logged publicly, so the certificate logs list most subdomains a domain ever had:

```bash
curl -s 'https://crt.sh/?q=%25.example.com&output=json' | jq -r '.[].name_value' | tr '[:upper:]' '[:lower:]' | sort -u
```

For each one, check the CNAME:

```bash
dig +short CNAME blog.example.com
```

A CNAME to GitHub Pages, S3, Azure, Heroku and similar services where the account was deleted (GitHub answers "There isn't a GitHub Pages site here", S3 "NoSuchBucket") can be claimed by anyone, who then serves their own page on your subdomain. The fix is to delete the DNS record.

## Open ports and the domain itself

```bash
nmap -Pn -p 3306,5432,6379,11211,27017 example.com
```

MySQL, PostgreSQL, Redis, Memcached and MongoDB should not be open to the whole internet. Behind Cloudflare, scan the server's real IP, not the domain.

The domain's expiry date and transfer lock come from RDAP, the JSON successor of WHOIS:

```bash
curl -sL https://rdap.org/domain/example.com | jq -r '.events[] | "\(.eventAction): \(.eventDate)"'
curl -sL https://rdap.org/domain/example.com | jq -r '.status[]'
```

`client transfer prohibited` in the status list is the transfer lock.

## How to verify the fixes

Run the same commands again after each change: the TLS loop should print `refused` for `tls1` and `tls1_1`, `curl -sI` should show the new headers, the exposed paths should return `403` or `404` with no file content, and `dig` should return the DMARC record. Or run the whole [Website Security Check](https://openpanel.com/security/audit/) again and compare the score; results are cached for an hour, so wait that long after the first scan. There is also a [step-by-step guide to the report](https://openpanel.com/blog/how-to-check-website-security/) on the OpenPanel blog.
