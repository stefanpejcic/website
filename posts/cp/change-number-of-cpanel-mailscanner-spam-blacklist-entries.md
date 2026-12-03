---
title: "Change number of cPanel MailScanner Spam Blacklist entries"
description: "ConfigServer MailScanner by default enables maximum 30 entries per cPanel account in their Whitelist and Blacklist. To increase this setting.."
date: "2021-08-30T18:24:15+00:00"
updated: "2021-10-04T19:33:47+00:00"
categories: ["cp"]
tags: ["configserver", "mailscanner"]
image: "/blog/media/2021/08/F35LAw8.png"
---

[ConfigServer MailScanner](https://configserver.com/cp/msfe.html) by default enables maximum 30 entries per cPanel account in their Whitelist and Blac**klist. To increase this setting, go to WHM » Plugins » ConfigServer MailScanner Front-End » Front-End Settings » End User Settings** and under *Maximum entries per account in their blacklist* set new limits.

![](/blog/media/2021/08/mailscanner.gif)

After increasing this value users can now add whitelist & blacklist entries as per new limits.
