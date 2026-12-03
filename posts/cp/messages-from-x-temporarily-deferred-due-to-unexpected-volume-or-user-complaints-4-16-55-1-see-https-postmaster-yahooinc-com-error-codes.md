---
title: "Messages from X temporarily deferred due to unexpected volume or user complaints – 4.16.55.1; see https://postmaster.yahooinc.com/error-codes"
description: "Messages from X temporarily deferred due to unexpected volume or user complaints - 4.16.55.1; see https://postmaster.yahooinc.com/error-codes"
date: "2022-06-10T08:25:00+00:00"
updated: "2022-05-26T08:25:58+00:00"
categories: ["cp", "linux"]
image: "/blog/media/2022/05/image-42.png"
tags: ["SSL/TLS"]
---

Emails sent from cPanel to yahoo users are being rejected with the following error:

> Messages from X temporarily deferred due to unexpected volume or user complaints – 4.16.55.1; see https://postmaster.yahooinc.com/error-codes

![](/blog/media/2022/05/image-42.png)

This happens because the IP was blacklisted by Yahoo due to user complaints.

To check if the IP is blocked or the domain name, add another domain name to cPanel and test sending emails to yahoo.

If those are also rejected, then the IP is blacklisted in Yahoo’s internal blacklist and you need to submit a check&delist request here: <https://vzmmemberservices.secure.force.com/?fc=SSR>

NOTE: The domain name that is used for sending has to have proper **DKIM, PTR,** and **SPF** records set.

Yahoo will answer via email within a few hours:

![](/blog/media/2022/05/image-40.png)

and notify you if the IP can be removed (no user complaints were received recently) or not:

![](/blog/media/2022/05/image-41.png)

To prevent this from happening again, [follow the instructions here](https://support.wordfly.com/hc/en-us/articles/204923334-Set-up-the-Yahoo-feedback-loop) to set up a Yahoo FBL (FeedBack Loop) that will notify you if a Yahoo user marks your email as spam.
