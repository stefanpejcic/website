---
title: "Check the MySQL version in cPanel or on Linux: 6 ways"
description: "Six ways to check your MySQL or MariaDB version: cPanel Server Information, phpMyAdmin, mysql -V, the MySQL client, SHOW VARIABLES and the status command."
date: "2021-06-26T09:30:49+00:00"
categories: ["mysql", "cp", "linux"]
image: "/blog/media/2021/06/notepad_23Z4fPgsFR.png"
tags: ["cPanel", "phpMyAdmin", "MariaDB"]
---

By far MySQL is the most popular Relational database management system and knowing which MySQL version you are running can be important in some situations.

Here are different ways to check the version of the MySQL server installed on your WHM/ cPanel (or any Linux)

## From cPanel “Server information”

Log into your **cPanel**account and on the right side of the cPanel click the “Server Information” link

![](https://i.imgur.com/wl9dBoN.png)

*server information cpanel*

A new page will load where you can see a lot of details about your web hosting account, like Apache, PHP, MySQL, PERL, cPanel versions; server load, the status of the server services.

![](https://i.imgur.com/SuFqjtZ.png)

*mysql version on cpanel*

## From The PHPMyAdmin Interface

![](/blog/media/2021/06/chrome_rWjds1vOsT.png)

In PHPMyAdmin on the right side, under the “Database server” section you will see the “Server version” which is the current  MySQL or MariaDB version running on your server.

![](https://i.imgur.com/EUWUcOI.png)

*mysql version in phpmyadmin*

## From the command line

If you have SSH access to the server, here are several commands that can help to find the version of your MySQL.

```
mysqld -V
```

![](/blog/media/2021/06/WindowsTerminal_GrvxeS4ZgG.png)

*mysql -v*

## From the MySQL Client

```
mysql
```

![](/blog/media/2021/06/notepad_0PPxdaCa9B.png)

*mysql client*

## SHOW VARIABLES LIKE Statement

You can also run the following command for more details, like protocol version and InnoDB version:

```
SHOW VARIABLES LIKE "%version%";
```

![](/blog/media/2021/06/notepad_T8indf1I6e.png)

*mysql SHOW VARIABLES LIKE statement*

## STATUS Command

status command displays the version as well as the uptime of the MySQL server and other useful information.

```
mysql> status
```

![](/blog/media/2021/06/notepad_23Z4fPgsFR.png)

*mysql status command*
