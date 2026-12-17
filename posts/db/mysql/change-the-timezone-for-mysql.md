---
title: "Check and change the MySQL time zone"
description: "Check the MySQL time zone, change it for new connections with SET GLOBAL or permanently in my.cnf, and fix the Unknown or incorrect time zone error."
date: "2022-12-24T07:25:23+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["mysql"]
image: "/blog/media/2022/12/image-7.png"
---

To check the MySQL time zone, run:

```
SELECT @@global.time_zone, @@session.time_zone, @@system_time_zone;
```

To change it until the next restart, run `SET GLOBAL time_zone = '+02:00';`. To change it permanently, add `default-time-zone` to the configuration file. Both are explained below.

## Check the MySQL time zone

Check the difference between the MySQL time and UTC:

```
SELECT TIMEDIFF(NOW(), UTC_TIMESTAMP);
```

![](/blog/media/2022/12/image-3.png)

OR

```
select now();
```

![](/blog/media/2022/12/image-7.png)

To check where the timezone is loaded from use:

```
SELECT @@session.time_zone;
SELECT @@global.time_zone;
```

![](/blog/media/2022/12/image-4.png)

If it is set to SYSTEM then it is using either timezone defined inside the my.cnf file or from the OS.

Check my.cnf:

```
grep time /etc/my.cnf
```

![](/blog/media/2022/12/image-6.png)

Check OS timezone:

```
date
```

![](/blog/media/2022/12/image-5.png)

## Change the MySQL time zone

You can set a different timezone on the OS and it will apply to mysqld after service restart, or to use different timezones for OS and for MySQL, set:

```
SET GLOBAL time_zone = '+8:00';
SET GLOBAL time_zone = 'Europe/Helsinki';
SET @@global.time_zone = '+00:00';
SET @@session.time_zone = "+00:00";
```

*Replace **+8:00** and **Europe/Helsinki** with [your timezone](https://docs.oracle.com/cd/E60665_01/mysql-cloud/UOMCS/GUID-B0117047-75FE-46FD-9D4F-F8BF5AD0542D.htm#UOMCS-GUID-B0117047-75FE-46FD-9D4F-F8BF5AD0542D).

**SET GLOBAL** applies only to new connections. The connection you are in keeps the old time zone, so `SELECT NOW();` looks unchanged until you reconnect.

### Unknown or incorrect time zone

Names like `Europe/Helsinki` work only if the time zone tables are loaded. If they aren't, you get:

```
ERROR 1298 (HY000): Unknown or incorrect time zone: 'Europe/Helsinki'
```

Load them from the system and try again (on newer MariaDB versions the command is `mariadb-tzinfo-to-sql`):

```
mysql_tzinfo_to_sql /usr/share/zoneinfo | mysql -u root -p mysql
```

An offset like `+02:00` works without these tables, but it doesn't follow daylight saving time.

## Make the change permanent

On MySQL 8 one command is enough, it survives a restart:

```
SET PERSIST time_zone = '+00:00';
```

On MariaDB and older MySQL versions edit the configuration file:

```
nano /etc/my.cnf
```

and under [mysqld] section add:

```
default-time-zone = "+00:00"
```

save the file and restart mysqld service.

Reconnect and check the result:

```
SELECT @@global.time_zone, NOW();
```
