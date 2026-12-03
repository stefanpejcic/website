---
title: "Run MTR every minute to catch network timeouts"
description: "Catch intermittent 'Connection timed out' errors: run mtr in report mode from cron every minute, log the output and check the log when the error appears."
date: "2022-07-31T18:21:40+00:00"
categories: ["linux"]
tags: ["Networking", "Cron jobs", "Logs"]
image: "/blog/media/2022/07/mtr.png"
---

From time to time I’m experiencing **Connection timed out** errors in cPanel &gt; Sent Summary and I need a way to run MTR at that exact time to troubleshoot the network problem.

![](/blog/media/2022/07/chrome_tKzt6IGhXQ.png)

For this I can create a new script, mtr.sh:

```
/usr/sbin/mtr -r -c 2 domain.com >> /root/mtr.log
```

- **-r** option puts mtr in report mode
- **-c** option prints statistics and exit

and set cron to run it every minute

```
* * * * * sh /root/mtr.sh
```

so the next time that error occurs I simply grep the mtr.log file for that time.

Another, more complicated solution involves [using a python script that is called by smokeping](https://gist.github.com/empireshades/2655872) – running only when the problem occurs.
