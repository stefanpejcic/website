---
title: "Install 🛡️ CSF Firewall on RHEL / CentOS 8"
description: "ConfigServer (CSF) is advanced open-source firewall for Linux and here is how to install it on CENTOS 8 1. Disable firewalld 2. Install iptables 3. Start…"
date: "2019-01-28T18:44:00+00:00"
updated: "2021-03-06T08:01:47+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/installation.png"
tags: ["Firewall", "CentOS", "CSF Firewall"]
---

[ConfigServer](https://configserver.com/cp/csf.html) ([CSF](https://configserver.com/cp/csf.html)) is advanced open-source firewall for Linux and here is how to install it on CENTOS 8

#### 1. Disable firewalld

```
systemctl stop firewalld
systemctl disable firewalld
systemctl mask firewalld
```

#### 2. Install iptables

```
yum -y install iptables-services
touch /etc/sysconfig/iptables
touch /etc/sysconfig/ip6tables
```

#### 3. Start and enable the iptables service

```
systemctl start iptables
systemctl start ip6tables

systemctl enable iptables
systemctl enable ip6tables
```

#### 4. Install CSF and its dependencies

```
yum -y install perl perl-libwww-perl net-tools wget perl-GDGraph perl-LWP-Protocol-https
cd /opt
wget https://download.configserver.com/csf.tgz
tar xzf csf.tgz
cd /opt/csf
sh install.sh
cd /etc/csf
rm -rf /opt/csf
```

#### 5. Test your kernel modules

```
perl /usr/local/csf/bin/csftest.pl
```

That’s it, you’re done!

The basics on how to configure it are in the config file, located at **/etc/csf/csf.conf** and for more information read the full [README](https://download.configserver.com/csf/readme.txt) file.
