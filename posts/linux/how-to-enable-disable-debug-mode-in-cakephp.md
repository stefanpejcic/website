---
title: "How to Enable/Disable debug mode in CakePHP"
description: "To enable debug mode in older versions of CakePHP go to Config folder and open core.php find Configure::write('debug', 0); and change the value of debug to 1…"
date: "2022-07-13T11:04:14+00:00"
categories: ["linux", "cp"]
tags: ["cakephp"]
image: "/blog/media/2022/07/chrome_KRZ656D7Vo.png"
---

To enable debug mode in CakePHP go to **config** folder and open **app.php**

![](/blog/media/2022/07/chrome_rNATJGNnpo.png)

find **‘debug’ =&gt; filter_var(env(‘DEBUG’, false), FILTER_VALIDATE_BOOLEAN),** and change the value of debug false to **true**

![](/blog/media/2022/07/chrome_k6U0n4wnwb.png)

---

## Older CakePHP versions

To enable debug mode in older versions of CakePHP go to **Config**folder and open **core.php**

![](/blog/media/2022/07/chrome_sJZN1Yn23L.png)

find **Configure::write(‘debug’, 0);** and change the value of debug to **1** or **2**

![](/blog/media/2022/07/chrome_DtihVBkbAo.png)

- **0**: No error messages, errors, or warnings shown. Flash messages redirect.
- **1**: Errors and warnings shown, model caches refreshed, flash messages halted.
- **2**: As in 1, but also with full debug messages and SQL output.

then visit the website and the error will be displayed:

![](/blog/media/2022/07/52jGJiP.png)

To disable debug log simply change the number back to **0**.
