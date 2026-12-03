---
title: "Display post ID 🔢 in WordPress"
description: "To dispaly post ID’s in your WordPress admin dashboard add the following php code in your theme’s functions.php file:"
date: "2018-02-08T21:26:00+00:00"
updated: "2021-03-06T08:03:18+00:00"
categories: ["wp"]
image: "/blog/media/2020/09/wordpress-background-web-design-scaled.jpg"
---

To dispaly post ID’s in your WordPress admin dashboard add the following php code in your theme’s functions.php file:

```
/** *post ID*/
add_filter('manage_posts_columns', 'posts_columns_id', 5);
    add_action('manage_posts_custom_column', 'posts_custom_id_columns', 5, 2);
    add_filter('manage_pages_columns', 'posts_columns_id', 5);
    add_action('manage_pages_custom_column', 'posts_custom_id_columns', 5, 2);
 
function posts_columns_id($defaults){
    $defaults['wps_post_id'] = __('ID');
    return $defaults;
}
function posts_custom_id_columns($column_name, $id){
    if($column_name === 'wps_post_id'){
            echo $id;
    }
}
```
