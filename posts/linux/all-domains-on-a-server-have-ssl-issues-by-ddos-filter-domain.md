---
title: "All sites show SSL certificates issued by DDoS-Filter.domain"
description: "Every site on a cPanel server suddenly showed a certificate from DDoS-Filter.domain. It means the provider's DDoS mitigation is filtering traffic to your IP."
date: "2022-12-10T09:27:41+00:00"
categories: ["linux", "cp"]
tags: ["DDoS", "SSL/TLS"]
image: "/blog/media/2022/12/image-1.png"
---

Recently on a cPanel/WHM server, all SSLs’ were replaced with self-signed certificates issued by DDoS-Filter.domain

![](/blog/media/2022/12/image-1.png)

*DDoS-Filter.domain*

This is an indicator of DDoS protection (mitigation) that was triggered either by a large number of connections to the server/data center or manually by the hosting provider (switching from “Sensor” to “Permanent” mode).

DDoS mitigation has 2 modes:

- **Permanent**: *traffic toward IP is always filtered*
- **Sensor:***the protection is inactive until an attack is detected and mitigation starts*

If you notice this SSL **contact your hosting provider** immediately.
