---
title: "Fix 'Domain has an outgoing mail hold' in cPanel"
description: "Emails stuck with 'Domain has an outgoing mail hold. Message will be reattempted later'? Remove the hold from the cPanel hold files or release it with whmapi1."
date: "2021-09-27T15:50:09+00:00"
categories: ["cp"]
tags: ["Email", "Exim"]
image: "/blog/media/2021/09/image-5.png"
---

Here is how to solve the following error message: Domain has an outgoing mail hold. Message will be reattempted later.

![](/blog/media/2021/09/image-4.png)

grep the cPanel username / email address and if found remove it from the following files:

```
/etc/outgoing_mail_hold_users
/etc/outgoing_mail_suspended_users
/etc/email_send_limits
```

Or via WHM API:

```
whmapi1 unsuspend_outgoing_email user=USERNAME
whmapi1 release_outgoing_email user=USERNAME
```
