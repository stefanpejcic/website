---
title: "Generate a list 📋 of all ✉️ email accounts on cPanel / WHM server"
description: "The following script will go through all your cPanel users and their domains, and print on the terminal a list of all current email accounts."
date: "2020-02-11T17:36:00+00:00"
updated: "2021-05-12T19:03:12+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["Email", "WHM"]
---

The following script will go through all your cPanel users and their domains, and print on the terminal a list of all current email accounts.

```
cat /etc/userdomains | sed "s/://g" | awk {'system("ls -1d /home/"$2"/mail/"$1"/* 2> /dev/null")'} | sed "s/\// /g" | awk {'print $5"@"$4'}
```
