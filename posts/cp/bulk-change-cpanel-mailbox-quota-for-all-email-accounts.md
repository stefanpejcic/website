---
title: "Bulk change mailbox quota for all email accounts in cPanel"
description: "cPanel keeps the quota of every mailbox of a domain in one quota file. Edit it to change the quota for all email accounts at once instead of one by one."
date: "2021-03-02T19:22:22+00:00"
updated: "2021-03-06T08:46:12+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["Email"]
---

in cPanel mailbox quota for all email accounts under a single domain name is stored in a file named *quota*.

To bulk change mailbox quota for all email accounts under one domain you can modify the quota file located in the following path:

```
/home/user/etc/domain/quota
```

*Where user is your cPanel username and domain is the domain name (replace it with your-domain.com).

From this file you can edit the quota shown in bytes for each account individually or for all of them at once using a text editor with search&replace functionality (such as Notepad++) or using a script like this one:

```
cp quota quota.old
awk -F: -v OFS=: '{$2 = "1073741824"; print }' quota > quota.1024
mv quota.1024 quota
```
