---
title: "Adding new DNS zone to Poweradmin"
description: "First log into Poweradmin and click on Add master zone: In this example, I will use 18.21.22.0/24 so the zone name is: 22.21.18.in-addr.arpa Click on the…"
date: "2026-04-27T12:43:12+00:00"
updated: "2026-07-05T19:06:46+00:00"
categories: ["linux"]
tags: ["poweradmin", "powerdns"]
image: "/blog/media/2022/06/chrome_jlFx5SHChc.png"
---

First log into Poweradmin and click on **Add master zone**:

![](/blog/media/2022/06/chrome_QnvpEfAnyS.png)

In this example, I will use **18.21.22.0/24** so the zone name is: **22.21.18.in-addr.arpa**

![](/blog/media/2022/06/chrome_jlFx5SHChc.png)

Click on the **Add zone** button then edit the new zone and add nameservers:

![](/blog/media/2022/06/nameservers.png)

Go to [**RIPE NCC**](https://access.ripe.net/) and add the domain:

![](/blog/media/2022/06/mspaint_jD1TDfsn7s.png)

Added successfully:

![](/blog/media/2022/06/mspaint_KgUWEv1MUc.png)

Note that it may take a few minutes for the propagation and you may get the following error if nameservers haven’t propagated yet:
Server is not authoritative for 22.21.18.in-addr.arpa. [Learn More](https://www.ripe.net/manage-ips-and-asns/db/support/configuring-reverse-dns#4--reverse-dns-troubleshooting)
