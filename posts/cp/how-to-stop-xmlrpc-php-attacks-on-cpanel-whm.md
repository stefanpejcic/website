---
title: "How to stop xmlrpc.php attacks on Cpanel / WHM"
description: "xmlrpc.com is a WordPress file that was intended to be used for API’s but lately it’s more and more used as a way for hackers to brute-force WordPress…"
date: "2021-03-06T09:58:58+00:00"
categories: ["cp"]
tags: ["cpanel", "htaccess", "xmlrpc.php"]
image: "/blog/media/2021/03/whm-prevent-xmlrpc-attack.png"
---

xmlrpc.com is a WordPress file that was intended to be used for API’s but lately it’s more and more used as a way for hackers to brute-force WordPress installations.

To block access to xmlrpc.php on a single WordPress installation add the following code to your .htaccess file:

```
<Files xmlrpc.php>
order deny,allow
 deny from all
 allow from 127.0.0.1
</Files>
```

And in WHM to block access to xmlrpc.php file for all websites hosted on cPanel, add the following to **WHM &gt; Service Configuration &gt; Apache Configuration &gt; Include Editor**

```
<IfModule mod_alias.c>
  RedirectMatch 301 /xmlrpc.php http://127.0.0.1/
</IfModule>
```

![](/blog/media/2021/03/whm-prevent-xmlrpc-attack-1024x828.png)

All request to xmprpc.php file across all cPanel account will be blocked.
