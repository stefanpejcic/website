---
title: "cPanel account creation failed: out of available IP addresses"
description: "Fix 'Account Creation Status: failed, your system has run out of available ip addresses' in WHM: the package has Dedicated IP enabled; turn it off with IP=n."
date: "2018-02-13T06:05:00+00:00"
updated: "2022-08-12T10:41:45+00:00"
categories: ["cp"]
tags: ["WHM", "Networking"]
image: "/blog/media/2022/08/image-33.png"
---

***Account Creation Status: failed (Your system has run out of available ip addresses, or you do not have permission to use any more ip addresses. (Unable to find an ip address.) )***

You receive the “Account Creation Status: failed” error message while adding a domain from WHM &gt;&gt; Account Functions &gt;&gt; “Create a New Account” option which states that there is no free IP address to assign to your new domain.

The package you are using while adding a domain has the “Dedicated IP” option enabled which searches for a free IP on the server and tries to assign to the every new domain you create. To overcome the issue, you will have to deselect the “Dedicated IP” option from the package which can be achieved via ssh.

Edit the package file located under /var/cpanel/packages

```
nano /var/cpanel/packages/packagename
```

Search for

```
IP=y
```

and replace with:

```
IP=n
```

![](/blog/media/2022/08/image-33-1024x580.png)

Save the file. You should now be able to create an account from WHM successfully.
