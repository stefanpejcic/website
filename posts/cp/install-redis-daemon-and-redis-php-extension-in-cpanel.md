---
title: "Install Redis and the Redis PHP extension on cPanel"
description: "Install the Redis server on cPanel/WHM from the Remi repo and add the redis extension to every EasyApache PHP version, then verify Redis support in each one."
date: "2023-02-21T13:21:36+00:00"
updated: "2023-07-05T09:37:13+00:00"
categories: ["cp"]
tags: ["PHP"]
image: "/blog/media/2023/02/image-2.png"
---

Here is how to install Redis daemon on a cPanel/WHM server and add the Redis PHP extension to each EasyApache PHP version.

**Step 1.** Install Redis daemon:

```
rpm -ivh https://dl.fedoraproject.org/pub/epel/epel-release-latest-7.noarch.rpm
rpm -ivh http://rpms.famillecollet.com/enterprise/remi-release-7.rpm
yum -y install redis --enablerepo=remi --disableplugin=priorities
systemctl enable redis
systemctl start redis
```

**Step 2.** Install Redis PHP extension to each EasyApache PHP version:

```
for phpver in $(whmapi1 php_get_installed_versions|grep -oE '\bea-php.*') ; do
cd ~
wget -O redis.tgz https://pecl.php.net/get/redis
tar -xvf redis.tgz
cd ~/redis-* || exit
/opt/cpanel/"$phpver"/root/usr/bin/phpize
./configure --with-php-config=/opt/cpanel/"$phpver"/root/usr/bin/php-config
make clean && make install
echo 'extension=redis.so' > /opt/cpanel/"$phpver"/root/etc/php.d/redis.ini
rm -rf ~/redis*
done
```

Allow a few minutes to install Redis extension to each PHP version:

![](/blog/media/2023/02/image-2-1024x369.png)

**Step 3.** Verify that the Redis extension has been added:

```
for phpver in $(whmapi1 php_get_installed_versions|grep -oE '\bea-php.*') ; do
echo "PHP $phpver" ; /opt/cpanel/"$phpver"/root/usr/bin/php -i |grep "Redis Support"
done
```

The output should be:

![](/blog/media/2023/02/image-3.png)
