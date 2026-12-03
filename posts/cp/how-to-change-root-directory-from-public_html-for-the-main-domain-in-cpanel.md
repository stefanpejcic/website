---
title: "Change the main domain's document root from public_html in cPanel"
description: "Move a cPanel account's main domain out of public_html: edit documentroot in the userdata files, including the SSL one, rebuild the cache and httpd.conf."
date: "2021-07-01T17:00:31+00:00"
categories: ["cp"]
tags: ["Apache"]
image: "/blog/media/2021/07/nathu.png"
---

on cPanel by default the main domain name has public_html for the root directory, but can it be changed?

Sure, here is a guide on how to change root directory from public_html for the main domain in cPanel.

Edit the following files:

```
/var/cpanel/userdata/USERNAME/DOMAIN.COM
```

under **documentroot** set path to the new directory and save changes:

![](/blog/media/2021/07/nathu.png)

*change root path DOMAIN.COM*

If your website uses SSL (and who doesn’t ) do the same for the following file:

```
/var/cpanel/userdata/USERNAME/DOMAIN.COM_SSL
```

![](/blog/media/2021/07/nathu2.png)

*change root path DOMAIN.COM_SSL*

Save the file after changes are made and then delete the cache file for your primary domain.

```
rm -vf /var/cpanel/userdata/USERNAME/DOMAIN.COM_SSL.cache
```

Run the following scripts to update any user data cache and rebuild apache configuration file

```
/scripts/updateuserdatacache
/scripts/rebuildhttpdconf
```

and finally restart Apache server to load changes.

```
service httpd restart
```
