---
title: "How to Install CloudFlare cPanel Plugin"
description: "Back in 2017 Cloudflare released a cPanel plugin making it easier than ever to setup and manage Cloudflare directly from within cPanel. Cloudflare cPanel…"
date: "2020-12-12T15:42:57+00:00"
updated: "2021-03-06T12:26:09+00:00"
categories: ["cp"]
tags: ["cache", "CDN", "Cloudflare", "dns"]
image: "/blog/media/2020/12/screencapture-54-244-113-231-2083-cpsess4831232703-frontend-paper_lantern-cloudflare-index-live-php-1460137488617.png"
---

Back in 2017 Cloudflare released a [cPanel plugin](https://applications.cpanel.net/listings/view/Cloudflare) making it easier than ever to setup and manage Cloudflare directly from within cPanel.

## Cloudflare cPanel plugin Installation

The plugin takes less than five minutes to install on a cPanel server and allows all of your shared hosting customers to enable Cloudflare in just two clicks.

To install the plugin run:

```
bash <(curl -s https://raw.githubusercontent.com/Cloudflare/Cloudflare-CPanel/
master/Cloudflare.install.sh) -k HOST_API_KEY -n 'YOUR_COMPANY_NAME'
```

To get a Host API key you must join the [Cloudflare Partner program](https://www.cloudflare.com/partners/).

Within a few minutes you’ll see: “*Cloudflare module installed successfully*”

By default, only  CNAME records can be handled by this plugin, but you can enable all types of DNS records by changing the following setting in */usr/local/cpanel/base/frontend/paper_lantern/Cloudflare/config.js*

“featureManagerIsFullZoneProvisioningEnabled”: false

```
"featureManagerIsFullZoneProvisioningEnabled": false
```

to

```
"featureManagerIsFullZoneProvisioningEnabled": true
```

After that your customers will be able to use the Cloudflare cPanel plugin to modify all types of DNS records.

![](/blog/media/2020/12/cf.png)

Source: [Cloudflare cPanel Installation Activation Guide](https://www.cloudflare.com/static/media/pdf/cloudflare-cpanel-installation-activation-guide.pdf)
