---
title: "⚠️ cPanel pure-ftpd: [ERROR] Illegal load limit: 0"
description: "If you receive the following error message in the /var/log/messages file while restarting the pure-ftpd service, the problem is in the ftp configuration…"
date: "2021-02-17T05:54:00+00:00"
updated: "2021-03-06T08:49:40+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["FTP & SFTP"]
---

If you receive the following error message in the /var/log/messages file while restarting the pure-ftpd service, the problem is in the ftp configuration file at /etc/pure-ftpd.conf

***pure-ftpd: (?@?) [ERROR] Configuration error: Illegal load limit: 0***

Edit the pure-ftp configuration file and search for

```
MaxLoad = 0
```

change it to

```
MaxLoad = 4    (value should be above 0)
```

Save the file and restart the service:

```
/etc/init.d/pure-ftpd restart
```
