---
title: "Get the visitor's country in JavaScript with Cloudflare's /cdn-cgi/trace"
description: "Every domain proxied by Cloudflare answers /cdn-cgi/trace with the visitor's country. How to read it in JavaScript, what it can't do and when to use a header."
date: "2026-12-23T12:30:56+01:00"
categories: ["linux"]
tags: ["Cloudflare"]
---

If your website is proxied by Cloudflare (the orange cloud), you can get the visitor's country without a GeoIP service, an API key or any code on the server. Cloudflare answers `/cdn-cgi/trace` on your own domain, and one line of the answer is the country.

I needed it for a new illustration on the static [openpanel.com](https://openpanel.com/) website, which shows the visitor's own IP address and the flag of their country.

## What it returns

```bash
curl https://example.com/cdn-cgi/trace
```

The answer is plain text, one `key=value` per line. Shortened:

```
h=example.com
ip=203.0.113.10
visit_scheme=https
colo=BEG
http=http/2
loc=RS
tls=TLSv1.3
```

- `loc` is the two-letter country code of the visitor's IP address.
- `ip` is the visitor's IP address.
- `colo` is the Cloudflare data center that answered. It is not the visitor's location.

<div class="cf-live" hidden></div>

## Read the country in JavaScript

```js
async function visitorCountry() {
  try {
    const res = await fetch("/cdn-cgi/trace");
    if (!res.ok) return null;
    const code = /^loc=([A-Z]{2})$/m.exec(await res.text())?.[1];
    return code && code !== "XX" ? code : null;
  } catch {
    return null;
  }
}

visitorCountry().then((code) => {
  if (code) document.documentElement.dataset.country = code;
});
```

It returns a code like `RS` or `DE`, or `null` when the country is not known. Always have a default for `null`.

The page itself stays the same for everyone, so it can still be static or cached.

## What it is good for

- preselecting the country or phone prefix in a form
- suggesting a currency or a language
- showing the nearest server location or a local phone number

## Limits

- **Only behind Cloudflare.** On localhost, or when the DNS record is "DNS only", the path does not exist and you usually get a 404.
- **Country only.** There is no city or region.
- **It is an estimate.** With a VPN you get the country of the VPN server. Cloudflare [does not guarantee the accuracy](https://developers.cloudflare.com/network/ip-geolocation/#accuracy-and-limitations).
- **Two special codes.** `XX` means the country is not known and `T1` is the Tor network. The code above returns `null` for both.
- **Not for blocking.** The check runs in the browser, so anyone can change the result. To block a country use a Cloudflare WAF rule.
- **No promise that it stays the same.** Cloudflare [documents the path](https://developers.cloudflare.com/fundamentals/reference/cdn-cgi-endpoint/) for troubleshooting, not as a geolocation API. I found no published request limit, so call it once per visit and not on every click.
- **Use GET.** A `HEAD` request (`curl -I`) returned a 404 when I tried it.

The answer also has the visitor's IP address, which is personal data under GDPR. If you need only the country, read only `loc`, and don't log or store the rest.

## When you have a server

If PHP, Node.js or anything else makes the page, you don't need the extra request. Turn on **Network > IP Geolocation** in the Cloudflare dashboard, it is available on the Free plan too, and every request to your server gets the country in a header:

```php
$country = $_SERVER['HTTP_CF_IPCOUNTRY'] ?? null;
```

Trust that header only if your server accepts connections from Cloudflare alone, otherwise anyone who [finds the origin IP](/blog/linux/find-origin-ip-behind-cloudflare/) can send their own. And if you cache whole pages, a page made for one country can be shown to another. That is where `/cdn-cgi/trace` is the simpler choice.

## Check that it works

Open `https://your-domain/cdn-cgi/trace` in the browser and look for `loc=`. Then connect through a VPN in another country and reload, the code should change.
