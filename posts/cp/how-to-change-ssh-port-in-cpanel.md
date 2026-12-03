---
title: "Change the SSH port on a cPanel server"
description: "Move SSH off port 22 on a cPanel server: uncomment Port in sshd_config, set a new port number and Protocol 2, then restart the sshd service to apply it."
date: "2022-08-12T09:42:32+00:00"
updated: "2022-08-12T09:42:32+00:00"
categories: ["cp"]
tags: ["Networking", "SSH"]
image: "/blog/media/2022/08/image-19.png"
---

In order to change the SSH port and protocol, you will have to edit **sshd_config**

```
nano /etc/ssh/sshd_config
```

![](/blog/media/2022/08/image-20-1024x580.png)

Change Protocol **2,1** -&gt; to Protocol 2
Change **#Port 22** -&gt; to some other port and uncomment it

Example:

```
Protocol 2
Port 2255
```

![](/blog/media/2022/08/image-19.png)

Then restart ssh service:

```
service sshd restart
```

![](/blog/media/2022/08/image-21.png)
