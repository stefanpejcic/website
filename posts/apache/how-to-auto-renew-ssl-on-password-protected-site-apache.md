---
title: "Auto-renew SSL on a password-protected Apache site"
description: "Let's Encrypt renewals fail when a site sits behind Apache basic auth. Allow the .well-known folder without a password so certificates renew automatically."
date: "2019-03-05T20:24:00+00:00"
updated: "2021-03-06T08:00:25+00:00"
categories: ["apache"]
tags: ["SSL/TLS", "Let's Encrypt", ".htaccess"]
image: "/blog/media/2019/03/apache.png"
---

On a website that is password protected using Apache basic authentication to auto-renew SSL we need to make the .well-known folder to be accessible without password.

Password protected Apache website:

```
<Directory "/var/www/html/">
    AuthType Basic
    AuthName "Password Protected"
    AuthUserFile /etc/apache2/htpaswd
    Require valid-user
</Directory>
```

Allow .well-known without password:

```
<Directory "/var/www/html/.well-known/">
    Require all granted
</Directory>
```
