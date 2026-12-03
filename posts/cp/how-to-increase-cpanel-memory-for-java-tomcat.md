---
title: "Increase Java memory for Tomcat on cPanel"
description: "Raise the Java heap for Tomcat on a cPanel server by setting Xmx and Xms in /var/cpanel/tomcat.options and restarting Tomcat with restartsrv."
date: "2022-08-12T10:09:19+00:00"
updated: "2022-08-12T10:09:19+00:00"
categories: ["cp"]
tags: ["Tomcat"]
image: "/blog/media/2011/07/MobaXterm_Personal_20.3_aPh2Hk9t0L.png"
---

In order to increase the memory limit for Java, perform the following steps, create a new file:

```
nano /var/cpanel/tomcat.options
```

Insert the following 2 lines:

```
Xmx200M
Xms100M
```

Where Xmx is the upper limit and Xms is the lower limit. You have to replace the values as per your requirement. Save the file and restart the tomcat service:

```
/scripts/restartsrv tomcat
```
