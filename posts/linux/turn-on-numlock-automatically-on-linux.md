---
title: "Turn on NumLock automatically at boot on Linux"
description: "Turn NumLock on at boot for every Linux console with a short setleds loop in /etc/rc.d/rc.local, so you never have to press it after a restart again."
date: "2022-08-12T09:16:09+00:00"
updated: "2022-08-12T09:16:09+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2020/11/linux.jpg"
---

Add the following lines to /etc/rc.d/rc.local:

```
echo -n "Turning on numlock ... "
  for tty in /dev/tty[1-6] /dev/tty1[2]; do
    setleds -D +num < $tty &
  done
echo "done "
```
