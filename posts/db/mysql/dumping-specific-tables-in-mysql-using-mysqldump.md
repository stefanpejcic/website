---
title: "Dump only specific tables with mysqldump"
description: "Dump one or more tables with mysqldump, or all except some with --ignore-table, export only data or only structure, and import the tables back."
date: "2022-11-07T15:41:13+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["mysql", "db"]
tags: ["Backups", "WordPress"]
image: "/blog/media/2021/01/mysql_wallpaper_by_milesandryprower_d9o6y9z-fullview.jpg"
---

To dump only specific tables, write their names after the database name:

```
mysqldump -u root -p DATABASE table1 table2 > dump.sql
```

To dump everything except some tables, use `--ignore-table`, once for every table and always with the database name in front:

```
mysqldump -u root -p DATABASE --ignore-table=DATABASE.table1 --ignore-table=DATABASE.table2 > dump.sql
```

| You want | Add |
| --- | --- |
| Only the rows, without `CREATE TABLE` | `--no-create-info` or `-t` |
| Only the structure, without rows | `--no-data` or `-d` |
| To overwrite rows that already exist on import | `--no-create-info --replace` |

## Example: keep the orders when you push a staging site

For high-traffic websites, I advise developing a stagging website if you make significant updates or even switch the WordPress theme entirely.

But one significant problem I encountered while moving from the staging site to the live one is that all database tables are updated, which could result in financial loss if the website receives multiple orders in a single minute.

To get around this, I first use the mysqldump command to export certain particular tables from the live website, then I push the staging to live and import the previously exported data.

```
mysqldump -u root -p yourdatabase wp_postmeta wp_posts > dump.sql
```

Without other options the dump contains `DROP TABLE` and `CREATE TABLE`, so on import these tables are replaced as a whole with the ones from the dump. Anything that was changed in them on staging is lost.

**NOTE:** `-t` does not choose the tables, although you can find that in many examples. It is short for `--no-create-info`, so a dump made with it has only `INSERT` lines. Importing it over rows that already exist stops with a duplicate key error, unless you also add `--replace`.

## Import the tables

```
mysql -u root -p yourdatabase < dump.sql
```

To see which tables are in a dump before you import it:

```
grep '^CREATE TABLE' dump.sql
```

For WordPress websites, you can also [use WPCLI to export only specific tables](https://wpxss.com/?p=15496).
