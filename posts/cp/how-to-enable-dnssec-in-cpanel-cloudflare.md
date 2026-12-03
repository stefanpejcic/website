---
title: "Enable DNSSEC in cPanel and Cloudflare"
description: "Turn on DNSSEC for a domain: create the key in cPanel's Zone Editor or in Cloudflare, then send the DS record to your domain registrar to activate it."
date: "2022-10-22T12:09:00+00:00"
updated: "2022-10-21T12:11:25+00:00"
categories: ["cp"]
tags: ["DNS", "Cloudflare", "Security"]
image: "/blog/media/2022/10/image-19.png"
---

Domain Name System Security Extensions (DNSSEC) adds an additional layer of security to the old DNS system. There are two steps for using it:

1. Create the DNSSEC record on your cPanel account or Cloudflare
2. Let your domain registrar know that you want to use DNSSEC

---

To create a DNSSEC record in cPanel:

From **cPanel &gt; Zone Editor**

![](/blog/media/2022/10/image-10.png)

click on **DNSSEC** next to your domain name:

![](/blog/media/2022/10/image-11.png)

NOTE: If you don’t see DNSSEC button next to your domain names, then the option is not available on your hosting and you should contact the provider to enable it.

Click on the **Create Key** button to create a new key

![](/blog/media/2022/10/image-12-1024x334.png)

and again **Create** on the popup

![](/blog/media/2022/10/image-13-1024x296.png)

New key will be created and you will see the following fields:

- Key Tag
- Algorithm
- Digest Type (Algorithm 2 and 13)

Copy this information and send it to your domain registrar to add these records for you:

![](/blog/media/2022/10/image-14.png)

After your domain registrar adds the records you should receive a notification from the main registry.

![](/blog/media/2022/10/image-19.png)

---

If you are using Cloudflare nameservers, then the DNSSEC has to be created there.

From the Cloudflare dashboard go to your domain name, then **DNS,** and scroll down to the DNSSEC section. Click on the **Enable DNSSEC** button.

![](/blog/media/2022/10/image-16-1024x226.png)

The record will be created and you need to copy and send the **DS record** to your domain registrar:

[![](/blog/media/2022/10/image-17-1024x517.png)](/blog/media/2022/10/image-17.png)

Click on the **Confirm** button and the status of the DNSSEC section will show *pending*.

![](/blog/media/2022/10/image-18-1024x276.png)

Send the DS record to your domain registrar and after they add it, Cloudflare will show the status *protected.*

![](/blog/media/2022/10/image-15-1024x263.png)
