---
title: "Find a Linux command by keyword with apropos"
description: "Can't remember a command's name? Search the man page database by keyword with apropos, and rebuild the whatis database when it finds nothing."
date: "2021-01-27T09:50:32+00:00"
updated: "2021-01-27T09:50:32+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

The **apropos**command searches a database of commands, using keywords:

```
apropos <keyword>
```

Note that your keyword might not work. So try different keywords until it does!

If **apropos**does not work, you probably need to rebuild the whatis database with this command:

```
/usr/sbin/makewhatis
```
