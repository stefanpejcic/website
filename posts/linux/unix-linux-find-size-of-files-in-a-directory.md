---
title: "Find the size of a directory on Linux with du -sh"
description: "Check how big a directory is before you copy it: du -sh prints the total size of a folder in human-readable KB, MB or GB instead of every file in it."
date: "2022-08-12T09:29:24+00:00"
updated: "2022-08-12T09:29:24+00:00"
categories: ["linux"]
tags: ["Disk space & inodes"]
image: "/blog/media/2010/02/MobaXterm_Personal_20.3_0UYr6Hl4lh.png"
---

Wait… before I try to copy this directory recursively, how big is it?

```
du -sh /path/to/directory
```

![](/blog/media/2022/08/image-15.png)

-s : Display for the entire folder, not for all subfiles separately

-h : Display size in human-readable format: KB, GB, TB..
