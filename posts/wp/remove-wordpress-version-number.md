---
title: "Remove WordPress Version Number 🔢"
description: "To remove the WordPress version number simply add the following code in your functions.php file or custom plugin:"
date: "2019-01-29T21:14:00+00:00"
updated: "2021-03-06T08:01:09+00:00"
categories: ["wp"]
image: "/blog/media/2020/09/Install-WordPress-on-cPanel.png"
---

To remove the WordPress version number simply add the following code in your functions.php file or custom plugin:

```
/** * Remove WordPress version number*/
function custom_remove_version() {
return '';
}
add_filter('the_generator', 'custom_remove_version');
```
