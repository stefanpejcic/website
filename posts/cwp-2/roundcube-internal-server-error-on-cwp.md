---
title: "RoundCube (Internal Server Error) on CWP"
description: "PHP Fatal error: Uncaught Error: Class ‘Spoofchecker’ not found in /usr/local/cwpsrv/var/services/roundcube/program/lib/Roundcube/rcube_spoofchecker.php:50…"
date: "2023-07-31T12:53:39+00:00"
categories: ["cwp-2"]
tags: ["roundcube"]
image: "/blog/media/2023/07/2023-07-31_14-52.png"
---

```
tail -f /usr/local/cwpsrv/var/services/roundcube/logs/errors.log
```

PHP Fatal error: Uncaught Error: Class ‘Spoofchecker’ not found in /usr/local/cwpsrv/var/services/roundcube/program/lib/Roundcube/rcube_spoofchecker.php:50

[![](/blog/media/2023/07/2023-07-31_14-53-1024x139.png)](/blog/media/2023/07/2023-07-31_14-53.png)

---

Solution:

```
nano /usr/local/cwpsrv/var/services/roundcube/program/lib/Roundcube/rcube_spoofchecker.php
```

before line:

**// Spoofchecker is part of ext-intl (requires ICU &gt;= 4.2)
$checker = new Spoofchecker();**

insert:

**return false;**

![](/blog/media/2023/07/2023-07-31_14-52.png)
