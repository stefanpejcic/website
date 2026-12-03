---
title: "Disable the Gutenberg block editor in WordPress"
description: "Turn off the Gutenberg block editor and get the classic editor back with one filter in functions.php, a line in wp-config.php, or my Better Editor plugin."
date: "2020-06-29T21:08:00+00:00"
updated: "2021-03-06T07:51:26+00:00"
categories: ["wp"]
tags: ["PHP"]
image: "/blog/media/2021/01/editor.png"
---

Back in 2020, I published the [Better Editor WordPress plugin](https://wordpress.org/plugins/better-editor/) which has a feature to disable the Gutenberg Editor completely. So you can use that plugin’s feature to disable the now default Block (Gutenberg) Editor in WordPress or you can also use one of the following code snippets.

Add the following code snippet to your active theme’s functions.php file:

```
/** * Disable Gutenberg*/
add_filter('use_block_editor_for_post', '__return_false', 10);
```

or from the wp-config.php file:

```
$_GET['classic-editor'] = true;
```
