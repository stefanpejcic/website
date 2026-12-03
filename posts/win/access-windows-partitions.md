---
title: "Mount a Windows FAT32 partition on Linux with fstab"
description: "Mount a Windows FAT32 data partition on Linux at boot with an fstab line that gives all users read and write access, and create the mount point first."
date: "2017-01-27T09:20:00+00:00"
updated: "2021-03-06T08:05:35+00:00"
categories: ["win"]
tags: ["Windows", "File permissions"]
image: "/blog/media/2021/01/windows-10-2018-insider-wallpaper.jpg"
---

As root, **pico /etc/fstab**

Add this line:

```
/dev/hda8 /windata vfat user,umask=000,rw 0 0
```

Make sure that /dev/hda8 is in fact pointing at your Windows data partition.

Note also that this assumes that the Windows data partition is formatted as FAT32, hence the “vfat”.

Before you can actually mount your Windows partition, you need to **mkdir /windata**as root.

**Note** that originally I had this line in **/etc/rc.d/init.d/rc.loca**l:

```
mount -t vfat -w -o user,umask=000 /dev/hda7 /mnt/windata
```
