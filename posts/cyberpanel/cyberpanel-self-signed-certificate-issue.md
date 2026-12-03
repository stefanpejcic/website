---
title: "CyberPanel generates self-signed certificates instead of Let's Encrypt"
description: "New CyberPanel domains got self-signed certificates because ACME switched to ZeroSSL. Issue a real certificate manually and add it in CyberPanel."
date: "2021-06-25T17:09:16+00:00"
updated: "2021-12-21T15:48:56+00:00"
categories: ["cyberpanel", "lsws"]
image: "/blog/media/2021/06/chrome_F6ioaqpj2g.png"
tags: ["SSL/TLS", "Let's Encrypt", "LiteSpeed"]
---

Recently, CyberPanel users are having [issues automatically renewing LetsEncrypt SSL](https://forums.cyberpanel.net/discussion/5526/), and instead self signed certificated are generated. Basically the problem happens with newly added domains, that will use ZeroSSL in place of LetsEncrypt by default. This change comes from ACME, not CP and was [resolved in this push](https://github.com/usmannasir/cyberpanel/commit/c598d7ae0c65cfb1ddd013c40a7ab37da7f2e832). Older domains will still continue to renew their certificates through LetsEncrypt.

Here is a quick fix to generate a new SSL and replace the self signed certificate in CyberPanel.

**Step 1.** Remove the current SSL from vHosts

Either form CyberPanel GUI (Websites &gt; List Websites &gt; Manage &gt; vHosts) or via your favorite text editor open and edit the vhost.conf file:

```
cd /usr/local/lsws/conf/vhosts/<DOMAIN>
nano vhost.conf
```

![](/blog/media/2021/06/MobaXterm_Personal_20.3_M1isNKK0jQ.png)

From the vHost file remove the vhssl section:

![](/blog/media/2021/06/MobaRTE_Yypasy4I4U.png)

*Edit vHosts file in nano editor*

Save the file afterwards and proceed to step 2.

![](/blog/media/2021/06/chrome_pukEZrNbTH.png)

*Edit vHosts file via GUI*

**Step 2.** reboot litespeed webserver:

From CyberPanel &gt; Server status &gt; LiteSpeed

![](/blog/media/2021/06/chrome_xVojn7aLGL.png)

*Reboot litespeed in cyberpanel*

or via the terminal:

```
systemctl stop lsws
systemctl start lsws
```

**Step 3.** Download and setup [acme.sh](https://github.com/acmesh-official/get.acme.sh)

```
wget -O - https://get.acme.sh | sh
acme.sh --upgrade
```

From the terminal download the latest acme.sh script, upgrade it and then register for a free account with ZeroSSL:

```
acme.sh --register-account -m your-mail@administrator.pejcic.rs
```

**Step 4.** Generate a new certificate for your domain name

```
/root/.acme.sh/acme.sh --issue -d <DOMAIN> -d www.<DOMAIN> --cert-file /etc/letsencrypt/live/<DOMAIN>/cert.pem --key-file /etc/letsencrypt/live/<DOMAIN>/privkey.pem --fullchain-file /etc/letsencrypt/live/<DOMAIN>/fullchain.pem -w /home/<DOMAIN>/public_html --force --debug
```

After the certificate was successfully generated, certificate public and private keys will be stored in the following path /etc/letsencrypt/live/&lt;DOMAIN&gt;/

**Step 5**. Copy newly generated SSL to CyberPanel

Go to /etc/letsencrypt/live/&lt;DOMAIN&gt;/ and copy the content of both privkey.pem and cert.pem into CyberPanel &gt; Websites &gt; List Websites &gt; DOMAIN &gt; Add SSL

![](/blog/media/2021/06/MobaXterm_Personal_20.3_n4plJqMSLH.png)

*ssl files*

![](/blog/media/2021/06/add-ssl-1024x415.png)

That’s it, if you’ve followed all steps you should now have a new SSL generated and setup on your website running on CyberPanel.
