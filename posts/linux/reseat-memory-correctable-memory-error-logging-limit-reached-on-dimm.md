---
title: "Dell: Correctable memory error logging limit reached on DIMM"
description: "A Dell PowerEdge R630 showed 'Reseat memory. Correctable memory error rate exceeded' on a DIMM. Update BIOS and iDRAC, then swap the DIMM to find the fault."
date: "2025-06-20T11:11:00+00:00"
updated: "2023-05-26T06:17:42+00:00"
categories: ["linux", "hardware"]
image: "/blog/media/2022/09/chrome_9vA0BiJoTd.jpg"
---

On a [Dell PowerEdge R630](https://www.dell.com/en-us/shop/productdetailstxn/poweredge-r630) server the following error is displayed:

**A3. Reseat memory. Correctable memory error rate exceeded.**

Simillar error is displayed on iDRAC:

**Correctable Memory Error Log Limit Reached**

![](/blog/media/2022/09/image-1024x595.png)

This error indicates that there is a problem with this card and it should be replaced. The first thing to check is if all the RAM is visible on the server:

![](/blog/media/2022/09/image-1.png)

If all RAM is visible and usable, then the problem was detected on time and you should perform the following steps to resolve it:

## Update BIOS and IPMI

Update the service processor firmware and BIOS for the server.

<iframe frameborder="0" height="282" src="/blog/hardware/how-to-upgrade-bios-on-supermicro-servers/embed/#?secret=FuaRLYLHXk#?secret=64esjnSMi2" title="“How to upgrade BIOS on Supermicro servers” — SysAdmin Blog" width="500"></iframe>

---

## Swap or Replace DIMM

Swap faulted DIMM with any other DIMM. If the issue is followed to new slot replace the faulty DIMM, but if the issue stays back in the same slot replace the motherboard.
