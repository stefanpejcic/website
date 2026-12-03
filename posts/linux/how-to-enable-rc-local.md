---
title: "Enable /etc/rc.local on systemd Linux"
description: "Make /etc/rc.local run at boot on a systemd server: enable the rc-local service, then create the file with 755 permissions and add your commands."
date: "2018-10-05T20:34:00+00:00"
updated: "2021-03-05T20:37:16+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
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
