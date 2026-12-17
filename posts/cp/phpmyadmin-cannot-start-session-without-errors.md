---
title: "phpMyAdmin: Cannot start session without errors on cPanel"
description: "Fix 'Cannot start session without errors' in phpMyAdmin on cPanel: correct the owner of the session folder, the session.save_path and the /tmp permissions."
date: "2021-03-06T08:09:13+00:00"
updated: "2021-03-06T08:09:13+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["phpMyAdmin", "File permissions"]
---

You receive the error message “Cannot start session without errors” while accessing phpMyAdmin in cPanel. phpMyAdmin will not work if any of the following settings are incorrect on a cPanel server.

**1.** The owner and group of /var/cpanel/userhomes/cpanelphpmyadmin directory should be cpanelphpmyadmin recursively as by default phpMyAdmin sessions are written under /var/cpanel/userhomes/cpanelphpmyadmin/sessions/ directory.

```
chown cpanelphpmyadmin /var/cpanel/userhomes/cpanelphpmyadmin -R
chgrp cpanelphpmyadmin /var/cpanel/userhomes/cpanelphpmyadmin -R
```

The 1st step should fix the issue but if it doesn’t follow the next 2 steps:

**2.** Change the session.save_path parameter to /tmp in the file /usr/local/cpanel/3rdparty/etc/phpmyadmin/php.ini i.e. edit the file

```
nano /usr/local/cpanel/3rdparty/etc/phpmyadmin/php.ini
```

change session.save_path as below

```
session.save_path = /tmp
```

**3.** The /tmp directory permissions should be 1777, not 755.

```
chmod 1777 /tmp
```

If you need a database client while phpMyAdmin's sessions are broken, [Gavran](/blog/db/mysql/phpmyadmin-vs-gavran-lightweight-phpmyadmin-alternative/) installs next to it in cPanel and keeps its session in an encrypted cookie, so it does not use PHP sessions or `/tmp` at all.
