---
title: "Plesk Install PHP 7.4"
description: "To list available PHP versions to install run And to install PHP 7.4, run And to install PHP 8, run"
date: "2020-12-24T17:39:00+00:00"
updated: "2021-03-14T17:43:34+00:00"
categories: ["plesk"]
image: "/blog/media/2021/03/php74.png"
tags: ["PHP"]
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
