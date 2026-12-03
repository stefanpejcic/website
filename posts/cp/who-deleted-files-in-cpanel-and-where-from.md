---
title: "Find who deleted files in cPanel and how"
description: "Find out who deleted files from a cPanel account: check the FTP log, the cPanel File Manager error_log and the shell history to see how the files were removed."
date: "2021-04-05T16:23:03+00:00"
categories: ["cp"]
tags: ["Logs"]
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
