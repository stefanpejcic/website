---
title: "Change the default SSH port on a Linux server"
description: "Move SSH from port 22 to another port on Linux: pick a free port, change Port in sshd_config and restart the sshd service to apply the change."
date: "2020-01-03T13:37:00+00:00"
updated: "2021-03-06T07:58:28+00:00"
categories: ["linux"]
tags: ["SSH", "Security"]
image: "/blog/media/2020/11/linux.jpg"
---

By default on Linux servers **SSH runs on 22 port**. We can change the default SSH port for Linux server as an added security measure.

**NOTE:** Before changing the SSH port makes sure the new SSH port does not conflict with any known, used or blocked ports.

To change the SSH port on your Linux server follow the below steps:

1. Connect to server as the root user or switch the user **root** using the following command:

```
sudo su
```

3. Open the sshd_config file in your favorite text editor:

```
nano /etc/ssh/sshd_config
```

4. Find the following line

```
port 22
```

5. Change **22** to your desired port number. For example:

```
port 2802
```

6. Save the changes andrestart **ssh** services

```
service sshd restart
```
