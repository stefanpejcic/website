---
title: "I can’t remember the name of the command I need"
description: "The apropos command searches a database of commands, using keywords: Note that your keyword might not work. So try different keywords until it does! If…"
date: "2004-01-27T09:49:00+00:00"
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
