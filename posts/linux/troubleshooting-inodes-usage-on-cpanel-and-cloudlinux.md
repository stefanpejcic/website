---
title: "Troubleshooting Inodes Usage on cPanel and CloudLinux"
description: "An Inode is a data structure used to store the metadata of a file. in cPanel - inode number represents the collective number of files and folders present in…"
date: "2021-10-19T17:55:00+00:00"
updated: "2021-10-02T17:58:55+00:00"
categories: ["linux", "cp", "lsws"]
image: "/blog/media/2021/10/K3jiBTVg82.png"
tags: ["Disk space & inodes", "cPanel", "CloudLinux", "Email", "SSH"]
---

An [Inode](https://en.wikipedia.org/wiki/Inode) is a data structure used to store the metadata of a file. in cPanel – inode number represents the collective number of files and folders present in your web hosting account.

## Check Inode usage inside cPanel

Most cpanel hosting providers provide an Inodes / File Usage widget:

![](/blog/media/2021/08/mceclip2.png)

## Check Inode usage from SSH

To check inode number of a single file or folder:

```
# ls -li file-name-here
```

Check total Inode usage via SSH for a single cPanel user:

```
find . | wc -l
```

Inode count of each subdirectory:

```
find . -printf "%h\n" | cut -d/ -f-2 | sort | uniq -c | sort -rn
```

## How to decrease Inode Usage in cPanel

Here are some of the most common ways to lower inode usage in Cpanel:

### Clear the .trash

Empty the trash bin regularly.

[![](/blog/media/2021/10/NDPqx0nNme-1024x517.png)](/blog/media/2021/10/NDPqx0nNme.png)

### Clear the cache files

cPanel &gt;&gt; LiteSpeed

[![](/blog/media/2021/10/K3jiBTVg82-1024x517.png)](/blog/media/2021/10/K3jiBTVg82.png)

### Remove unnecessary files

cPanel &gt;&gt; FileManager

### Clear old emails

cPanel &gt;&gt; Email Disk Usage

[![](/blog/media/2021/10/x94TAwQgbt-1024x517.png)](/blog/media/2021/10/x94TAwQgbt.png)
