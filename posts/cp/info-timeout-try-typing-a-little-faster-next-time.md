---
title: "Pure-FTPd: Timeout - try typing a little faster next time"
description: "FTP uploads over a slow connection stopped with '[INFO] Timeout - try typing a little faster next time'. Set ForcePassiveIP in Pure-FTPd on cPanel to fix it."
date: "2022-09-19T14:07:00+00:00"
updated: "2022-08-15T14:13:00+00:00"
categories: ["cp", "linux"]
tags: ["FTP & SFTP"]
image: "/blog/media/2022/08/image-36.png"
---

When using FTP from a slow internet connection, files are not fully transferred, and the following error is recorded in the messages log: **[INFO] Timeout – try typing a little faster next time**

![](/blog/media/2022/08/image-36.png)

To resolve this, edit pureftpd configuration file:

```
nano /var/cpanel/conf/pureftpd/main
```

and add **ForcePassiveIP: ~**

![](/blog/media/2022/08/image-37.png)

Save the file, then rebuild configuration:

```
/usr/local/cpanel/scripts/setupftpserver pure-ftpd --force
```
