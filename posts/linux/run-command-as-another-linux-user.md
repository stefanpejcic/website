---
title: "Run a command as another user on Linux"
description: "Three ways to run a command as a different Linux user: sudo -u, su with -s and -c, and runuser -l, with the exact syntax for each one."
date: "2018-03-30T21:16:00+00:00"
updated: "2021-03-13T16:32:58+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2020/11/linux.jpg"
---

To run a command as another user on Linux, use:

```
sudo -u USERNAME COMMAND
```

or

```
su USERNAME -s /bin/bash -c COMMAND
```

or

```
runuser -l  USERNAME -c 'COMMAND'
```
