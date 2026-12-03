---
title: "Set the PHP default timezone with .htaccess in cPanel"
description: "Check PHP's current timezone with a small script and change it permanently in cPanel with one .htaccess line, or with date.timezone in php.ini."
date: "2021-04-30T05:25:00+00:00"
updated: "2021-04-24T06:04:19+00:00"
categories: ["php", "apache", "cp", "linux"]
image: "/blog/media/2021/04/image-8.png"
tags: ["cPanel", ".htaccess"]
---

Here in how to change the default Time Zone permanently in cPanel using the .htaccess file

**Step 1.** First, check you current time yone settings using a simple .php script like this:

```
<?php
echo "Today is " . date("Y/m/d") . "<br>";
echo "The time is " . date("h:i:sa");
?>
```

save it as timezone.php on your server and open the file in your browser, the output will be:

![](/blog/media/2021/04/image-9.png)

*current timezone in php*

**Step 2.** Then, to change it, find your timezone format from this [list of supported timezones by PHP](https://www.php.net/manual/en/timezones.php)

![](/blog/media/2021/04/image-8-1024x494.png)

*PHP timezones of Europe*

**Step 3.** In cPanel find and edit your .htaccess file and put the following code, but make sure to replace *Europe/Belgrade* with your timezone.

![](/blog/media/2021/04/image-11.png)

*cpanel htaccess file*

```
<IfModule php5_module>
 php_value date.timezone ="Europe/Belgrade"
</IfModule>
```

**Step 4.** Save it and go back to the script in step 1. to check if the timezone was updated.

![](/blog/media/2021/04/image-9.png)

*timezone check php*

> For more .htaccess snippets make sure to check out my [.htaccess Cheatsheet](/blog/cheatsheets/htaccess-cheatsheet/)

PS. For php.ini simply use the following:

```
date.timezone ="Europe/Belgrade"
```
