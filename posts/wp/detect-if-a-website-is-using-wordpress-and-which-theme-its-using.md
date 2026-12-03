---
title: "Detect if a website is using WordPress and which theme it’s using"
description: "Okay, first let’s find out if a website is using WordPress CMS, here is how: Detect WordPress by checking the page code Check the source code of the…"
date: "2021-01-29T11:09:21+00:00"
categories: ["wp"]
tags: ["detect", "theme", "wordpress", "wp"]
image: "/blog/media/2020/09/wordpress-background-web-design-scaled.jpg"
---

Okay, first let’s find out if a website is using WordPress CMS, here is how:

### Detect WordPress by checking the page code

Check the source code of the website, in Chrome go to **View &gt; Developer Options &gt; View source** or simply, right-c**lick &gt; View Page Source**.

With a search (cmd + f or ctrl + F) for “WordPress” or “/wp-content/” you can already understand that, if found, the site uses WordPress.

![](/blog/media/2021/01/find-1024x96.png)

### Detect WordPress by going to /wp-admin

Most WordPress websites leave the default /wp-admin section (bad security practice) so try adding /wp-admin to the website url like this: www.example.com/wp-admin .

If the WordPress login screen appears then that website definitely uses [WordPress CMS](https://en.wikipedia.org/wiki/WordPress).

![](/blog/media/2021/01/wp-login-screeb.png)

## How to check  which  theme a WordPress site is using

After we are sure the website is running WordPress we can detect which theme it’s using with one of the following methods:

### Search the theme by checking the page code

Every WordPress theme is required to have a file called style.css Simply view the page code and search for this style.css file or the /theme folder where all the themes are located.

![](/blog/media/2021/01/theme-1024x159.png)

### Use online service (**What WordPress Theme Is That**)

**[What WordPress Theme Is That](https://whatwpthemeisthat.com/)** is the most popular free tool for detecting up what WordPress Theme and plugins a particular site uses. Simply paste the website url and it will tell you which WordPress theme it’s using.

![](/blog/media/2021/01/What-WordPress-Theme-Is-That.png)
