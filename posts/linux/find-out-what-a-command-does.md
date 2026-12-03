---
title: "Find out what a command does ❓"
description: "At the command line, run: This will give you a one-line summary of a command. If whatis doesn’t work, the whatis database may not be built yet. To build…"
date: "2020-03-27T09:12:00+00:00"
updated: "2021-03-06T07:52:49+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

At the command line, run:

```
whatis <command>
```

This will give you a one-line summary of a command.

If whatis doesn’t work, the whatis database may not be built yet. To build the whatis database, enter this:

```
/usr/sbin/makewhatis
```
