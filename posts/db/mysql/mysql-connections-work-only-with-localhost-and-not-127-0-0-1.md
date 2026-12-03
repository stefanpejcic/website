---
title: "MySQL connects with localhost but not 127.0.0.1"
description: "MySQL connections worked with localhost but failed with 127.0.0.1 because skip_name_resolve was enabled. How to check it and turn it off in my.cnf."
date: "2021-10-28T08:44:00+00:00"
updated: "2021-10-03T09:07:30+00:00"
categories: ["mysql", "db"]
tags: ["Networking"]
image: "/blog/media/2021/10/my_cnf-868x601-1.png"
---

Recently encountered a strange issue on client VPS that MySQL connections were working only when using localhost and not with 127.0.0.1 This was due to the fact that the client had enabled `skip_name_resolve` in his `my.cnf` file which prevents MySQL to do (DNS) host lookups.

You can find if skip_name_resolve is enabled by the following command:

```
mysql> SHOW GLOBAL VARIABLES LIKE 'skip_name_resolve';
+-------------------+-------+
| Variable_name     | Value |
+-------------------+-------+
| skip_name_resolve | ON    |
+-------------------+-------+
```

To disable skip-name-resolve simply comment it out or delete it from the my.cnf file.

```
nano -w /etc/my.cnf
```

Locate the mysqld block and comment or remove:

```
# Skip reverse DNS lookup 
skip-name-resolve
```

Save the file and restart MySQL or MariaDB:

```
service mysql restart
```

Unfortunately at the time of writing this article (Nov 2021) skip-name-resolve can’t be disabled from the terminal but only directly from the my.cnf file.

To enable it back on, just run:

```
mysql --disable-skip-name-resolve
```

Note that there is [an open feature request](https://bugs.mysql.com/bug.php?id=84002) for mysqld to support values on skip-name-resolve, eg.

```
mysqld --skip-name-resolve=false
```

So hopefully in the future we might be able to disable it from the terminal as well.
