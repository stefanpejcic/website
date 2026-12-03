---
title: "ŠĆČĐŽ letters in filenames get lost after extracting zip archive on Linux"
description: "ŠĆČĐŽ letters in filenames get lost alter extracting zip archive on Linux"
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
