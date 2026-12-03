---
title: "MySQL ERROR 1227 (42000): you need the SUPER privilege for this operation"
seo_title: "Fix MySQL ERROR 1227: SUPER privilege needed on import"
description: "A database import failed with 'ERROR 1227 (42000): Access denied; you need the SUPER privilege' on a view definer. Grant the privilege or import as root."
date: "2022-06-12T12:05:00+00:00"
updated: "2022-06-13T11:29:02+00:00"
categories: ["mysql", "cp", "linux", "wp"]
image: "/blog/media/2022/05/image-21.png"
tags: ["WordPress"]
---

When migrating a WordPress website database import failed with the error:

```
mysql -u USERNAME -p DB-NAME < /PATH/dump.sql
```

ERROR 1227 (42000) at line 3258: **Access denied; you need (at least one of) the SUPER privilege(s) for this operation**

so I opened my dump file on the line at which the error occurs:

```
$ sed -n '3258' dump.sql
/*!50001 CREATE ALGORITHM=UNDEFINED */
```

![](/blog/media/2022/05/image-21.png)

So because I’m importing the SQL dump as an ordinary user, I lack permissions needed to create this view.

The solution:

1. Give required permissions to the MySQL user that is importing the file (not recommended)
2. Import the dump as a root mysql user

---

## Grant Permissions

Open MySQL and run:

```
GRANT ALL PRIVILEGES ON DB_NAME_HERE.* TO 'USERNAME_HERE'@'localhost';
```

---

## Import as root

Another solution is just to import the dump as a MySQL root user:

```
mysql -u root -p DB-NAME < /PATH and dump.sql
```

---

There are no errors and the view is created successfully:

![](/blog/media/2022/05/image-22-1024x356.png)
