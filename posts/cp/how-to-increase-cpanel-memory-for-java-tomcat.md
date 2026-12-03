---
title: "How to Increase cPanel Memory for Java TomCat"
description: "In order to increase the memory limit for Java, perform the following steps, create a new file: /var/cpanel/tomcat.options"
date: "2011-07-15T06:21:00+00:00"
updated: "2022-08-12T10:09:19+00:00"
categories: ["cp"]
tags: ["cpanel", "how to", "java", "memory", "tomcat"]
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
