---
title: "Django: Error loading MySQLdb module. Did you install mysqlclient?"
description: "Django on cPanel fails with 'Error loading MySQLdb module'. Install mysqlclient with pip in the virtualenv, and enable compiler access in WHM if pip can't build it."
date: "2023-07-03T08:11:06+00:00"
categories: ["py"]
image: "/blog/media/2023/07/gcc-cpaenl-error.png"
tags: ["Python", "MySQL", "cPanel", "WHM"]
---

After installing django on shared cPanel the following error is recorded in passenger log:

```
django.core.exceptions.ImproperlyConfigured: Error loading MySQLdb module.
Did you install mysqlclient?
```

The error indicates that the mysqlclient module is missing, but used in the code to connect to the database.

To install mysqlclient module simply enter the virtual environment and run:

```
pip install mysqlclient
```

If gcc compiler access is disabled in the WHM you will receive an error:

*Unable to execute ‘gcc’: Permission denied*

![Unable to execute 'gcc': Permission denied](/blog/media/2023/07/gcc-cpaenl-error.png)

*Unable to execute ‘gcc’: Permission denied*

so ask your hosting provider to enable compiler access for your cpanel account, or if you are on VPS/Dedicated server and have root-level access, then enable it yourself from **WHM &gt; Compiler Access**

![WHM > Compiler Access](/blog/media/2023/07/compiler-access.png)

*WHM &gt; Compiler Access*

afterwards repeat the install command and it should install without errors:

![pip install mysqlclient](/blog/media/2023/07/pip-install-mysqlclient-1024x126.png)

*pip install mysqlclient*
