---
title: "Move the MySQL data directory and keep phpMyAdmin working"
description: "Moved the MySQL data directory to another partition and phpMyAdmin shows Access denied? Point my.cnf and phpMyAdmin to the new socket and restart."
date: "2022-05-10T11:41:00+00:00"
updated: "2022-04-12T11:42:30+00:00"
categories: ["mysql", "cp", "linux", "php"]
tags: ["phpMyAdmin", "cPanel"]
image: "/blog/media/2022/04/image-79.png"
---

In a recent article, I discussed many [methods for removing the large ibdata file](/blog/?p=7920), one of which involves transferring the MySQL data directory to a different partition.

However, if you do so, you must also inform PHPMyAdmin of the location of the data, or you will receive an “Access denied” notice

In this example, I have a new file system mounted under /data and will use it for MySQL data.

---

**Step 1.** Edit my.cnf file

```
nano /etc/my.cnf
```

Find the datadir and socket entries under [mysql] and update them to point to the new data directory:

![](/blog/media/2022/04/image-77.png)

So in this example, I’m changing **/var** to **/data**

After updating the existing lines, we’ll need to add configuration for the `mysql` client. Add the following three lines at the end of that file:

```
[client]
port=3306
socket=/data/mysql/mysql.sock
```

![](/blog/media/2022/04/image-78.png)

---

**Step 2.** Restart MySQL

```
systemctl stop mysqld
systemctl start mysqld
```

---

Now We need to reconfigure PHPMyAdmin to use socket authentication and point to the new location of the MySQL socket.

**Step 3.** Edit the config.inc.php file

<table><tbody><tr><td>CentOS/RHEL</td><td>/etc/phpMyAdmin/config.inc.php</td></tr><tr><td>Ubuntu</td><td>/etc/phpmyadmin/config.inc.php</td></tr></tbody></table>

I’m using cPanel, so I will edit the **/usr/local/cpanel/base/3rdparty/phpMyAdmin/config.inc.php** file

```
nano /usr/local/cpanel/base/3rdparty/phpMyAdmin/config.inc.php
```

Change the socket and data_type. By default, the data_type would be set to **tcp**. Change it to **socket** instead and set the new location of the socket:

```
$cfg['Servers'][$i]['socket'] = '/data/mysql/mysql.sock';
$cfg['Servers'][$i]['connect_type'] = 'socket';
```

![](/blog/media/2022/04/image-79-1024x658.png)

**NOTE:** For cPanel, you also need to disable WHM MySQL monitoring to prevent restarts while making changes: *whmapi1 configureservice service=mysql enabled=1 monitored=0*

---

**Step 4.** restart Apache and you should be good to go.

```
service httpd restart
```
