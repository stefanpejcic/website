---
title: "LiteSpeed: The size of dynamic response body is over the limit"
description: "Large Nextcloud downloads stopped at 500 MB on LiteSpeed with 'dynamic response body is over the limit'. Lift the limit for one site with a .htaccess rule."
date: "2022-09-06T09:11:00+00:00"
updated: "2022-08-22T09:12:04+00:00"
categories: ["lsws", "apache", "cp"]
tags: [".htaccess"]
image: "/blog/media/2022/08/wKf59EFJNH.png"
---

When downloading large files in NextCloud from a LiteSpeed server the download fails after 500mb. The following error is recorded in error logs: *The size of dynamic response body is over the limit, abort!*

![](/blog/media/2022/08/wKf59EFJNH-1024x77.png)

This is set in LiteSpeed Admin Console under **Server &gt;Tuning &gt; Max Dynamic Response Body Size (bytes)**

![](/blog/media/2022/08/image-38.png)

But if We wan’t to disable this limit just for that account/website simply add the following to the beginning of the .htaccess file:

```
RewriteRule .* - [E=noabort:1]
```

Source: [PHP Without Timeout](https://docs.litespeedtech.com/lsws/cp/cpanel/long-run-script/)
