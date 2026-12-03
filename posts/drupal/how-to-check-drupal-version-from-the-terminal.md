---
title: "How to check Drupal version from the terminal"
description: "First go into your application folder and check the following files: Drupal 8 & Drupal 9 Drupal 7 Drupal 6 and older"
date: "2022-03-17T09:52:22+00:00"
categories: ["drupal"]
image: "/blog/media/2022/03/drupal.jpg"
---

First go into your application folder and check the following files:

###### Drupal 8 & Drupal 9

```
grep VERSION core/lib/Drupal.php
```

![](/blog/media/2022/03/image-6.png)

---

###### Drupal 7

```
grep VERSION includes/bootstrap.inc
```

![](/blog/media/2022/03/image-5.png)

---

###### Drupal 6 and older

```
grep VERSION modules/system/system.module
```

![](/blog/media/2022/03/image-7.png)
