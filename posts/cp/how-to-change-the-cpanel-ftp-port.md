---
title: "Change the FTP port on a cPanel server"
description: "Make Pure-FTPd on cPanel listen on a port other than 21: add a Bind line in pure-ftpd.conf, restart the service and confirm the port is listening with netstat."
date: "2021-02-28T06:23:00+00:00"
updated: "2021-03-06T08:47:22+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["FTP & SFTP", "Networking"]
---

If you are looking to change the Ftp port on your server from 21 to a non-standard port say 2121, you need tweak the ‘bind’ option in the Ftp configuration file.  On a cPanel server with pure-ftp as a Ftp server, you need to edit the pure-ftpd.conf file

```
nano /etc/pure-ftpd.conf
```

Search for the line:

```
Bind 127.0.0.1,21
```

and add the following line below it

```
Bind *,2121
```

where, 2121 is the new port you want the Ftp server to listen to.

Save the Ftp configuration and restart the ftp service.

```
service pure-ftpd restart
```

Using the netstat command you can check if the new port is in ‘LISTEN’ state

```
netstat -al | grep 2121
```
