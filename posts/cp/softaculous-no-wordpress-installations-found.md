---
title: "Softaculous: No WordPress installations found !"
description: "I recently moved a WordPress website, and after that I attempted using Softaculous to access the admin panel, however the installation doesn’t import: I…"
date: "2022-08-21T15:28:15+00:00"
categories: ["cp"]
tags: ["Softaculous", "WordPress"]
image: "/blog/media/2022/08/image-10.png"
---

I recently moved a WordPress website, and after that I attempted using Softaculous to access the admin panel, however the installation doesn’t import:

![](/blog/media/2022/08/image-10-1024x340.png)

I checked the usual: folder/file permissions & owner, .htaccess and wp-config.php

Inside wp-config.php **DB_HOST** was defined as $_ENV{DATABASE_SERVER} and because Softaculous connects to the database to get site name and other information, the connection failed.

![](/blog/media/2022/08/image-12.png)

Simply setting **localhost** as the database name fixes the problem and the installation is now correctly imported into Softaculous.
