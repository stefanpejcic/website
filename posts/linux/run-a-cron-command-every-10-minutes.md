---
title: "Run a cron command every 10 minutes 🐧"
description: "Cron is a time-based job scheduler in Unix-like computer operating systems that allows you to run processes at specific periods of time. In this post I'll show…"
date: "2020-08-01T16:58:00+00:00"
updated: "2021-03-06T07:50:29+00:00"
categories: ["linux"]
tags: ["10 min", "cron", "cronjob", "schedule"]
image: "/blog/media/2020/10/LKvaH.png"
---

Cron is a time-based job scheduler in Unix-like computer [operating systems](/blog/category/linux/) that allows you to run processes at specific periods of time. In this post I’ll show you how to run a cronjob every 10 minutes.

The crontab format is **minute – hour – day of month – month – day of week** followed by the command to run. You can also use ***** which matches any value.

![crontab-every-10-minutes](/blog/media/2020/10/crontab-every-10-minutes-1024x576.jpg)

*crontab-every-10-minutes*

To fire a [cronjob command](https://crontab.guru/) every 10 minutes we will schedule it to run every hour at 10, 20, 30, 40, and 50th minute:

```
0,10,20,30,40,50 * * * * /path/to/command
```

We can also simplify the syntax like this:

```
*/10 * * * * /path/to/command
```

The ***/10** token will fire the cronjob every 10th minute.
