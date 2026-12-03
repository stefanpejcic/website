---
title: "Š, Ć, Č, Đ, Ž lost in file names after unzip on Linux"
description: "Letters like Š, Ć, Č, Đ and Ž disappear from file names when you extract a zip on Linux. Set the file name encoding with unzip -O UTF-8 to keep them."
date: "2023-04-08T14:39:59+00:00"
updated: "2023-04-12T20:06:37+00:00"
categories: ["linux"]
image: "/blog/media/2023/03/2023-03-30_16-40.png"
---

After extracting an archive on Linux, ŠĆČĐŽ letters get removed in the file names:

![](/blog/media/2023/03/2023-03-30_16-40.png)

To resolve the issue, specify encoding when extracting:

```
unzip -O UTF-8 ARCHIVE_NAME.zip
```

Result:

![](/blog/media/2023/03/2023-03-30_16-42.png)
