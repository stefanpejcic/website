---
title: "Kill a frozen program on Linux with kill"
description: "Find a frozen program's PID with ps aux and stop it with kill, force it with kill -9, or reload a daemon's configuration with kill -HUP."
date: "2021-03-06T08:09:43+00:00"
updated: "2021-03-06T08:09:43+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

Run **ps aux**to see a list of all running processes. To the right of the process name will be a process number (pid), like 606 or 1125 or 12856.

To kill the program, enter:

```
kill <pid>
```

If you’ve still got a problem, then try

```
kill -9 <pid>
```

This will definitely kill the program.

To kill a background process or daemon, use the HUP (hangup) parameter, which tells the program to kill itself, then restart & reread its configuration file:

```
kill -HUP <pid>
```
