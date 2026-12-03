---
title: "SpamCop RBL down: spamcop.net domain expired (January 2021)"
description: "When spamcop.net expired in January 2021, bl.spamcop.net listed every IP and blocked mail from Gmail and Hotmail. How to disable SpamCop in WHM Exim settings."
date: "2021-01-31T16:24:09+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/spamcop-website.png"
tags: ["Spam", "Email", "Exim"]
---

SpamCop’s domain name expired and all IP addresses that are checked against bl.spamcop.net now return ‘listed’.

![](/blog/media/2021/01/spamcop-website-1024x545.png)

*Spamcop.net on 31.01.2021*

Was the project just abandoned?

Or are they deliberately returning “listed” for every request to force people to not use their service anymore?

Major tech companies such as Microsoft, Google, and Cisco rely heavily on this blacklist as well, meaning that at the moment you can’t send emails from hotmail.com gmail.com mail.yahoo.com and many more email services.

If you are still using this service, just stop!

If you use cpanel, go to WHM &gt; Exim Configuration Manager &gt; RBL and uncheck it.

https://www.spamcop.net/
