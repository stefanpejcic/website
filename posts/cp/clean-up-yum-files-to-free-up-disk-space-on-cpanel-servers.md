---
title: "Clean up yum cache to free disk space on cPanel servers"
description: "Every yum update leaves package cache files behind. Free disk space on a cPanel server by clearing the yum cache with yum clean all and checking what's left."
date: "2020-02-01T20:36:00+00:00"
updated: "2021-03-06T07:56:48+00:00"
categories: ["cp"]
image: "/blog/media/2021/02/yum23.png"
tags: ["CentOS", "Disk space & inodes"]
---

Every time you update yum it leaves package cache files on the server.

You can use the following commands to clean up yum files:

```
yum clean all
```

![Clean up yum files to free up disk space on cPanel servers](/blog/media/2021/02/yum23.png)
