---
title: "Watch the Exim log in real time"
description: "See what every Exim process is doing right now with exiwhat, and follow the Exim main log live with tail -f /var/log/exim_mainlog on a cPanel server."
date: "2020-08-05T20:37:00+00:00"
updated: "2021-03-06T07:50:23+00:00"
categories: ["linux", "cp"]
image: "/blog/media/2021/03/exiwhat.png"
tags: ["Exim", "Logs"]
---

exiwhat displays what each instance of exim is currently involved with:

```
exiwhat
```

To monitor the exim log in realtime, use the tail command:

```
tail -f /var/log/exim_mainlog
```
