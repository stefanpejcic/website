---
title: "How to add custom logo to cPanel login page"
description: "To add a custom logo to the cPanel login page you can either overwrite the default cPanel logo or upload a new one from WHM. How to overwrite cPanel login…"
date: "2022-06-17T11:11:20+00:00"
updated: "2022-06-14T11:11:45+00:00"
categories: ["cp"]
image: "/blog/media/2022/06/chrome_cIwEe6Mvbr.png"
---

To add a custom logo to the cPanel login page you can either overwrite the default cPanel logo or upload a new one from WHM.

## How to overwrite cPanel login logo

To overwrite the default logo, simply upload the file in the same folder:

1. SFTP to your server .
2. Navigate to **/usr/local/cpanel/base/unprotected/cpanel/images/**
3. Save your logo over cpanel-logo.png.

![](/blog/media/2022/06/chrome_cIwEe6Mvbr.png)

Then visit http://example.com/cpanel in the browser.

---

## How to upload a new login logo

To upload a new logo image from WHM, navigate to *cPanel » Customization*

![](/blog/media/2022/06/chrome_KQMTxedKCL.png)
