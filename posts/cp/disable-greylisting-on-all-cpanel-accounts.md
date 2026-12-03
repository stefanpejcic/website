---
title: "Disable greylisting for all cPanel accounts"
description: "Turn off cPanel's greylisting for every account and domain on the server with one bash loop over /var/cpanel/users and the UAPI cPGreyList function."
date: "2023-02-28T12:22:17+00:00"
updated: "2023-02-10T12:26:27+00:00"
categories: ["cp"]
tags: ["Email", "Spam"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

Here is a simple one-liner that will disable the greylisting feature for all cPanel accounts on the server:

```
for i in $(\ls /var/cpanel/users) ; do uapi --user=$i cPGreyList disable_all_domains ; done
```
