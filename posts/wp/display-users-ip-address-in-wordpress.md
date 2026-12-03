---
title: "Show the visitor's IP address in WordPress"
description: "A [show_ip] shortcode for WordPress that displays the visitor's IP address, including visitors behind a proxy, added to your theme's functions.php."
date: "2019-06-17T21:17:00+00:00"
updated: "2021-03-06T07:59:23+00:00"
categories: ["wp"]
image: "/blog/media/2021/01/ip.jpg"
tags: ["PHP"]
---

Add the following code to your active theme’s functions.php file and then add this shortcode **[show_ip]** anywhere on your website where you want the IP to display.

```
/** * IP shortcode*/
function get_the_user_ip() {
if ( ! empty( $_SERVER['HTTP_CLIENT_IP'] ) ) {
//check ip from share internet
$ip = $_SERVER['HTTP_CLIENT_IP'];
} elseif ( ! empty( $_SERVER['HTTP_X_FORWARDED_FOR'] ) ) {
//to check ip is pass from proxy
$ip = $_SERVER['HTTP_X_FORWARDED_FOR'];
} else {
$ip = $_SERVER['REMOTE_ADDR'];
}
return apply_filters( 'wpb_get_ip', $ip );
}
add_shortcode('show_ip', 'get_the_user_ip');
```
