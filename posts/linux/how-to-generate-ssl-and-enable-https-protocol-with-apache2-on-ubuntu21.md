---
title: "Enable HTTPS on Apache with a free SSL on Ubuntu"
description: "Get a free SSL certificate with acme.sh on Ubuntu, add it to the Apache virtual host and enable the ssl and headers modules to serve the site over HTTPS."
date: "2022-03-24T18:15:00+00:00"
updated: "2022-03-25T15:28:50+00:00"
categories: ["linux"]
tags: ["SSL/TLS", "Apache", "Let's Encrypt", "Ubuntu"]
image: "/blog/media/2022/03/image-25.png"
---

In this article We will generate SSL and then enable HTTPS on Apache with Ubuntu 20.04.

## #1 Generate SSL Certificate

**Step 1.** Install acme.sh and then reconnect to ssh

```
wget -O - https://get.acme.sh | sh
exit
```

**Step 2.** Create a folder where SSL files will be stored

```
mkdir /etc/letsencrypt/live/
```

**Step 3.** Register acme account and upgrade

```
acme.sh --upgrade
acme.sh --register-account -m stefan@administrator.pejcic.rs
```

**Step 4.** Run the following command to generate SSL, but make sure to change the following first:

<table><tbody><tr><td><strong>DOMAIN</strong></td><td>your domain name</td></tr><tr><td><strong> /var/www/html/public/</strong></td><td>path to your website directory</td></tr></tbody></table>

```
/root/.acme.sh/acme.sh --issue -d DOMAIN -d www.DOMAIN --cert-file /etc/letsencrypt/live/DOMAIN/cert.pem --key-file /etc/letsencrypt/live/DOMAIN/privkey.pem --fullchain-file /etc/letsencrypt/live/DOMAIN/fullchain.pem -w /var/www/html/public/ --force --debug
```

The SSL will be output to the screen

![](/blog/media/2022/03/notepad_GklzPdgpaD.gif)

and stored in the specified location: /etc/letsencrypt/live/DOMAIN/

![](/blog/media/2022/03/image-26.png)

---

## #2 Change VirtualHost file

```
nano /etc/apache2/sites-available/default-ssl.conf
```

add the path to the fullchain and privkey files:

![](/blog/media/2022/03/image-25.png)

---

## #3 Configure Apache modules

Enable the mod_ssl and mod_headers modules, then check for syntax errors in Apache configuration files and finally restart Apache.

```
a2enmod ssl
a2enmod headers
a2ensite default-ssl
apache2ctl configtest
service apache2 restart
```

That’s it, now check the secure connection: https://mydomain.com
