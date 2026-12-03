---
title: "Softaculous: Unable to generate new_cookie_key for PrestaShop 1.7"
description: "Installing PrestaShop 1.7 with Softaculous fails with 'Unable to generate new_cookie_key'. An existing .htaccess blocks it; rename it and run the install again."
date: "2022-04-01T09:38:00+00:00"
updated: "2022-03-09T10:15:59+00:00"
categories: ["prestashop", "cp"]
image: "/blog/media/2022/03/image-11.png"
tags: ["Softaculous", ".htaccess", "cPanel"]
---

When installing PrestaShop 1.7 via Softaculous auto-installer the following error is displayed: *Unable to generate new_cookie_key, hence can not install Prestashop 1.7*

![](/blog/media/2022/03/image-11.png)

The problem isn’t with PrestaShop, but with the Softaculous application. Softaculous creates a temporary file in your installation folder and then uses curl call to access that file and generate the cookie key needed for autologin. Softaculous failed to create keys in this scenario, most likely because of an issue with the .htaccess file in the installation or parent directory.

- [PrestaShop 1.7 Installation Error](https://www.softaculous.com/board/index.php?tid=11745)
- [Error installing prestashop 1.7](https://www.prestashop.com/forums/topic/635731-error-installing-prestashop-17/)

To fix this, simply open File Manager and navigate to the destination directory then rename the .htaccess file.

![](/blog/media/2022/03/image-10.png)

or from the terminal:

```
cd /home/USER/public_html/
mv .htaccess .htaccessOLD
```

Then go back to Softaculous and run the installation process again.

![](/blog/media/2022/03/image-12.png)

If you are still having problems, open a support ticket to Softaculous here: <https://softaculous.deskuss.com/open.php>
