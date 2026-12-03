---
title: "Upgrade the BIOS on a Supermicro server"
description: "Update the BIOS on a Supermicro server: find the latest version for your board, make a bootable FreeDOS USB with Rufus, run the flash script and verify it."
date: "2021-11-08T11:22:00+00:00"
updated: "2022-10-04T13:58:26+00:00"
categories: ["hardware"]
image: "/blog/media/2021/10/IMG_20211022_073727-scaled.jpg"
---

To upgrade BIOS on SUPERMICRO servers first find the newest BIOS version by looking up your motherboard model and googling it.

[![](/blog/media/2021/10/IMG_20211021_153515-1024x628.jpg)](/blog/media/2021/10/IMG_20211021_153515-scaled.jpg)

In my case, this is an X10SLM-F model with BIOS version 2.7, and as stated on their website: <https://www.supermicro.com/en/products/motherboard/X10SLM-F> the latest version of BIOS is 3.4 so we are going to update it.

The first thing is to download the newest BIOS version from the official website.

- ![](/blog/media/2021/10/mGIrHD9cVr-1024x517.png)
- ![](/blog/media/2021/10/IoTqSiXGfk-1024x517.png)

Then create a bootable USB drive (I used Rufus) and make sure to select the FreeDOS option:

![](/blog/media/2021/10/unnamed-1.png)

and after formatting the USB, extract and copy the downloaded files to it:

![](/blog/media/2021/10/unnamed-1-1.png)

Plug-in the USB drive into the server and power it.

Press F11 to enter the boot menu, then select your USB device (must be formatted as FreeDOS)

After the DOS opens, type in the filename of .bat file followed by the BIOS version, for my motherboard model those are:

```
ami.bat X10SLM1.308
```

[![](/blog/media/2021/10/IMG_20211022_073727-1024x769.jpg)](/blog/media/2021/10/IMG_20211022_073727-scaled.jpg)

after the upgrade is done, reboot the server and head over to BIS to check the version.

![](/blog/media/2021/10/IMG_20211022_074152-1024x641.jpg)

Note that if you are using [IPMI](/blog/?p=9462), the server will first initialze IPMI and then reboot again.
