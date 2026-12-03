---
title: "/etc/fstab explained: the six fields"
description: "What each of the six fields in an /etc/fstab line means, using a line that mounts a Windows FAT32 partition on Linux as the example to explain them."
date: "2017-12-05T09:27:00+00:00"
updated: "2022-08-12T10:43:18+00:00"
categories: ["win"]
image: "/blog/media/2021/01/windows-10-2018-insider-wallpaper.jpg"
---

In [Access Windows partitions](/blog/win/access-windows-partitions/), I suggested inserting this line into /etc/fstab:

```
/dev/hda8 /windata vfat user,umask=000,rw 0 0
```

Notice that there are six sections to the above line, each separated by a space (notice also that there are no spaces after the commas). Here’s what each of those sections are:

```
<partition name> <mount point> <partition type> <mount options> <backup dump> <pass>
```
