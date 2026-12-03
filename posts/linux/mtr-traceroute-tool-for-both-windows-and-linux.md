---
title: "MTR: traceroute and ping in one, on Linux and Windows"
description: "MTR combines ping and traceroute to show where packets get lost on the way to a server. Install and run it on Linux, or use WinMTR on Windows."
date: "2020-12-06T19:15:01+00:00"
updated: "2021-03-06T07:48:48+00:00"
categories: ["linux", "win"]
image: "/blog/media/2020/12/maxresdefault.jpg"
tags: ["Networking", "Windows"]
---

MTR is a traceroute tool that tests the network connections or path between your physical location and your hosting server. Combining the functionality of ping and traceroute, mtr allows you to constantly poll a remote server and see how the latency and performance changes over time.

## MTR on Linux

MTR is not installed by default on most systems. On Linux you can get it by typing the following commands.

Ubuntu/Debian:

```
sudo apt-get install mtr
```

CentOS/Fedora:

```
yum install mtr
```

Once it is installed, you can call it by typing:

```
mtr administrator.pejcic.rs
```

## MTR on Windows

For MTR test on Windows you will need to install WinMTR, you can download it [here.](https://sourceforge.net/projects/winmtr/)

Once installed, start WinMTR.

1. In the Host field, enter the domain name or IP address that you want to trace and press the start button.
2. Let it run for 30 seconds or more then hit the stop button.
3. Copy or export the result in text or HTML format
