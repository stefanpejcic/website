---
title: "Back up WordPress files and database over SSH"
description: "One command that backs up a WordPress site over SSH: dumps the database named in wp-config.php and copies the files into a folder with today's date."
date: "2023-03-16T13:45:44+00:00"
updated: "2023-02-24T09:33:17+00:00"
categories: ["wp", "linux", "mysql"]
image: "/blog/media/2023/02/chrome_fv2MgTNCAE.png"
tags: ["Backups", "SSH", "MySQL"]
---

This one-liner will backup your WordPress files and database into a directory name with today’s date.

```
mkdir -p ../backup/$(date +%Y-%m-%d) ; mysqldump $(grep DB_NAME wp-config.php | grep -v WP_CACHE_KEY_SALT | cut -d \' -f 4) | gzip > ../backup/$(date +%Y-%m-%d)/db.sql.gz ; rsync -ahv --exclude 'wp-content/backups' --exclude 'wp-content/cache' . ../backup/$(date +%Y-%m-%d)/
```
