---
title: "Allow root SSH login on a CentOS cloud image"
description: "CentOS cloud images say 'Please login as the user centos rather than root'. Clean root's authorized_keys and set PermitRootLogin to log in as root."
date: "2021-04-08T19:05:31+00:00"
categories: ["linux"]
image: "/blog/media/2021/04/logo_centos.png"
tags: ["CentOS", "SSH"]
---

If you’ve installed the official CentOS image, after trying to login as root you will see the following message: “Please login as the user “centos” rather than the user “root”. Here is how to permit root login in CentOS:

1. Login as “centos” user and switch to root: sudo -s
2. nano /root/.ssh/authorized_keys and remove everything before “sh-rsa”
3. nano /etc/ssh/sshd_config and uncomment the line “PermitRootLogin yes”
4. systemctl restart sshd
