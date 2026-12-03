---
title: "phpMyAdmin #1227: you need the SUPER, SET USER privilege"
description: "Adding a routine in phpMyAdmin on cPanel failed with '#1227 Access denied; you need the SUPER, SET USER privilege'. Enabling the event scheduler fixed it."
date: "2023-04-04T18:49:27+00:00"
categories: ["mysql", "cp"]
tags: ["phpMyAdmin", "cPanel"]
image: "/blog/media/2023/04/chrome_wdRKKXTBHJ.png"
---

While adding a routine from **cPanel &gt; PHPMyAdmin**, I was getting this error message –
**#1227 – Access denied; you need (at least one of) the SUPER privilege(s) for this operation**

![](/blog/media/2023/04/chrome_wdRKKXTBHJ.png)

First check if event scheduler is enabled on the server:

```
SHOW VARIABLES
WHERE VARIABLE_NAME = 'event_scheduler'
```

If it is not enabled, enable it from SQL:

```
SET GLOBAL event_scheduler = ON;
```

and to make it permanent, edit my.cnf

```
nano /etc/my.cnf
```

Add:

```
event_scheduler = 1
```

Save the file and restart mysql.

```
service mysqld restart
```
