---
title: "CSF: Check if IP address is blocked on the firewall"
description: "Here are different methods to check if an IP address is blocked in Config Server Firewall (CSF) on cPanel."
date: "2021-05-12T17:01:00+00:00"
updated: "2021-05-11T17:13:16+00:00"
categories: ["cp"]
image: "/blog/media/2021/05/csf.png"
tags: ["CSF Firewall", "Firewall", "Networking"]
---

Here are different methods to check if an IP address is blocked in Config Server Firewall (CSF).

1. Check if an IP is blocked in CSF from the WHM

**WHM** &gt; **Config Server Firewall** &gt; **Search for IP**

![](/blog/media/2021/05/csf.png)

2. Check if an IP is blocked in CSF from the terminal:

```
csf -g IP-ADDRESS
```

3. Check if an IP is blocked in CSF from the lfd.log

```
grep 'IP-ADDRESS' /var/log/lfd.log
```
