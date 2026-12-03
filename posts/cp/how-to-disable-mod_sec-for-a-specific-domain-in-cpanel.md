---
title: "Disable ModSecurity for one domain in cPanel"
description: "Turn ModSecurity off for a single domain on cPanel with a .htaccess line, disable only POST scanning, or use SecRuleEngine Off in the Apache virtual host."
date: "2021-06-10T17:55:35+00:00"
categories: ["cp"]
tags: ["ModSecurity", ".htaccess"]
image: "/blog/media/2021/03/modsecurity-disable-url.png"
---

Here is how to disable mod_sec for a single domain name in cPanel.

To disable mod_security COMPLETELY, add the following line to the .htaccess file

```
SecFilterEngine Off
```

To only disable HTTP POST scanning, use the following instead:

```
SecFilterScanPOST Off
```

On a not-[cPanel](/blog/cp/delete-all-emails-older-than-6-months-with-cronjob-in-cpanel/) configuration you can add the following to Apache’s virtual host file (*/usr/local/apache/conf/httpd.conf*):

```
<IfModule mod_security2.c>
SecRuleEngine off
</IfModule>
```

If you want to disable mod_sec for a single file/folder instead, you can follow [this guide here](/blog/cp/how-to-disable-mod_sec-for-a-specific-folder-file/).
