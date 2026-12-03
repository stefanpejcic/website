---
title: "Display the last modified file in directory in cPanel ☑️"
description: "From the terminal (SSH): From a .php file: The output will be just a file name: last modified file in cpanel If you see a blank page after opening the php…"
date: "2021-05-12T05:40:00+00:00"
updated: "2021-04-24T05:55:39+00:00"
categories: ["cp", "linux", "php"]
image: "/blog/media/2021/04/image-12.png"
---

From the terminal (SSH):

```
grep -Ril "find /home/username/public_html/ -type f -mtime -2"
```

From a .php file:

```
<?php

$last=shell_exec('grep -Ril "find /home/username/public_html/ -type f -mtime -2"');

echo "<pre>$last</pre>";

?>
```

The output will be just a file name:

![](/blog/media/2021/04/image-12.png)

*last modified file in cpanel*

If you see a blank page after opening the php file in your browser, contact your [hosting provider](http://honesthostingreview.com) and ask theem to enable shell_exec
