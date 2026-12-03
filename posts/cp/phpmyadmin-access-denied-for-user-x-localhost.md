---
title: "phpMyAdmin in cPanel: Access denied for user @ localhost"
description: "Can't open phpMyAdmin from cPanel because of 'Access denied for user @ localhost'? Remove a custom .my.cnf, reset the cPanel password or set it in MySQL."
date: "2022-05-21T11:06:00+00:00"
categories: ["cp", "mysql"]
image: "/blog/media/2022/04/error-phpmyadmin-cpanl.png"
tags: ["phpMyAdmin", "MySQL"]
---

When you can’t log in to PHPMyAdmin from within cPanel it’s mainly one of two reasons:

1. When you reset the password for that user, MySQL password wasn’t changed
2. user has a custom .my.cnf file with defined logins for mysql

![](/blog/media/2022/04/image-104.png)

---

**Step 1.** Delete the user definded .my.cnf file

[![](/blog/media/2022/05/2022-05-21_15-33-1024x507.png)](/blog/media/2022/05/2022-05-21_15-33.png)

**Step 2.** Set the password again for that cpanel user

[![](/blog/media/2022/04/image-103-1024x506.png)](/blog/media/2022/04/image-103.png)

That’s it, now just log again to cPanel and go to PHPMyAdmin.

---

If you still can’t log in PHPMyAdmin, try setting the MySQL password for that user manually:

```
mysql
set password for 'USERNAMEHERE'@'localhost' = PASSWORD(' [ PASSWORDHERE ] ');
flush privileges;
```
