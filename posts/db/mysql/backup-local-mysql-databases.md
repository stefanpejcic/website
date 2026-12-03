---
title: "Back up all local MySQL databases with a script"
description: "A short script that dumps every local MySQL database to its own file, to run from a daily cron job or extend to copy the backups to another machine."
date: "2017-01-18T19:55:00+00:00"
updated: "2021-03-06T08:05:58+00:00"
categories: ["mysql", "db"]
tags: ["Backups", "Cron jobs"]
image: "/blog/media/2021/01/mysql_wallpaper_by_milesandryprower_d9o6y9z-fullview.jpg"
---

Put it in a daily cronjob if you like, or extend it to copy the backup to another machine:

```bash
#!/bin/bash

# Path to where you want to backup mysql databases.
opath=/Users/username/Sites/Backups/mysql/

# Local mysql details. Make a username with only read access. Allow SELECT, LOCK TABLES.
mysqlhost=127.0.0.1
username=read_only_user
password=read_only_password

# Get current date and temporary directory.
date=$(date "+%Y-%m-%d-%H%M%S")
cpath=$opath/incomplete_back-${date}

	if [ -d $cpath ]
	then
		filler="just some action to prevent syntax error"
	else
		echo Creating $cpath
		mkdir -p $cpath
	fi
	
	#
	# Make backups. Adjust paths to binaries if necessary.
	#
	/usr/local/mysql/bin/mysql -s -r -u${username} -p${password} -e 'show databases' | while read db; do /usr/local/mysql/bin/mysqldump -u${username} -p${password} $db -r ${cpath}/${db}.sql; [[ $? -eq 0 ]] && /usr/bin/gzip ${cpath}/${db}.sql; done
	
	#
	# Symlink to latest backup.
	#
	mv $opath/incomplete_back-$date $opath/back-$date \
	&& rm -f $opath/current \
	&& ln -s back-$date $opath/current
```

The script is [backup.mysql.local.sh](https://gist.github.com/xavez/7839100) by xavez on GitHub. Set `opath` to your backup folder and use a MySQL user that only has `SELECT` and `LOCK TABLES`. The paths `/usr/local/mysql/bin/` are from macOS; on Linux change them to `/usr/bin/mysql` and `/usr/bin/mysqldump`. Each run creates a `back-<date>` folder with one gzipped `.sql` file per database, and `current` always points to the latest one.

To run it every night at 2:00, add it to root's crontab with `crontab -e`:

```
0 2 * * * /bin/bash /root/backup.mysql.local.sh
```
