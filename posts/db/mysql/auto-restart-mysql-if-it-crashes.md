---
title: "Auto-restart MySQL and MySQL Router when they crash"
description: "Restart MySQL automatically after a crash with a one-line cron job or a small watchdog script, and make MySQL Router restart on failure with systemd."
date: "2022-08-14T09:16:00+00:00"
updated: "2022-11-09T17:56:29+00:00"
categories: ["mysql"]
tags: ["Cron jobs", "Bash scripting"]
image: "/blog/media/2021/01/mysql_wallpaper_by_milesandryprower_d9o6y9z-fullview.jpg"
---

Here is a small script that will restart the MySQL service in case it crashes.

```
* * * * * /sbin/service mysql status || service mysql start
```

Add it to /etc/crontab to run every minute.

---

More complex script that does the same thing 😀

```
#!/bin/sh

while [ "1" -eq "1" ]; do

ERR=1
if [ -f /var/lib/mysql/mysql.sock ]; then
    kill -0 `cat /var/lib/mysql/mysql.sock` 2>/dev/null
    ERR=$?
fi

if [ $ERR -ne 0 ]; then
    sleep 10
    if [ -f /var/lib/mysql/mysql.sock ]; then
        kill -0 `cat /var/lib/mysql/mysql.sock` 2>/dev/null
        ERR=$?
    fi
fi

if [ $ERR -ne 0 ]; then
    if [ -f /usr/sbin/service ]; then
        /usr/sbin/service mysqld start
    else
        if [ -f /sbin/service ]; then
            /sbin/service mysqld start
        else
            service mysqld start
        fi
    fi
fi
sleep 2

done
```

---

Here is also how to configure MySQL Router to auto-restart in case of failure using systemd:

```
nano /usr/lib/systemd/system/mysqlrouter.service
```

and add: **Restart=on-failure** right after the “ExecStart” line:

![](/blog/media/2022/11/image-7.png)

To make the changes take effect, systemd must be told to reload the unit files:

```
systemctl daemon-reload
```
