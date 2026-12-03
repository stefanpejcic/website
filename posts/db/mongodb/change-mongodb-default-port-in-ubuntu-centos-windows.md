---
title: "Change the MongoDB default port on Ubuntu, CentOS or Windows"
description: "Move MongoDB off port 27017: change the port in mongod.conf or mongod.cfg, restart the service and allow the new port in SELinux on CentOS."
date: "2020-09-24T21:16:00+00:00"
updated: "2021-03-06T07:50:15+00:00"
categories: ["mongodb"]
tags: ["Networking", "CentOS", "Windows", "Ubuntu"]
image: "/blog/media/2020/10/maxresdefault.jpg"
---

The default port that MongoDB runs on is 27017 and to change it we have to edit MongoDB’s main configuration file, which for Linux Ubuntu/CentOS is **mongod.conf** and for Windows its [**mongod.cfg**](https://www.configserverfirewall.com/mongodb/install-mongodb-windows/#mongodb-configuration-file).

So open the file with your favorite editor and locate the line that says:

```
port: 27017
```

And change the value to your new port number:

```
port: 25000
```

Then you have to restart the mongod service:

```
systemctl restart mongod.service
```

or

```
service mongodb restart
```

In CentOS you also need to configure Selinux to allow new port:

```
semanage port -a -t mongod_port_t -p tcp 25000
```
