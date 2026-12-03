---
title: "Shell Script to Backup All MySQL databases"
description: "Here is a simple bash script that I use to backup all mysql databases from the server: Save it as backup-mysql.sh, make it executable and create a cron to…"
date: "2022-01-14T15:37:00+00:00"
updated: "2022-01-02T16:06:43+00:00"
categories: ["mysql", "linux"]
image: "/blog/media/2022/01/mysql-backup-script.png"
tags: ["Backups", "Bash scripting", "Malware"]
---

Here is a simple bash script that I use to backup all mysql databases from the server:

```
#! / bin / bash

TIMESTAMP = $ (date + "% F")

//backups will be stored in /backup/mysql
BACKUP_DIR = "/ backup / mysql"

MYSQL = / usr / bin / mysql

MYSQLDUMP = / usr / bin / mysqldump

mkdir -p "$ BACKUP_DIR / $ TIMESTAMP"

databases = `$ MYSQL" SHOW DATABASES; " | grep -Ev "(Database | information_schema | performance_schema)" `

for db in $ databases; do
  $ MYSQLDUMP --force --opt -u root --databases $ db | gzip> "$ BACKUP_DIR / $ TIMESTAMP / $ db.gz"
done

//remove backups after 30 days
find $ BACKUP_DIR / * -type d -ctime +29 -exec rm -rf}} \;

echo Databases Backup Task Completed On $ HOSTNAME
```

Save it as backup-mysql.sh, make it executable and create a cron to run it nightly:

```
sudo chmod +x /home/backup-mysql.sh
```

```
sudo crontab -e
```

```
0 3 * * *   backup-mysql >> backup-mysql.log 2>> backup-mysql.log
```
