---
title: "Install PHP 7.4 or PHP 8 on Plesk from the command line"
description: "List the PHP versions the Plesk installer offers and install PHP 7.4 or PHP 8.0 with one plesk installer command over SSH, without the web interface."
date: "2020-12-24T17:39:00+00:00"
updated: "2021-03-14T17:43:34+00:00"
categories: ["plesk"]
image: "/blog/media/2021/03/php74.png"
tags: ["PHP", "SSH"]
---

To list available PHP versions to install run

```
plesk installer --select-release-current --show-components
```

And to install PHP 7.4, run

```
plesk installer --select-release-current --install-component php7.4
```

And to install PHP 8, run

```
plesk installer --select-release-current --install-component php8.0
```
