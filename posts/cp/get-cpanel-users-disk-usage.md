---
title: "Check a cPanel user's disk usage from WHM or SSH"
description: "Five ways to check how much disk space a cPanel user uses: WHM List Accounts, du, the repquota cache, the quota command and cPanel's own datastore file."
date: "2020-12-10T18:59:00+00:00"
updated: "2021-01-28T19:08:31+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/account.png"
tags: ["Disk space & inodes", "WHM"]
---

Here is how to get a user’s disk space usage on a cPanel user:

## WHM

You can see the usage on the left-hand side of cPanel, or in the ‘List Accounts’ view of WHM:

![](/blog/media/2021/01/account-1024x637.png)

## du:

```
du -h /home/$user
```

## Quota cache:

```
egrep "^${user} " /var/cpanel/repquota.cache
```

## Actual quota:

```
quota -v | egrep "^${user} "
```

## cPanel datastore:

```
cat /home/$user/.cpanel/datastore/_usr_bin_quota_-v
```
