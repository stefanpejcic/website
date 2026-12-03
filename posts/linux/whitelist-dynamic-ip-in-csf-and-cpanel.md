---
title: "Whitelist a dynamic IP in CSF with cPanel Dynamic DNS"
description: "Keep a changing home IP whitelisted in CSF: create a Dynamic DNS subdomain in cPanel, add it to csf.dyndns and update it whenever your IP changes."
date: "2022-05-03T11:49:00+00:00"
categories: ["linux", "cp"]
tags: ["cPanel", "CSF Firewall", "DNS"]
image: "/blog/media/2022/03/image-31.png"
---

In this guide I will use [cPanel’s Dynamic DNS](https://docs.cpanel.net/cpanel/domains/dynamic-dns/) feature to create a subdomain, then add that subdomain to CSF to automatically whitelist each IP that calls the URL.

## #1 Create Dynamic DNS

In cPanel go to Dynamic DNS and create a new subdomain.

![](/blog/media/2022/03/image-27.png)

cPanel will generate a unique URL that you need to open from your device:

![](/blog/media/2022/03/image-28.png)

---

## #2 Set DynDNS in CSF

SSH to the server and add the hostname in csf.dyndns file

```
nano /etc/csf/csf.dyndns
```

![](/blog/media/2022/03/image-29.png)

edit csf.conf and set DYNDNS = “120” (to check for IP updates every 2 minutes) and DYNDNS_IGNORE = “1” to ignore activity from this IP.

```
nano /etc/csf/csf.conf
```

![](/blog/media/2022/03/image-30.png)

restart the firewall

```
csf -r
```

That’s it, now every time your IP changes you simply call the URL, cPanel crates A record for that subdomain, and CSF adds it.

![](/blog/media/2022/03/image-31.png)
