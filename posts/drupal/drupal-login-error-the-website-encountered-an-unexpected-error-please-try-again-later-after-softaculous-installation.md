---
title: "Drupal: The website encountered an unexpected error after Softaculous install"
seo_title: "Drupal 'unexpected error' after a Softaculous install: fix"
description: "Drupal 9 installed with Softaculous shows 'The website encountered an unexpected error' at login because of missing cache tables. Why it happens and the fixes."
date: "2022-04-08T10:03:00+00:00"
updated: "2022-04-15T15:20:44+00:00"
categories: ["drupal", "cp"]
image: "/blog/media/2022/03/image-14.png"
tags: ["Softaculous"]
---

The following problem appears after installing Drupal 9.3.7 using the Softaculous auto installation and entering into the administrator area: *The website encountered an unexpected error. Please try again later.*

![](/blog/media/2022/03/image-13.png)

The following error is logged in error_log file:

![](/blog/media/2022/03/image-14-1024x160.png)

The problem is discussed on Drupal forums:

- [Base table or view not found: 1146 Table ‘crr.cache_config’ doesn’t exist](https://www.drupal.org/forum/support/installing-drupal/2020-01-24/base-table-or-view-not-found-1146-table-crrcache_config)
- [PDOException: SQLSTATE[42S02]: Base table or view not found: 1146 Table ‘cache_rules’ doesn’t exist](https://www.drupal.org/project/rules/issues/2160645)

When the cache tables are unavailable during logging, the problem occurs (cache is generating or another query has locked the table). Try refreshing the administrator login page first, and if that doesn’t work, try one of the solutions listed above.
