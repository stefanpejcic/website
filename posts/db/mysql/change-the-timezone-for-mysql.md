---
title: "Check and change the MySQL time zone"
description: "Check which time zone MySQL uses, whether it comes from my.cnf or the OS, and change it for the session, globally or permanently with default-time-zone."
date: "2022-12-24T07:25:23+00:00"
updated: "2022-12-23T07:38:23+00:00"
categories: ["mysql"]
image: "/blog/media/2022/12/image-7.png"
---

Check the current timezone from MySQL:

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

---

You can set a different timezone on the OS and it will apply to mysqld after service restart, or to use different timezones for OS and for MySQL, set:

```
SET GLOBAL time_zone = '+8:00';
SET GLOBAL time_zone = 'Europe/Helsinki';
SET @@global.time_zone = '+00:00';
SET @@session.time_zone = "+00:00";
```

*Replace **+8:00** and **Europe/Helsinki** with [your timezone](https://docs.oracle.com/cd/E60665_01/mysql-cloud/UOMCS/GUID-B0117047-75FE-46FD-9D4F-F8BF5AD0542D.htm#UOMCS-GUID-B0117047-75FE-46FD-9D4F-F8BF5AD0542D).

to make the changes permanent:

```
nano /etc/my.cnf
```

and under [mysqld] section add:

```
default-time-zone = "+00:00"
```

save the file and restart mysqld service.
