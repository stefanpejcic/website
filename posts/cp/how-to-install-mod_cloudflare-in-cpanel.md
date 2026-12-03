---
title: "Install mod_cloudflare on cPanel to log real visitor IPs"
description: "Behind Cloudflare, Apache logs only Cloudflare IPs. Compile and install mod_cloudflare on cPanel with apxs so logs and scripts see the real visitor IP again."
date: "2022-08-12T09:35:45+00:00"
updated: "2022-08-12T09:35:45+00:00"
categories: ["cp"]
tags: ["Apache", "Cloudflare"]
image: "/blog/media/2022/08/image-17.png"
---

When using [Cloudflare](/blog/cp/how-to-install-cloudflare-cpanel-plugin/), all the hits to your web server will come from a Cloudflare IP address. So in order to retrieve the actual IP address from the visitor you must install *mod_cloudflare*.

**1.** Connect to your server through SSH and log in as root.

**2.** Change directory to /usr/local/src :

```
cd /usr/local/src
```

**3.** Get the source code for mod_cloudflare:

```
wget –no-check-certificate https://raw.githubusercontent.com/cloudflare/mod_cloudflare/master/mod_cloudflare.c
```

![](/blog/media/2022/08/image-16.png)

**4.** Use the Apache Extension Tool to build and install mod_cloudflare:

```
yum install httpd-devel
apxs -a -i -c mod_cloudflare.c
```

![](/blog/media/2022/08/image-17-1024x493.png)

**5.** Restart the Apache HTTP daemon:

```
service httpd restart
```

![](/blog/media/2022/08/image-18-1024x384.png)

**6.** Finally, update the Apache configuration data files:

```
/usr/local/cpanel/bin/apache_conf_distiller –update
```
