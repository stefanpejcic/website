---
title: "Optimize all tables in a MySQL database"
description: "After deleting or updating many rows, run OPTIMIZE TABLE. This query generates the optimize command for every table in your databases in one go."
date: "2019-04-01T15:22:00+00:00"
updated: "2022-01-29T11:18:59+00:00"
categories: ["mysql"]
image: "/blog/media/2021/01/mysql_wallpaper_by_milesandryprower_d9o6y9z-fullview.jpg"
---

If you have deleted a large part of your table or updated many variable length rows, you should consider running the [optimize](https://dev.mysql.com/doc/refman/8.0/en/optimize-table.html) command.

If you want to quickly generate the optimize commands for every table in you database, executing the following MySQL statement:

```
select concat("optimize table " , TABLE_NAME , ';')

   from INFORMATION_SCHEMA.TABLES

where TABLE_SCHEMA <> 'information_schema' order by 1;
```
