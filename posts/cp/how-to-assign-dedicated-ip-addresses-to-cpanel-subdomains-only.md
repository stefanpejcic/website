---
title: "How to Assign Dedicated IP Addresses to cPanel Subdomains only"
description: "Step 1. Add the dedicated IP address to the user’s subdomain file. Note: username represents the user who requires that each subdomain use a dedicated IP…"
date: "2023-05-01T12:18:14+00:00"
categories: ["cp"]
image: "/blog/media/2023/05/image.png"
tags: ["Networking", "WHM"]
---

**Step 1.** Add the dedicated IP address to the user’s subdomain file.

```
cd /var/cpanel/userdata/username
```

**Note:** username represents the user who requires that each subdomain use a dedicated IP address.

```
nano subdomain.example.com
```

The file’s contents will resemble the following example:

Change the IP line to reflect the dedicated IP address to assign to the subdomain, for example:

ip: 192.168.0.20

![](/blog/media/2023/05/image-2.png)

---

**Step 2.** Rebuild and restart Apache

After you modify the appropriate files, rebuild and restart Apache. To do this, run the following commands:

```
/usr/local/cpanel/scripts/rebuildhttpdconf
/usr/local/cpanel/scripts/restartsrv_apache
```

---

**Step 3**. Add the subdomain’s dedicated IP address to the server’s nameserver records. To do this edit the subdomain’s IP address in WHM’s Edit DNS Zone interface (WHM &gt; DNS Functions &gt; DNS Zone Manager).

![WHM > DNS Functions > DNS Zone Manager](/blog/media/2023/05/image-1-1024x502.png)

*WHM &gt; DNS Functions &gt; DNS Zone Manager*

---

**Step 4**. Reserve the dedicated IP address

To reserve the subdomain’s dedicated IP address, Add the subdomains’ dedicated IP address to the reserved IP list so that the system does not assign it to other accounts or sites.

WHM &gt; IP Functions &gt; Show/Edit Reserved IPs

![ WHM > IP Functions > Show/Edit Reserved IPs](/blog/media/2023/05/image-1024x898.png)

*WHM &gt; IP Functions &gt; Show/Edit Reserved IPs*
