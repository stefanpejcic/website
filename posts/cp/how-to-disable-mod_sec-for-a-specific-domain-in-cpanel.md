---
title: "How to disable Mod_Sec for a specific domain in cPanel"
description: "To disable mod_security COMPLETELY on cPanel domain, add the following line to the .htaccess file"
date: "2021-06-10T17:55:35+00:00"
categories: ["cp"]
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
