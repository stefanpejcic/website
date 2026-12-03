---
title: "Change the PrestaShop 1.7 domain in the database"
description: "Moving PrestaShop 1.7 to a new domain: change domain and domain_ssl in ps_shop_url and the domain values in ps_configuration in phpMyAdmin, then redo .htaccess."
date: "2021-07-06T17:54:29+00:00"
updated: "2021-10-27T19:32:26+00:00"
categories: ["prestashop", "cp"]
tags: ["phpMyAdmin", "MySQL", ".htaccess"]
image: "/blog/media/2021/07/chrome_ZD4UT8kF7w.png"
---

While migrating Prestashop 1.7 to another hosting or domain name, it’s necessary to change the domain name directly in the database using PHPMyAdmin and rewrite the .htaccess file afterward.

There are 4 values that need to be edited inside the database, for Prestashop v 1.7 to work under a new domain:

**Step 1.** Change table “ps_shop_url” – both **domain** and **domain_ssl** values:

![](/blog/media/2021/07/shop-url-1024x561.png)

*ps-shop-url*

Edit and change the value for both **domain** and **domain_ssl** values.

![](/blog/media/2021/07/shop-url-2.png)

***domain** and **domain_ssl** values*

**Step 2.** Change table “ps_configuration” – value of both **PS_SHOP_DOMAIN** and **PS_SHOP_DOMAIN_SSL**

![](/blog/media/2021/07/configuration-1-1024x570.png)

*ps_configuration*

Same as in step 1, edit both **PS_SHOP_DOMAIN** and **PS_SHOP_DOMAIN_SSL** values to reflect new domain name:

![](/blog/media/2021/07/configuration-2-1024x481.png)

*PS_SHOP_DOMAIN and PS_SHOP_DOMAIN_SSL*

Here is also a useful SQL snippet that will update site URL in the database to “example.com”

```
UPDATE `ps_configuration` SET `value` = 'example.com' WHERE `ps_configuration`.`id_configuration` = 229;
UPDATE `ps_configuration` SET `value` = 'example.com' WHERE `ps_configuration`.`id_configuration` = 230;
UPDATE `kh_shop_url` SET `domain` = 'example.com', `domain_ssl` = 'example.com' WHERE `kh_shop_url`.`id_shop_url` = 1;
```

*replace **example.com** with your new domain name.

After editing and saving these values, the website should no longer redirect to the old domain name, but there is one more thing to do in order to fully complete the migration process of Prestashop 1.7 to another domain name.

**Step 3.** Rewrite the .htaccess file
