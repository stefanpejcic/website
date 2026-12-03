---
title: "Enable traceroute in cPanel"
description: "Let cPanel users run traceroute in the cPanel terminal: install the traceroute package on CentOS or Ubuntu and enable it in WHM Security Center in two steps."
date: "2022-11-26T12:28:45+00:00"
updated: "2022-11-22T12:33:29+00:00"
categories: ["cp", "linux"]
tags: ["WHM", "Networking"]
image: "/blog/media/2022/11/image-19.png"
---

For cPanel users to be able to use the traceroute command via terminal, traceroute has to be installed on the server and enabled in WHM settings.

Step 1. Install traceroute

Ubuntu:

```
apt-get install traceroute
```

CentOS:

```
yum install traceroute
```

![](/blog/media/2022/11/image-18-1024x354.png)

---

Step 2. Enable it under **WHM &gt; Security Center &gt; Traceroute Enable/Disable**

![](/blog/media/2022/11/image-19-1024x384.png)

that’s it, now users can use the traceroute command in the cPanel terminal:

![](/blog/media/2022/11/image-20.png)
