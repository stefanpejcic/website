---
title: "Editing Magento Database Configuration File"
description: "From the root of your Magento installation enter the app/etc/ folder and edit env.php file which contains all the information related to your database…"
date: "2023-02-07T09:42:52+00:00"
updated: "2023-02-03T09:44:32+00:00"
categories: ["magento"]
tags: ["magento"]
image: "/blog/media/2023/02/image-1.png"
---

From the root of your Magento installation enter the `app/etc/` folder and edit `env.php` file which contains all the information related to your database configuration in the `'db'` node.

![](/blog/media/2023/02/image.png)

*Magento app/etc folder*

From here, you can edit various values related to your database configuration such as:

- `host`: your host address (usually localhost)
- `dbname`: the name of the Magento website database
- `username` & `password`: account information that has access to `dbname`

![](/blog/media/2023/02/image-1.png)

*env.php file Magento*

After you’re done configuring, remember to save the file and clear your cache from Magento **System &gt; Tools &gt; Cache Management &gt; Flush Magento Cache**.
