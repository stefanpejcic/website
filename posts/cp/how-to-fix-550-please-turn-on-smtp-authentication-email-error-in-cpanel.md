---
title: "How to fix 550 Please turn on SMTP Authentication email error in cPanel"
description: "550 Please turn on SMTP Authentication in your mail client. mail-yw1-f48.google.com [209.85.161.48]:32858 is not permitted to relay through this server without…"
date: "2021-06-10T16:53:00+00:00"
updated: "2021-06-13T17:05:58+00:00"
categories: ["cp"]
image: "/blog/media/2021/06/Email-Error-550-Please-turn-on-SMTP-Authentication-.jpg"
tags: ["Email", "SMTP"]
---

After using transfer tool to transfer a single cPanel account from one server to another, transfer tool failed to detect the email routing settings for some of the domains, and the weirdest thing happened: no routing setting was set for the domain names.

As a consequence, all emails sent to these domains is rejected with the following error message:

> Message not delivered
>
> 550 Please turn on SMTP Authentication in your mail client. [mail-yw1-f48.google.com](https://leap-solutions.com/cpanel-email-error-550-please-turn-on-smtp-authentication/mail-yw1-f48.google.com) [209.85.161.48]:32858 is not permitted to relay through this server without authentication.”

![](/blog/media/2021/06/Email-Error-550-Please-turn-on-SMTP-Authentication-.jpg)

*550 Please turn on SMTP Authentication error*

To fix this, simply head over to **cPanel &gt; Email Routing** and recheck the “Auto Detect” or “Local”

![](/blog/media/2021/06/email-routing-cpanlez-1.png)

Select the domain name and re-set the desired option:

![](/blog/media/2021/06/email-routing.png)

After doing that the emails should start receiving normally.
