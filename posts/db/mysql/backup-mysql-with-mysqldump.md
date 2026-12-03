---
title: "Back up MySQL with mysqldump (and restore it)"
description: "Back up MySQL databases with mysqldump: dump one database, all of them or single tables, compress with gzip, import the dump back and automate it with cron."
date: "2020-10-18T21:20:00+00:00"
updated: "2020-10-24T10:37:51+00:00"
categories: ["mysql"]
image: "/blog/media/2020/10/exporting-data-with-mysqldump-fFlB1140x600.png"
tags: ["Backups", "Cron jobs"]
---

[mysqldump](https://dev.mysql.com/doc/refman/8.0/en/mysqldump.html) command line tool is without doubt the most well known way to backup a MySQL database or multiple databases. Export options are text files containing multiple SQL statements or CSV files.

To dump an entire database simply connect to it using the right user/password combination and then select the database to be exported.

```
mysqldump -u [username] -p [database] > dump.sql
```

If you want to save the file as a .gzip (to save on disk space) then you should pipe it to `gzip`

```
mysqldump -u [username] -p [database] | gzip -3 > output_gzip.sql.gz
```

You can also dump one or multiple databases using the –databases followed by the database names:

```
mysqldump [options] --databases db_name
```

And to dump all databases you can use the –all-databases statement:

```
mysqldump [options] --all-databases
```

Or on Windows, because UTF-16 is not permitted as a connection character set so the dump file cannot be loaded correctly, use the `--result-file` option, which creates the output in ASCII format:

```
mysqldump -u [username] -p [database] --result-file=dump.sql
```

## Dumping a single table, or a selection of tables

To backup a single table or a selection of tables from a database use the following syntax:

- to export just the “foo” table from the “test_db” database:

```
mysqldump -u [username] -p test_db foo > dump1.sql
```

- and to export multiple tables, for example, “foo” and “bar” tables from the “test_db” database:

```
mysqldump -u [username] -p test_db foo bar > dump3.sql
```

## Import back tables exported with mysqldump

To import tables back into the database simply use the following:

```
mysql -u [username] -p [database] < dumpfile.sql
```

## Create a Script or CronJob for mysqldump

If you want to create a script or a cronjob that would use the mysqldump command you should create a .my.cnf file that contains your login details, for example:

```
[mysqldump]
user = my_mysql_username
password = my_password
```

then you can use that file in a script or cronjob:

```
mysqldump --defaults-file=/root/.my.cnf > output.sql
```
