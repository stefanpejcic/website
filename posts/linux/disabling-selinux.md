---
title: "Disable SELinux temporarily or permanently"
description: "Turn off SELinux right away with setenforce 0, or disable it permanently by setting SELINUX=disabled in /etc/selinux/config and rebooting."
date: "2022-09-11T07:45:00+00:00"
updated: "2022-08-10T09:10:00+00:00"
categories: ["linux"]
tags: ["Security", "CentOS"]
image: "/blog/media/2022/08/MobaXterm_Personal_20.3_BpISlMbEyO.png"
---

To disable [SELinux](https://www.redhat.com/en/topics/linux/what-is-selinux) for this boot:

```
setenforce 0
```

To permanently disable SELinux edit the configuration file:

```
nano /etc/selinux/config
```

or

```
nano /etc/sysconfig/selinux
```

find SELINUX=**enforcing** and replace it with SELINUX=**disabled**

![](/blog/media/2022/08/MobaXterm_Personal_20.3_BpISlMbEyO.png)

then reboot the system.
