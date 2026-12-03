---
title: "WHO deleted files in cPanel and where from"
description: "Check the following log files:/var/log/messages - to check if the files were deleted using FTP, file manager or using shell access."
date: "2021-04-05T16:23:03+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

Check the following log files:

To check if the files were deleted using FTP

```
/var/log/messages
```

To check if the files were deleted using file manager

```
/usr/local/cpanel/logs/error_log
```

If the files were deleted using shell access

```
history
```
