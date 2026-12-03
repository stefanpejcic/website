---
title: "MariaDB fails: Failed at step NAMESPACE spawning /bin/sh: Invalid argument"
seo_title: "Fix MariaDB 'Failed at step NAMESPACE spawning /bin/sh'"
description: "MariaDB won't start on an OpenVZ VPS with 'Failed at step NAMESPACE spawning /bin/sh: Invalid argument'. Comment out PrivateDevices in the service file to fix it."
date: "2021-11-30T20:02:42+00:00"
updated: "2022-01-29T11:21:59+00:00"
categories: ["cyberpanel", "linux", "mysql"]
image: "/blog/media/2021/11/chrome_qEwlKegO7Y.png"
tags: ["MariaDB"]
---

Recently on a VPS running Cyberpanel, MariaDB service failed with the error: Failed at step NAMESPACE spawning / bin / sh: Invalid argument

![](/blog/media/2021/11/MobaXterm_Personal_20.3_blIgpeMj5p.png)

For VPS based on the openvz that are using old kernel you need to edit the service file to fix the problem:

```
nano /usr/lib/systemd/system/mariadb.service
```

Find the following value PrivateDevices = true and comment it by putting # before it so that it does not run.

![](/blog/media/2021/11/MobaRTE_MvUzCAjx5n.png)

Afterwards, run the following commands:

```
systemctl daemon-reload
```

and to start mariadb:

```
service mariadb stop
service mariadb start
```

then check its status:

![](/blog/media/2021/11/MobaXterm_Personal_20.3_kTwOWgWAbG-1024x252.png)
