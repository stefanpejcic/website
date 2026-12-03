---
title: "Change the default mail address for all cPanel accounts"
description: "Set the Default Mail Address (catch-all) of every domain on a cPanel server to one email address with a single sed command over the /etc/valiases files."
date: "2021-02-28T18:35:00+00:00"
updated: "2021-03-06T08:47:11+00:00"
categories: ["cp"]
tags: ["Email"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

Here is how to mass change the “Default Mail Address” for all domains (existing accounts) in the server to a specific email address (user@example.com).

```
sed "s/^\*:.*/user@example.com/g" -i /etc/valiases/*
```
