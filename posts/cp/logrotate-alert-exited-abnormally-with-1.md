---
title: "logrotate 'ALERT exited abnormally with [1]': cPanel error_log not rotated"
seo_title: "logrotate exited abnormally: cPanel error_log not rotated"
description: "A user's error_log grew to 800 GB because logrotate failed with 'exited abnormally with [1]'. SELinux blocked rotation in public_html; here is the fix."
date: "2022-05-27T08:49:00+00:00"
updated: "2022-04-18T08:52:42+00:00"
categories: ["cp"]
image: "/blog/media/2022/04/image-105.png"
tags: ["Logs", "Disk space & inodes"]
---

On a VPS server running cPanel, I just ran into a disk consumption problem. One of the users’ error log files grew to nearly 800GB in less than 4 hours. As a result, the home partition became completely full, causing issues for all other cPanel accounts.

![](/blog/media/2022/04/image-106-1024x142.png)

*error_log*

By rotating the error log file when it reached 300MB in size, cPanel should have prevented this issue from ever occurring. But why didn’t it work?

Let’s first check the configuration: **WHM &gt; cPanel Log Rotation Configuration**

![](/blog/media/2022/04/image-107.png)

*WHM &gt; cPanel Log Rotation Configuration*

Because the error log file is already in rotation, let’s double-check that the size threshold isn’t too high: **WHM &gt; Tweak Settings &gt; Stats and Logs**

![](/blog/media/2022/04/image-108.png)

*WHM &gt; Tweak Settings &gt; Stats and Logs*

So, because the settings are correct and the file should have rotated after it hit 300MB in size, we’ll look for clues in the logs.

```
grep logrotate /var/log/messages
```

![](/blog/media/2022/04/image-109.png)

The message `logrotate: ALERT exited abnormally with [1]` comes from the `/etc/cron.daily/logrotate` script:

![](/blog/media/2022/04/image-110.png)

So logrotate failed to rotate the file, after some googling the cause of the issue is [SELinux](https://access.redhat.com/solutions/39006):

> SELinux denies logrotate to check the attributes of the rotated log file, this happens when logrotate has to rotate files outside of `/var/log` (defined in `logrotate.conf`).
>
> [RedHat KB](https://access.redhat.com/solutions/39006) – April 3 2014

So, in my situation, the solution is to add attributes to user files in the public_html folder:

```
semanage fcontext -a -t var_log_t '/home/*/public_html(/.*)?'
```
