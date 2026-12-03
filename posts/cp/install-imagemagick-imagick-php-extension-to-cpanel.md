---
title: "Install ImageMagick & imagick PHP extension to cPanel"
description: "Step 1. Install imagemagick on the server: To check if installed: Step 2. Install the imagick PHP extension to all PHP versions on the cPanel server: Test…"
date: "2023-03-07T13:43:04+00:00"
updated: "2023-03-09T13:26:33+00:00"
categories: ["cp"]
tags: ["ImageMagick", "imagick", "PHP"]
image: "/blog/media/2023/02/chrome_Iidan6iGUv.png"
---

**Step 1.** Install imagemagick on the server:

```
yum -y install ImageMagick-devel ImageMagick-c++-devel ImageMagick-perl
```

To check if installed:

```
/usr/bin/convert --version
```

---

**Step 2.** Install the imagick PHP extension to all PHP versions on the cPanel server:

```
for phpver in $(whmapi1 php_get_installed_versions|grep -oE '\bea-php.*') ; do
printf "\autodetect" | /opt/cpanel/$phpver/root/usr/bin/pecl install imagick
echo 'extension=imagick.so' >> /opt/cpanel/$phpver/root/etc/php.d/imagick.ini
done
/scripts/restartsrv_httpd
/scripts/restartsrv_apache_php_fpm
```

Test if an extension is added to each PHP version:

```
for phpver in $(whmapi1 php_get_installed_versions|grep -oE '\bea-php.*') ; do
echo "PHP $phpver" ; /opt/cpanel/$phpver/root/usr/bin/php -m |grep imagick
done
```
