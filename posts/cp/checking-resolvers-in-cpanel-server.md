---
title: "Check and fix DNS resolvers on a cPanel server"
description: "DNS lookups fail when a cPanel server has no working resolvers. How to check /etc/resolv.conf, add reliable nameservers and test that resolution works again."
date: "2020-06-13T05:58:00+00:00"
updated: "2021-02-13T06:01:05+00:00"
categories: ["cp"]
tags: ["DNS", "Networking"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

If you are having DNS problems, ensure that the server has a list of functional resolvers. Resolvers allow the server to find IP addresses corresponding to domain names by communicating with DNS servers.

If you need to add resolvers to your server:

```
nano /etc/resolv.conf
```

If no resolvers have been entered into the configuration file:

```
nameserver $IP
```

*where **$IP** is meant to represent the IP address of the resolver.

You should be able to obtain at least 2 resolvers from your data center.

To make sure the resolver is working properly open a terminal session and type:

```
host example.com
```

If results are returned to the server, the resolvers have been properly configured.
