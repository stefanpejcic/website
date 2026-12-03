---
title: "WordPress: ERROR: Cookies are blocked or not supported by your browser"
seo_title: "WordPress login: Cookies are blocked or not supported"
description: "WordPress says 'Cookies are blocked or not supported by your browser' in browsers that block JavaScript. Set the test cookie from functions.php to fix it."
date: "2021-03-02T19:13:00+00:00"
updated: "2021-03-06T08:46:35+00:00"
categories: ["wp"]
tags: ["PHP"]
image: "/blog/media/2021/02/error.png"
---

ERROR: Cookies are blocked or not supported by your browser. You must enable cookies to use WordPress.

![](/blog/media/2021/02/error.png)

Google Chrome Incognito mode and some other browsers like Tor block JavaScript by default and in order to use WordPress without JavaScript we can add the following code snippet in our active theme’s function.php file:

```
setcookie(TEST_COOKIE, 'WP Cookie check', 0, COOKIEPATH, COOKIE_DOMAIN);
if ( SITECOOKIEPATH != COOKIEPATH ) setcookie(TEST_COOKIE, 'WP Cookie check', 0, SITECOOKIEPATH, COOKIE_DOMAIN);
```
