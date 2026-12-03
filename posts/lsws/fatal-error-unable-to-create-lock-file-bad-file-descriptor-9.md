---
title: "503 error: Unable to create lock file: Bad file descriptor (9)"
description: "Sites returned 503 and the log showed 'Fatal Error Unable to create lock file: Bad file descriptor (9)'. Disabling and re-enabling CageFS for the user fixed it."
date: "2022-04-28T10:34:00+00:00"
updated: "2022-04-29T10:47:52+00:00"
categories: ["lsws", "apache", "cp", "php"]
tags: ["CloudLinux", "Logs"]
image: "/blog/media/2022/04/image-130.png"
---

503 error on user websites caused by CageFS

![](/blog/media/2022/04/image-123.png)

Check the logs

```
tail /var/log/apache2/stderr.log
```

Fri Apr 29 12:32:02 2022 (95855): **Fatal Error Unable to create lock file: Bad file descriptor (9)**

![](/blog/media/2022/04/image-130.png)

To fix the issue follow this guide: [Apache: Fatal Error Unable to create lock file: Bad file descriptor (9)](https://support.cpanel.net/hc/en-us/articles/360051787413-Apache-Fatal-Error-Unable-to-create-lock-file-Bad-file-descriptor-9-)

[Disable CsageFS](https://docs.cloudlinux.com/command-line_tools/#cagefs) for that user:

```
/usr/sbin/cagefsctl --disable $username
```

and enable it back:

```
/usr/sbin/cagefsctl --enable $username
```
