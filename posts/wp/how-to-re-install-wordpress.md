---
title: "Reinstall WordPress core in 5 minutes without losing content"
description: "Reinstall WordPress core files by hand and keep your site: delete everything except wp-content and wp-config.php and upload a fresh WordPress copy."
date: "2021-03-01T20:14:10+00:00"
updated: "2021-03-06T08:46:51+00:00"
categories: ["wp"]
tags: ["Malware"]
image: "/blog/media/2021/03/9.png"
---

Here is how to re-install WordPress in under 5 minutes!

- From the current WordPress installation delete everything except the wp-content folder and the wp-config.php file.

![](/blog/media/2021/03/reinstall-wordpress.gif)

- Download the latest WordPress version from WordPress.org <https://wordpress.org/download/#download-install>

![](/blog/media/2021/03/download-wordpress-pcx3.gif)

- Go to your website’s root folder and upload the previously downloaded .zip archive

![](/blog/media/2021/03/upload-wordpress-to-cpanel.gif)

- Extract the archive and you will notice the newly created *wordpress* folder

![](/blog/media/2021/03/extract-wordpress.gif)

- Enter it and delete the *wp-content* folder from it
- After that move all the content from the *wordpress* folder to the root folder

That’s it, you’ve successfully reinstalled WordPress and can now login to your wp-admina area.

Since we haven’t deleted the database nor the wp-content, the website will be the same as before.
