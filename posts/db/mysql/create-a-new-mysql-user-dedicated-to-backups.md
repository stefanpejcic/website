---
title: "Create a MySQL user for backups (least privileges)"
description: "Don't back up MySQL as root. Create a dedicated backup user with only SELECT, SHOW VIEW, RELOAD, EVENT, TRIGGER and LOCK TABLES, ready for mysqldump."
date: "2022-05-15T11:49:00+00:00"
updated: "2022-04-13T14:23:23+00:00"
categories: ["mysql", "db"]
image: "/blog/media/2022/04/image-80.png"
tags: ["Backups", "Security"]
---

I recommend setting a new MySQL user for backups and never using the root MySQL account to do backups.

**Step 1.** Log on to MySQL as root:

```
mysql -u root -p
```

---

**Step 2.** Create a new user and grant all necessary permissions:

```
CREATE USER 'backup_user_name'@'localhost' IDENTIFIED BY 'my_pass';
GRANT SELECT, SHOW VIEW, RELOAD, EVENT, TRIGGER, LOCK TABLES ON *.* TO 'backup_user_name'@'localhost';
```

![](/blog/media/2022/04/image-80.png)

Now you can use that user for [backing up MySQL databases](/blog/db/mysql/shell-script-to-backup-all-mysql-databases/).
