---
title: "Fix wrong inode or disk usage numbers in cPanel"
description: "cPanel still shows old disk or inode usage after a package change. Delete the account's .cpanel/datastore folder, or run fixquotas for every account at once."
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
