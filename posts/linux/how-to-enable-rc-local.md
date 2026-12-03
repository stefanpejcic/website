---
title: "How to enable rc.local"
description: "To enable /etc/rc.local file run on system startup for server runing systemd, run: Then create /etc/rc.local file with 755 permission"
date: "2018-10-05T20:34:00+00:00"
updated: "2021-03-05T20:37:16+00:00"
categories: ["linux"]
image: "/blog/media/2021/03/rclocal.png"
---

To enable /etc/rc.local file run on system startup for server runing systemd, run:

```
systemctl enable rc-local
```

Then create /etc/rc.local file with 755 permission

```
touch /etc/rc.local
chmod 755 /etc/rc.local
```
