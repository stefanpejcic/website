---
title: "Hide the PHP version in the X-Powered-By header"
description: "Stop PHP from showing its version in the X-Powered-By header: set expose_php = Off in php.ini, unset the header in .htaccess, or remove it in PHP code."
date: "2022-04-26T12:41:00+00:00"
categories: ["php"]
image: "/blog/media/2022/01/image-28.png"
tags: [".htaccess", "Security"]
---

The x-powered-by option is included within the HTTP response header by default, which reveals exactly which version of PHP your site uses. So that not everyone else knows that we are using PHP or maybe an older version of PHP, we can hide this information from the answer header. As far as security is concerned, this is a very good thing because we do not want to show our vulnerable information in the response header.

How to check if the PHP version is displayed in the header? On Google Chrome right-click anywhere on the website and click “Inspect Element”, then navigate to Networks tab and under the list of loaded resources for the page click on the “Header”:

![](/blog/media/2022/01/image-28-1024x396.png)

---

How to hide PHP version in the HTTP Header?

## Method 1. Edit the php.ini file

Set expose_php = Off and restart PHP service afterwards.

![](/blog/media/2022/03/image-1.png)

*wxpose_php = Off in*

---

## Method 2. Edit .htaccess file

```
Header always unset X-Powered-By
Header unset X-Powered-By
```

![](/blog/media/2022/03/image-24.png)

*Header unset X-Powered-By in .htaccess*

---

## Method 3. Within the PHP code

```
<?php header_remove("X-Powered-By"); ?>
<?php header("X-Powered-By: Magic"); ?>
```
