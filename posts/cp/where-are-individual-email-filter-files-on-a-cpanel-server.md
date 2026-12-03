---
title: "Where are individual email filter files on a cPanel server"
description: "Recently I did an article on Where are autoresponders and forwarders files on a cPanel server but what about email filters? Filter files for individual…"
date: "2022-06-20T18:39:15+00:00"
categories: ["cp"]
image: "/blog/media/2022/06/chrome_7KylPVg1w7.png"
tags: ["Email"]
---

Recently I did an article on [Where are autoresponders and forwarders files on a cPanel server](/blog/cp/where-are-autoresponders-and-forwarders-files-on-a-cpanel-server/) but what about email filters?

Filter files for individual email accounts do not exist by default, but are created when user adds filters or cpanel user disbales delivery for that account.

They are created in `etc/$domain/$address/filter`

so for stefan@example.net the file is **etc/example.com/stefan/filter**
![](/blog/media/2022/06/chrome_7KylPVg1w7.png)
To list all accounts that have (or had) filters simply search for files named **filter**
![](/blog/media/2022/06/chrome_Iqk9mktp31.png)
