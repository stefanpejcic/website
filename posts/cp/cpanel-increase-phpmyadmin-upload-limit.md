---
title: "Increase the phpMyAdmin upload limit in cPanel"
description: "Import bigger SQL files in phpMyAdmin on cPanel: raise upload_max_filesize and post_max_size in cPanel's own php.ini, the one phpMyAdmin actually uses."
date: "2019-03-13T19:50:00+00:00"
updated: "2021-03-13T19:56:53+00:00"
categories: ["cp"]
image: "/blog/media/2021/03/phpmyadmin-limit.png"
tags: ["phpMyAdmin"]
---

To increase PHPMyAdmin upload limit in cPanel edit the following file:

```
nano /usr/local/cpanel/3rdparty/etc/php.ini
```

and change the following values:

```
upload_max_filesize = 150M
post_max_size = 150M
```

For SQL files of several gigabytes, raising PHP's limits only goes so far. [Gavran](/blog/db/mysql/phpmyadmin-vs-gavran-lightweight-phpmyadmin-alternative/), a database client that installs next to phpMyAdmin in cPanel, streams imports and exports instead of holding them in PHP's memory.
