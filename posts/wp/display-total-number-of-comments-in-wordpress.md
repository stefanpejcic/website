---
title: "Display total number of 💬 comments in WordPress"
description: "Add the following code to your active theme’s functions.php file and then add this shortcode [wpm_total_comments] anywhere on your website where you want…"
date: "2018-11-25T21:22:00+00:00"
updated: "2021-03-06T08:02:30+00:00"
categories: ["wp"]
image: "/blog/media/2021/01/comment.jpg"
---

Add the following code to your active theme’s functions.php file and then add this shortcode **[wpm_total_comments]** anywhere on your website where you want the total number of comments to display.

```
/** *Display total number of WordPress comments*/
function wpm_comment_count() { 
$comments_count = wp_count_comments();
$message =  'There are '.  $comments_count->approved . ' comments posted by our visitors.';
return $message; 
} 
add_shortcode('wpm_total_comments','wpm_comment_count');
```
