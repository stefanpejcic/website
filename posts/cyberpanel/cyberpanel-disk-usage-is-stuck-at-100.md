---
title: "CyberPanel disk usage stuck at 100% after raising the quota"
description: "CyberPanel still shows 100% disk usage after you raise a package quota because IncScheduler.py didn't run. Run it by hand, then update CyberPanel."
date: "2023-02-09T20:23:36+00:00"
updated: "2023-02-07T20:24:10+00:00"
categories: ["cyberpanel"]
image: "/blog/media/2023/02/image-5.png"
tags: ["Disk space & inodes"]
---

On CyberPanel the disk quota for the package was reached and then increased from 10000M to 20000M

![](/blog/media/2023/02/image-4.png)

but the Disk Usage is still showing 100% usage.

![](/blog/media/2023/02/image-5-1024x376.png)

This issue occurs on outdated CyberPanel installations because the IncScheduler.py script is not triggered when modifying the package. To resolve the problem, you can run the script manually:

```
/usr/local/CyberCP/bin/python /usr/local/CyberCP/plogical/IncScheduler.py Daily
```

And make sure to update CyberPanel because, on the newer versions, this is done automatically.

Source: [GitHub](https://github.com/usmannasir/cyberpanel/blob/749c4bcd166fe25b017781f1187d0d39775dc1f4/websiteFunctions/website.py#L2811)
