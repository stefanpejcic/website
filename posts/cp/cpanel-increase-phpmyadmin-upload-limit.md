---
title: "Increase PHPMyAdmin upload limit in cPanel"
description: "To increase PHPMyAdmin upload limit in cPanel edit the following file: and change the following values:"
date: "2019-03-13T19:50:00+00:00"
updated: "2021-03-13T19:56:53+00:00"
categories: ["cp"]
image: "/blog/media/2021/03/phpmyadmin-limit.png"
tags: ["phpMyAdmin"]
---

To increase PHPMyAdmin upload limit in cPanel edit the following file:

```
nano /usr/local/cpanel/3rdparty/etc/php.ini
```

and change the following values:

```
upload_max_filesize = 150M
post_max_size = 150M
```
