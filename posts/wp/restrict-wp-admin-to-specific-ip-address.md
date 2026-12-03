---
title: "Restrict 🚫 wp-admin to specific IP address"
description: "To restrict access to the WordPress admin area (wp-admin) create a new file .htaccess inside your wp-admin folder and put the following code snippet…"
date: "2021-03-11T19:19:00+00:00"
updated: "2021-03-16T06:36:42+00:00"
categories: ["wp"]
image: "/blog/media/2021/02/deny-code-1024x141-1.png"
tags: ["Networking"]
---

To restrict access to the WordPress admin area (wp-admin) create a new file .htaccess inside your wp-admin folder and put the following code snippet:

```
order deny, allow
allow from 123.456.7.8
deny from all
```

Replace 123.456.7.8 with your IP.

You can [check your public IP address here](https://www.google.com/search?q=whats+my+ip).
