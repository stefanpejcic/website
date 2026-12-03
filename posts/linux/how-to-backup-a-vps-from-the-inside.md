---
title: "How to backup a VPS from the inside"
description: "Here is how to backup a VPS “from the inside” Create a directory for the container: Create an archive vpsbackup.tar.gz of all files and place it in this…"
date: "2022-09-14T09:33:00+00:00"
updated: "2022-08-10T09:33:20+00:00"
categories: ["linux", "virtualbox", "virtualizor"]
image: "/blog/media/2022/08/MobaXterm_Personal_20.3_L2R6UCkkiZ.png"
tags: ["Backups"]
---

Here is how to backup a VPS “from the inside”

Create a directory for the container:

```
mkdir /backup
```

Create an archive vpsbackup.tar.gz of all files and place it in this folder:

```
tar -zcvpf /backup/vpsbackup.tar.gz --directory=/ --exclude=proc --exclude=sys --exclude=dev/pts --exclude=backup .
```

After a few minutes, depending on the disk size, the backup will be created.

![](/blog/media/2022/08/MobaXterm_Personal_20.3_L2R6UCkkiZ.png)

Send the backup to a remote server:

```
scp vpsbackup.tar.gz user@host:/path/to/copy
```

Extract files on another server:

```
tar -C /path/to/extract -zxvpf vpsbackup.tar.gz
```
