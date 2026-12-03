---
title: "Change a domain's document root in cPanel with .htaccess"
description: "Serve a cPanel domain from a subfolder instead of public_html with four mod_rewrite lines in .htaccess, no root access or changes to the server config needed."
date: "2020-12-16T17:40:00+00:00"
updated: "2021-05-11T17:43:47+00:00"
categories: ["cp"]
image: "/blog/media/2020/10/htaccess2.png"
tags: [".htaccess"]
---

Here is how to change document root for a domain in cPanel using .htaccess file:

```
RewriteEngine on
RewriteCond %{HTTP_HOST} ^domain.com$ [NC,OR]
RewriteCond %{HTTP_HOST} ^www.domain.com$ 
RewriteCond %{REQUEST_URI} !folder/
RewriteRule (.*) /folder/$1 [L]
```

*where **domain.com** is your domain name and **folder** is the new document root

For more .htaccess snippets check [My .htaccess Cheatsheet](/blog/cheatsheets/htaccess-cheatsheet/)
