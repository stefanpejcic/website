---
title: "Unix/Linux Find Size of Files in a Directory"
description: "-s : Display for the entire folder, not for all subfiles separately -h : Display size in human readable format: KB, GB, TB.."
date: "2022-08-12T09:29:24+00:00"
updated: "2022-08-12T09:29:24+00:00"
categories: ["linux"]
image: "/blog/media/2010/02/MobaXterm_Personal_20.3_0UYr6Hl4lh.png"
---

Wait… before I try to copy this directory recursively, how big is it?

```
du -sh /path/to/directory
```

![](/blog/media/2022/08/image-15.png)

-s : Display for the entire folder, not for all subfiles separately

-h : Display size in human-readable format: KB, GB, TB..
