---
title: "Enable the LiteSpeed cache crawler for WordPress on cPanel"
description: "Turn on the LiteSpeed cache crawler server-wide on cPanel with safe load limits, then enable it in the LiteSpeed Cache plugin to warm the WordPress cache."
date: "2021-10-21T18:23:30+00:00"
updated: "2021-12-29T18:03:24+00:00"
categories: ["lsws", "cp", "wp"]
image: "/blog/media/2021/10/crawler-cron.png"
tags: ["cPanel", "WordPress"]
---

To enable LiteSpeed Crawler option server-wide in cPanel, edit the following file

```
/etc/apache2/conf.d/includes/pre_main_global.conf
```

By [the official cPanel docs](https://support.cpanel.net/hc/en-us/articles/1500006446902-How-to-enable-the-LiteSpeed-Crawler), only the following is mandatory:

```
<IfModule Litespeed>
 CacheEngine on crawler
</IfModule>
```

But I also recommend setting the following values to limit the crawler as shown on the image below:

<table><tbody><tr><td> CacheRoot </td><td>folder in which to store the cached files</td></tr><tr><td> CRAWLER_USLEEP </td><td>puts a minimum allowed value on the <strong>Delay</strong> field</td></tr><tr><td> CRAWLER_LOAD_LIMIT </td><td>sets a default for the <strong>Server Load Limit</strong> field</td></tr><tr><td> CRAWLER_LOAD_LIMIT_ENFORCE </td><td>sets a maximum allowed value on the <strong>Server Load Limit</strong> field</td></tr></tbody></table>

[![](/blog/media/2021/10/pre_main_globalconf-1024x645.png)](/blog/media/2021/10/pre_main_globalconf.png)

Afterward, restart LSWS, install and activate the [LiteSpeed WordPress plugin](https://wordpress.org/plugins/litespeed-cache/)

Set the crawler in WordPress:

[![](/blog/media/2021/10/crawler-cron-1024x517.png)](/blog/media/2021/10/crawler-cron.png)
