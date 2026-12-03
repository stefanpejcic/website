---
title: "cPanel shows MySQL database size as 0 MB: fix"
description: "cPanel shows MySQL databases as 0 MB even though they hold data. Enable database disk usage counting in WHM or run the script that recalculates the sizes."
date: "2019-03-24T06:11:00+00:00"
updated: "2021-03-06T07:59:41+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["MySQL", "Disk space & inodes"]
---

You may see the mysql database size as zero in cPanel &gt;&gt; ‘Mysql Databases’ option, though the databases contains tables and data. In order to include the size of the databases while displaying disk usage in cPanel/WHM, perform either of the following steps:

**1.**  SSH to your server as root and edit the cpanel.config file

```
nano /var/cpanel/cpanel.config
```

Search for

```
disk_usage_include_sqldbs=0
```

and change to

```
disk_usage_include_sqldbs=1
```

If the parameter is not present, add it. Save the file and execute the following command:

```
/scripts/update_db_cache
```

OR

**2.** Login to the WHM, goto **Tweak Settings &gt;&gt; ‘SQL’** section and enable the following option: *When displaying disk usage in cpanel/WHM include Postgresql and MySQL*.

This will fix the issue.
