---
title: "Unable to generate a URL for the named route “metrics_page” as such route does not exist."
description: "500 Internal Server Error on PrestaShop admin login: The first step when troubleshooting any application is to check the error logs, in my case all logs…"
date: "2022-06-11T14:25:00+00:00"
updated: "2022-06-12T08:25:09+00:00"
categories: ["prestashop"]
image: "/blog/media/2022/05/image-25.png"
---

500 Internal Server Error on PrestaShop admin login:

![](/blog/media/2022/05/image-23.png)

![](/blog/media/2022/05/image-24-1024x193.png)

```

```

The first step when troubleshooting any application is to check the error logs, in my case all logs are empty, so the next step is to enable debug mode in prestashop:

Open config/defines.inc.php

![](/blog/media/2022/05/image-27.png)

On line 28, you will find this line: define(‘_PS_MODE_DEV_’, false); – replace it with:

```
define('_PS_MODE_DEV_', true);
```

![](/blog/media/2022/05/image-26.png)

Then go back to the page that was displaying 500 error:

![](/blog/media/2022/05/image-25-1024x517.png)

In my case the problem Is causing metrics_page route, so the first thing to do is to temporarily disable it.

To disable a module from the database navigate to PHPMyAdmin and inside the **ps_tab** table for **ps_metric**s change the 1 to **0**.

![](/blog/media/2022/05/image-28-1024x676.png)

To disable a module from the file manager, navigate to modules directory and rename the module name: **ps_metrics**

![](/blog/media/2022/05/image-29.png)

Then clear the cache by deleting/renaming the folders var/cache folder:

![](/blog/media/2022/05/image-30.png)

I can now access the admin section after deactivating the module that was generating the problem.

Why is the root-cause of the error?

I’ve seen a lot of other PrestaShop users talking about the same issues on forums, but the root cause is well explained here: [HOW TO PREVENT ISSUES OF PRESTASHOP METRICS MODULE WHEN UPGRADING TO PRESTASHOP 1.7](https://prestahero.com/blog/post/36-prevent-issues-of-prestashop-metrics-module.html)
