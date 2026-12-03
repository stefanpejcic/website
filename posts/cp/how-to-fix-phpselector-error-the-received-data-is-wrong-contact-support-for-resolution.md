---
title: "How to fix PHPSelector error: The received data is wrong. Contact support for resolution."
description: "After enabling PHP8 on some servers I’ve noticed the following error appear when clicking on the “Reset to default” button for PHP8 in PHP Selector: The…"
date: "2021-10-06T17:36:00+00:00"
updated: "2021-10-07T19:20:19+00:00"
categories: ["cp", "lsws"]
image: "/blog/media/2021/10/TxsJv6E1Ea.png"
---

After enabling PHP8 on some servers I’ve noticed the following error appear when clicking on the “Reset to default” button for PHP8 in PHP Selector:

[![](/blog/media/2021/10/TxsJv6E1Ea-1024x536.png)](/blog/media/2021/10/TxsJv6E1Ea.png)

The last line was crucial for resolving the issue:

```
The received data is wrong. Contact support for resolution.

{"extensions": ["bcmath", "dba", "dom", "enchant", "fileinfo", "gd", "imagick", "imap", "intl", "ldap", "mbstring", "memcached", "igbinary", "mysqlnd", "nd_mysqli", "nd_pdo_mysql", "pdo", "odbc", "opcache", "pdo_odbc", "pdo_pgsql", "pdo_sqlite", "pgsql", "phar", "posix", "pspell", "soap", "sockets", "sysvmsg", "sysvsem", "sysvshm", "tidy", "xmlreader", "xmlwriter", "xsl"], "result": "success", "timestamp": 1633085517.9460063}

WARN:igbinary enabled as dependency (memcached)
```

As stated in Warning on the last line: igbinary extension was no enabled by default on PHP8, but Memcached extension is and it requires igbinary extension.

To resolve the issue, login to WHM and navigate to CloudLinux &gt; Selector &gt; Main Settings as shown on the screenshot bellow:

[![](/blog/media/2021/10/TMhBn9RUo1-1024x517.png)](/blog/media/2021/10/TMhBn9RUo1.png)

*login to WHM and navigate to CloudLinux &gt; Selector &gt; Main Settings*

Under **choose default modules fo**r PHP 8.0 select the **igbinary** extension and save settings :

![](/blog/media/2021/10/HznoPpjJGW.png)

*Under choose default modules for PHP 8.0 select the igbinary extension and save settings*

After that go-ahead to cPanel &gt; PHPSelector and test if the error is gone when selecting the “Reset to default ” extensions.
