---
title: "Create private nameservers for cPanel/WHM"
description: "Set up private nameservers like ns1.yourdomain.com on cPanel: create glue records at the registrar, add the nameservers in WHM and create their A records."
date: "2022-10-17T02:16:00+00:00"
categories: ["cp"]
image: "/blog/media/2022/10/image-9.png"
tags: ["DNS", "WHM"]
---

**Step 1.** First, decide on the nameservers (e.g. ns1.domain.com & ns2.domain.com) and then create [GLUE records](https://support.cpanel.net/hc/en-us/articles/360055936073-What-are-GLUE-records-) for them: [How to set up nameservers with Domain Name Registrars](https://support.cpanel.net/hc/en-us/articles/360052918774-How-to-set-up-nameservers-with-Domain-name-registrars)

---

**Step 2.** After the nameservers have been created and [propagated](https://support.cpanel.net/hc/en-us/articles/360050184494-What-is-DNS-propagation), add them to **WHM &gt;&gt; Home &gt;&gt; Server Configuration &gt;&gt; Basic WebHost Manager Setup**

![](/blog/media/2022/10/image-7.png)

Add the nameservers and click on “**Save Changes**“

---

**Step 3.** On the same page click on the button “**Configure Address Records**” next to each record that you added, and assign an IP to it – can be the same IP.

![](/blog/media/2022/10/image-8.png)

---

**Step 4.** Under **DNS Functions &gt;&gt; Nameserver Record Report** check if the new nameservers are visible, if not run the */usr/local/cpanel/scripts/updatenameserverips* script to force update.

![](/blog/media/2022/10/image-9.png)

**Step 5.** Point the domain name to its custom nameservers:

Godaddy: <https://uk.godaddy.com/help/change-nameservers-for-my-domains-664>

---

That’s it!

TIP: because the newly created nameservers can take up to 12hrs to propagate, add them one day earlier in order to avoid any downtime.
