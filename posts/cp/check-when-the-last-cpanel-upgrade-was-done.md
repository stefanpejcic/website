---
title: "Check when the last cPanel Upgrade was done"
description: "First, get the current version of cPanel and just grep for that version number in update logs:"
date: "2021-03-18T18:32:00+00:00"
updated: "2021-03-17T18:36:43+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

First, get the current version of cPanel

```
cat /usr/local/cpanel/version
```

and just grep for that version number in update logs:

```
grep PUT-YOUR-VERSION-HERE /var/cpanel/updatelogs/*
```
