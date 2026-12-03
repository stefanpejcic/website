---
title: "Disable Moodle automated backups"
description: "Turn off Moodle's automated course backups in two ways: set backup_auto_active to 0 in phpMyAdmin, or disable it under Site administration in Moodle."
date: "2022-08-21T08:42:00+00:00"
updated: "2022-08-08T08:50:19+00:00"
categories: ["moodle"]
image: "/blog/media/2022/08/chrome_KVNsQtnGi0.png"
tags: ["Backups", "phpMyAdmin"]
---

Here are 2 ways to disable Moodle Automated backups:

1. From the database (PHPMyAdmin)
2. From the admin account

---

## Disable Moodle backups from PHPMyAdmin

Login to PHPMyAdmin, select your database and under **mdl_config_plugins** set **0** for **backup_auto_active**

![](/blog/media/2022/08/chrome_KVNsQtnGi0-1024x513.png)

---

## Disable Moodle backups from admin

Under **Site administration &gt; Courses &gt; Backups &gt; Automated backup setup** set to ACTIVE **Disabled**

![](/blog/media/2022/08/image-8.png)
