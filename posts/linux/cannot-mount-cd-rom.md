---
title: "Linux: cannot mount the CD-ROM drive"
description: "Old Linux can't mount the CD-ROM? Rebuild the module dependencies with depmod, then load the cdrom kernel module with insmod for your kernel version."
date: "2016-01-27T09:28:00+00:00"
updated: "2021-01-27T09:31:09+00:00"
categories: ["linux", "kali"]
image: "/blog/media/2020/11/linux.jpg"
---

In order, try these solutions:

As root, type:

```
/sbin/depmod -ae
```

As root, type (replace “2.4.7-10” with your kernel number):

```
insmod /lib/modules/2.4.7-10/kernel/drivers/cdrom/cdrom.o
```
