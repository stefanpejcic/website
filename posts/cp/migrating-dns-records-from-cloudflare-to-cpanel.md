---
title: "Migrate DNS records from Cloudflare to cPanel"
description: "Move a DNS zone from Cloudflare back to cPanel: export the BIND file from Cloudflare and add its records to the domain's zone file in /var/named."
date: "2022-03-12T15:08:00+00:00"
updated: "2022-04-15T15:20:36+00:00"
categories: ["cp"]
image: "/blog/media/2022/03/cloudlflare-zapisi.png"
tags: ["Cloudflare", "DNS", "BIND"]
---

Both Cloudflare and cpanel store DNS zones in standard [BIND](https://en.wikipedia.org/wiki/Zone_file) files. When moving a DNS zone from cPanel to Cloudflare, Cloudflare checks and inserts DNS entries automatically. But, when transferring DNS from Cloudflare to cPanel we must manually add the entries.

The easiest way is to export the DNS zone from Cloudflare and import it in cPanel. On Cloudflare navigate to **DNS &gt; Advanced &gt; Export**

![](/blog/media/2022/03/cloudlflare-zapisi.png)

![](/blog/media/2022/03/yapisi.png)

*Exported BIND file from Cloudflare*

On cPanel domain zone file is stored in **/var/named/domain.com.db**

Edit the file with your favorite text editor and add the exported records from Cloudflare.
