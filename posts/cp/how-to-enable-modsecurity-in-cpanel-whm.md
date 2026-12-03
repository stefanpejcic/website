---
title: "Enable ModSecurity and Comodo WAF rules in cPanel/WHM"
description: "Install the OWASP ModSecurity Core Rule Set in WHM and add Comodo WAF as a third-party vendor using its YAML URL, so every site on cPanel is protected."
date: "2020-03-05T20:40:00+00:00"
updated: "2021-03-06T10:11:17+00:00"
categories: ["cp"]
image: "/blog/media/2021/03/cpanel-modsecurity-1.png"
tags: ["ModSecurity", "WHM", "Security"]
---

Login to WHM &gt; ModSecurity™ Vendors and under “OWASP ModSecurity Core Rule Set V3.0” click on the “+ install” link and to add a third-party rule set click on “Add Vendor” button.

![](/blog/media/2021/03/cpanel-modsecurity-1-1024x447.png)

*ModSecurity™*

To install Comodo WAF rules:

```
https://waf.comodo.com/doc/meta_comodo_apache.yaml
```

Click”Load” and you will see some info auto-filled, scroll down and click on the “Save” button.

![](/blog/media/2021/03/cpanel-modsecurity-2-1024x447.png)

*ModSecurity™*

That’s it, you now have Comodo WAF rules enabled on your WHM server.

![](/blog/media/2021/03/cpanel-modsecurity-3-1-1024x447.png)

*ModSecurity™*
