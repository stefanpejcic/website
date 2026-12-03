---
title: "Old WHMCS links stay in cPanel after migrating an account"
description: "After a cPanel restore, the Upgrade and Billing links still pointed to the old host's WHMCS. Why the app links are copied and how to remove or regenerate them."
date: "2022-05-05T10:39:55+00:00"
updated: "2022-05-17T15:05:13+00:00"
categories: ["cp"]
tags: ["WHM", "Backups"]
image: "/blog/media/2022/05/image-12.png"
---

Migrated cPanel account from one hosting provider to another using the Backup & Restore option, but the upgrade links in cPanel were also transferred. So when the user clicks on any of these options:

![](/blog/media/2022/05/image-9.png)

*cPanel statistics &gt; Upgrade quota option*

[![](/blog/media/2022/05/image-11-1024x472.png)](/blog/media/2022/05/image-11.png)

*cPanel Billing & Software section*

gets redirected to the old WHMCS account

[![](/blog/media/2022/05/chrome_MgK3yoDK3l.png)](/blog/media/2022/05/chrome_MgK3yoDK3l.png)

---

## The Cause

This happenes when hosting providers use the [WHM API 1](https://api.docs.cpanel.net/guides/guide-to-api-authentication/) manually to create integration links. So in this case the old hosting provider added the links using the API, to confirm this list user files inside this links directory:

```
ll /var/cpanel/integration/links/$USERNAME
```

![](/blog/media/2022/05/image-13.png)

and check the userconfig files:

![](/blog/media/2022/05/image-14.png)

<table><tbody><tr><td><strong>.adminconfig</strong></td><td>contains WHMCS token that is added automatically</td></tr><tr><td><strong>.userconfig</strong></td><td>contains the links that were created using the WHM API 1</td></tr></tbody></table>

Another option to list all user integration links is using the API itself, for example to view link to the Invoices:

```
https://hostname.example.com:2087/cpsess##########/json-api/get_integration_link_user_config?api.version=1&user=$USERNAME&app=WHMCS_clientarea_invoices
```

![](/blog/media/2022/05/image-15-1024x146.png)

**UPDATE:** TransferTool seems to also copy these integration links:

![](/blog/media/2022/05/image-37.png)

---

## The Solution

To fix this from **WHMCS &gt; Product** click on the **Manage App Links** button to recreate the links:

[![](/blog/media/2022/05/image-12-1024x394.png)](/blog/media/2022/05/image-12.png)

---

## Another Solution

Another option is to use the API to overwrite the links manually as shown here: <https://api.docs.cpanel.net/guides/guide-to-integration-links/#create-the-integration-link>

But note that the docs are outdated and you will need to modify the commands, for example, this command:

![](/blog/media/2022/05/image-16.png)

..&app=WHMCS+Billing will show an error:

![](/blog/media/2022/05/image-17.png)

so you will need to use:

..&app=WHMCS_clientarea_invoices

![](/blog/media/2022/05/image-15-1024x146.png)

So instead I recommend just regenerating all the links from WHMCS, as shown above. ☝
