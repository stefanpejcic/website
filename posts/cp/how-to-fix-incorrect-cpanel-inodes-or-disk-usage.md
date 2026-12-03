---
title: "Fix Incorrect cPanel Inodes or Disk Usage"
description: "To refresh the data for a single cpanel account simply delete the .cpanel/datastore directory for that account."
date: "2023-12-10T12:35:43+00:00"
categories: ["cp"]
image: "/blog/media/2023/12/image.png"
tags: ["Disk space & inodes"]
---

When you change a package for a cpanel account,new limits are applied immediately but the statistics section in the dashboard still shows old info.

To refresh the data for a single cpanel account simply delete the *.cpanel/datastore* directory for that account.

![](/blog/media/2023/12/image.png)

To refresh the data for all cPanel accounts run the script:

```
/scripts/fixquotas -force
```
