---
title: "Install PIP 🐍 on CentOS 8"
description: "PIP is part of Extra Packages for Enterprise Linux (EPEL), so we first need to install EPEL: Confirm the install and hit enter to complete the install…"
date: "2021-02-27T20:11:10+00:00"
updated: "2021-03-06T08:47:44+00:00"
categories: ["linux"]
image: "/blog/media/2021/02/epel-install-centos-1024x388-1.png"
tags: ["Python", "CentOS"]
---

PIP is part of Extra Packages for Enterprise Linux (EPEL), so we first need to install EPEL:

```
yum install epel-release
```

Confirm the install and hit enter to complete the install process.

then we can install python-pip:

```
yum -y install python-pip
```

to verify the installation:

```
pip --help
```

**NOTE:** Make sure Python is installed prior to installing PIP.
