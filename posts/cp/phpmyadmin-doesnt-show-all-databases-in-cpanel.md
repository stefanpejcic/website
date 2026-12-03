---
title: "phpMyAdmin doesn't show all databases in cPanel"
description: "New cPanel databases missing from phpMyAdmin? Check them from the MySQL command line, reset the cPanel password or enable information schema searches in WHM."
date: "2022-06-12T09:27:00+00:00"
categories: ["cp", "db", "mysql"]
image: "/blog/media/2022/05/image-39.png"
tags: ["phpMyAdmin", "MySQL"]
---

New databases that are created in cPanel are not visible in PHPMyAdmin, but if you assign a user to it and access it as that user, then you can use it.

The first thing to check is if the database is visible via CMD:

```
mysql -uCPANEL_USERNAME -p
```

![](/blog/media/2022/05/image-38.png)

If the database IS NOT visible from both the terminal and PHPMyAdmin then:

1. Restart the cPanel user password from WHM

---

If the database IS visible from the terminal but not from the PHPMyAdmin then:

**Home &gt; Server Configuration &gt; Tweak Settings**, click on the **Software** tab and enable phpMyAdmin information schema searches.

![](/blog/media/2022/05/image-39-1024x486.png)
