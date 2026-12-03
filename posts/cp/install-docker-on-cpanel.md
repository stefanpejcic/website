---
title: "Install Docker on cPanel"
description: "Install Docker on a cPanel server with the official script, enable it at boot and whitelist the Docker network in CSF, plus why it can be a security risk."
date: "2022-08-17T14:39:00+00:00"
updated: "2022-08-05T14:47:41+00:00"
categories: ["cp", "docker"]
image: "/blog/media/2022/08/install-docker-on-cpanel.png"
tags: ["CSF Firewall", "Security"]
---

Side note: I think it’s a bad idea to run Docker on cPanel because, if a user is given root access inside the container, they are just one kernel exploit away from gaining control of the entire server.

## 1. Install Docker on cPanel

From the terminal run:

```
curl -fsSL https://get.docker.com/ | sh
```

![](/blog/media/2022/08/image-4.png)

```
systemctl start docker
```

And add it to systemctl so that it starts after reboot:

```
systemctl enable docker
```

---

## 2. Allow Docker in CSF

Edit /etc/csf/csf.conf and change DOCKER = “0” to DOCKER = “**1**“

![](/blog/media/2022/08/image-7.png)

Whitelist the docker network

```
csf -a 172.17.0.0/24
```

then restart csf:

```
csf -ra
```

---

or from **WHM &gt; ConfigServer Firewall &gt; Firewall Configuration**

![](/blog/media/2022/08/image-5.png)

and whitelist Docker network:

![](/blog/media/2022/08/image-6.png)

---

That completes the installation of Docker on cPanel.
