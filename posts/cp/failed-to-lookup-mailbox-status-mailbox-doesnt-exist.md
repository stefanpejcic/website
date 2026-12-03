---
title: "cPanel Email Disk Usage: Failed to lookup mailbox status"
description: "cPanel's Email Disk Usage showed 'Failed to lookup mailbox status: Mailbox doesn't exist' for a deleted account. Leftover files in etc/domain were the cause."
date: "2021-10-10T18:55:00+00:00"
updated: "2021-10-07T19:18:34+00:00"
categories: ["cp"]
image: "/blog/media/2021/10/unnamed.png"
tags: ["Email"]
---

Error Failed to lookup mailbox status: Mailbox doesn’t exist appears when trying to access the Email Disk Usage section in cPanel. This utility allows you to recover disk space by deleting old messages from your mailbox but one of the cPanel accounts reported the following error message when trying to access it:

![](/blog/media/2021/10/unnamed.png)

*Failed to lookup mailbox status: Mailbox doesn’t exist*

The error message is simple and states that the account vladimir@sport.com does no longer exists, but why is this an issue? Because the email account was not deleted properly and there were still some leftover dovecot files.

On cPanel files associated with email accounts are stored inside users’ **mail** and **etc** directories.

Inside the mail directory there were no files for the mentioned email account:

[![](/blog/media/2021/10/unnamed-2-1024x514.png)](/blog/media/2021/10/unnamed-2.png)

*mail/domain*

But inside the etc folder there were still some files associated with this email account:

[![](/blog/media/2021/10/unnamed-3-1024x517.png)](/blog/media/2021/10/unnamed-3.png)

*etc/domain*

After deleting those files the error message was gone and the Email Disk Usage section was working as expected

[![](/blog/media/2021/10/RwPlff2ZjZ-1024x528.png)](/blog/media/2021/10/RwPlff2ZjZ.png)

*Email Disk Usage*
