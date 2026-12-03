---
title: "List all subdomains, addon domains and aliases of a cPanel account"
description: "See every domain a cPanel account has, including subdomains, addon domains, aliases and parked domains, in cPanel's Domains page or in the userdata main file."
date: "2021-05-20T17:26:00+00:00"
updated: "2022-08-15T10:41:31+00:00"
categories: ["cp"]
image: "/blog/media/2021/05/domains.png"
---

Here are 2 ways to list all domaind for a cPanel account, including: Subdomains, Addon domains, Aliases and Parked domains.

1. **From cPanel**

Login to the user cPanel and go to “Domains”

![](/blog/media/2021/05/domains-1024x378.png)

2. **From the terminal**

For each cPanel account there is a file “main” located in /var/cpanel/userdata/USERNAME that contains all account details, including domain names.

```
cat /var/cpanel/userdata/USERNAME/main
```

![](/blog/media/2022/08/image-35.png)
