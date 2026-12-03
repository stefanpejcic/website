---
title: "Suspend, unsuspend and terminate cPanel accounts from SSH"
description: "List suspended cPanel accounts, suspend one with a reason, lock it so resellers can't unsuspend it, unsuspend it again, or terminate it with killacct."
date: "2021-02-01T20:33:59+00:00"
updated: "2021-05-11T17:25:04+00:00"
categories: ["cp"]
tags: ["WHM"]
image: "/blog/media/2021/02/gif.gif"
---

If you have a larger churn rate you probably have multiple user accounts that are not in use.

In order to check suspended accounts go to: **WHM &gt; List Suspended Accounts** or

```
ls /var/cpanel/suspended
```

![](/blog/media/2021/05/suspended.png)

To suspend an account:

```
/scripts/suspendacct USERNAME
```

You can also add notes to the suspension so that you don’t have to guess why the account is suspended:

```
/scripts/suspendacct USERNAME 'Reason for suspension here'
```

To prevent resellers from unsuspending the account you can add **1** at the end:

```
/scripts/suspendacct USERNAME 'Reason for suspension here' 1
```

To unsuspend an account:

```
/scripts/unsuspendacct USERNAME
```

In order to terminate accounts: **WHM &gt; Terminate an Account**

![](/blog/media/2021/02/gif.gif)

or you can use the following command to terminate an account:

```
/scripts/killacct <user> <y/n>
```

(y/n indicating whether to save the DNS records)
