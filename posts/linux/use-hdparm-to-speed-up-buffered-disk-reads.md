---
title: "Use hdparm to speed up buffered 💿 disk reads"
description: "As root, pico /etc/sysconfig/harddisks Source: “Linux (Red Hat 7.0+) Installation on the Compaq Armada E7400“"
date: "2017-01-27T09:16:00+00:00"
updated: "2021-03-06T08:05:42+00:00"
categories: ["linux"]
tags: ["buffer", "harddisk", "hdparm"]
image: "/blog/media/2020/11/linux.jpg"
---

As root, **pico /etc/sysconfig/harddisks**

```
USE_DMA=1
MULTIPLE_IO=16
EIDE_32BIT=1
LOOKAHEAD=1
EXTRA_PARMS= hdparm ?u1 /dev/hda
```

Source: “[Linux (Red Hat 7.0+) Installation on the Compaq Armada E7400](http://h10032.www1.hp.com/ctg/Manual/c01130067)“
