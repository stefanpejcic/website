---
title: "Reset a PrestaShop 1.7 admin password in the database"
description: "Locked out of PrestaShop 1.7? Copy the secret key from parameters.php and set a new MD5 password for the employee in phpMyAdmin, or with one SQL query."
date: "2021-10-22T15:18:00+00:00"
updated: "2021-10-16T15:21:20+00:00"
categories: ["prestashop"]
tags: ["phpMyAdmin", "MySQL"]
image: "/blog/media/2021/10/P6h1hUUAYA.png"
---

1. Navigate to /app/config folder and open the parameters.php file:

[![](/blog/media/2021/10/JC15ofqyqf-1024x464.png)](/blog/media/2021/10/JC15ofqyqf.png)

or

```
nano app/config/parameters.php
```

**NOTE**: On PrestaShop 1.5 this key is named *cookie_key* and is stored in app/config/settings.inc.php

2. Under **secret** copy the value:

![](/blog/media/2021/10/chrome_9tSeMLBX4k.png)

3. Navigate to the database inside PHPMyAdmin nad find the **employee** table

[![](/blog/media/2021/10/PJ5FpO3kPN-1024x517.png)](/blog/media/2021/10/PJ5FpO3kPN.png)

4. Browse the **employee** table and edit the user for which you want to change the password:

[![](/blog/media/2021/10/xGniFemIAo-1024x517.png)](/blog/media/2021/10/xGniFemIAo.png)

5. Fill in the following values for **passwd** field:

<table><tbody><tr><td><strong>Function</strong>:</td><td>MD5</td></tr><tr><td><strong>Value:</strong></td><td>The secret key we copied in step 3. and the new password</td></tr></tbody></table>

[![](/blog/media/2021/10/P6h1hUUAYA-1024x517.png)](/blog/media/2021/10/P6h1hUUAYA.png)

That’s it, just save and go ahead to the admin login to test the new password.

## SQL QUERY

```
UPDATE ps_employee SET passwd = MD5('SECRETKEY+NEW-PASSWORD-HERE') WHERE ps_employee.id_employee = 1;
```
