---
title: "Remove reseller branding when transferring a cPanel account"
description: "A transferred cPanel account kept its old reseller's custom branding. Delete the files in var/cpanel/reseller/brand or revoke reseller privileges in WHM."
date: "2022-04-27T13:13:00+00:00"
updated: "2022-04-21T14:32:05+00:00"
categories: ["cp"]
tags: ["WHM"]
image: "/blog/media/2022/04/cpanel-reseller-branding.png"
---

Scenario: cPanel user X was under a reseller account that applied custom branding, so now when user X wants to migrate its cPanel account to another hosting and uses either Transfer Tool or Backup&Restore method, those custom branding options are also migrated.

![](/blog/media/2022/04/image-111.png)

These files are stored in **/home/USERNAME/var/cpanel/reseller/brand** directory, so if you wish to remove them, one way is to simply navigate to the directory and delete files.

![](/blog/media/2022/04/image-112.png)

Another option is to revoke reseller privileges for that account from **WHM &gt; Reseller Center**

![](/blog/media/2022/04/image-113.png)
