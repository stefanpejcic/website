---
title: "Mount Linux (ext2) and Windows (vfat) floppies"
description: "Switch between Linux ext2 and Windows vfat floppy disks with two fstab entries for the same device, each mounted on its own mount point."
date: "2016-10-27T09:24:00+00:00"
updated: "2021-01-27T09:26:27+00:00"
categories: ["win", "kali", "linux"]
tags: ["Windows"]
image: "/blog/media/2021/01/windows-10-2018-insider-wallpaper.jpg"
---

To alternate between mounting a Linux-formatted (ext2) floppy disk and a Windows-formatted (vfat) floppy disk:

1. Create a directory like **/mnt/winfloppy**
2. As root, **pico /etc/fstab**
3. Enter the following into fstab:

```
/dev/fd0 /mnt/floppy ext2 noauto,user 0 0
/dev/fd0 /mnt/winfloppy vfat noauto,user 0 0
```
