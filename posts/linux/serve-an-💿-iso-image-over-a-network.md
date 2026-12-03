---
title: "Serve an 💿 ISO image over a network"
description: "Let’s say you want to serve an ISO image of Red Hat 7.3 over a network so that others can mount and use it. To accomplish this goal, do the following: Now…"
date: "2002-01-27T09:34:00+00:00"
updated: "2021-01-27T09:36:59+00:00"
categories: ["linux", "kali"]
tags: ["CentOS", "Networking"]
image: "/blog/media/2020/11/linux.jpg"
---

Let’s say you want to serve an ISO image of Red Hat 7.3 over a network so that others can mount and use it. To accomplish this goal, do the following:

```
mkdir -p /pub/redhat/os
```

```
dd if=/dev/cdrom of=/pub/redhat/cd1.iso
```

```
mount -o loop /pub/redhat/cd1.iso /pub/redhat/os
```

Now server the ISO via HTTP, FTP, NFS, or Samba

Of course, all of the above is assuming you have an ISO image to serve in the first place. If you don’t know how, find out how to [Make an ISO image](/blog/linux/make-an-%f0%9f%92%bf-iso-image/).
