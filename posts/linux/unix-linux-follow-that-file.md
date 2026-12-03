---
title: "Follow a log file live with tail -f or less"
description: "Watch a file update in real time with tail -f, handy for error logs, or open it in less and press Shift+F to follow it with less's search and scrolling."
date: "2017-07-04T13:19:00+00:00"
updated: "2021-02-16T13:22:35+00:00"
categories: ["linux"]
tags: ["Logs"]
image: "/blog/media/2020/11/linux.jpg"
---

In Linux/Unix command line you can follow a file with tail -f [filename]. As the file is updated, the screen will update. This is handy for following error logs, etc.

```
tail -f [filename]
```

I just learned from a co-worker that the ‘**less**’ command can do the same thing if you hit shift-F while viewing a file. Apparently, less does a lot more than I thought!

I think point and click interface is making me soft, I need to ‘man’ up and RTFM on some command line goodies.

```
$man less
```
