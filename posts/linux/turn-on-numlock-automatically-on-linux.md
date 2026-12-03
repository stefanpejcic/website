---
title: "Turn on NumLock automatically on Linux"
description: "Add the following lines to /etc/rc.d/rc.local:"
date: "2003-01-27T09:37:00+00:00"
updated: "2022-08-12T09:16:09+00:00"
categories: ["linux"]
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
