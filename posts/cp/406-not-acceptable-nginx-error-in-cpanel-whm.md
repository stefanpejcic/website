---
title: "Fix 406 Not Acceptable Nginx error in cPanel/WHM"
description: "A 406 Not Acceptable error from Nginx on cPanel means a ModSecurity rule blocked the request. How to find the rule ID in the log and whitelist it in WHM."
date: "2022-12-07T14:24:45+00:00"
updated: "2022-12-02T16:57:53+00:00"
categories: ["cp", "nginx"]
tags: ["Nginx", "ModSecurity", "WHM"]
image: "/blog/media/2022/11/image-35.png"
---

---

406 Not Acceptable Nginx error means that a [ModSecurity](/blog/tag/modsecurity/) rule was triggered.

![](/blog/media/2022/11/image-34.png)

nginx error log:

2022/11/25 09:17:49 [error] 26611#26611: *123 [client 31.3.155.127] ModSecurity: Access denied with code 406 (phase 2). Matched “Operator `Ge' with parameter`5′ against variable `TX:ANOMALY_SCORE' (Value:`10′ ) [file “/etc/nginx/conf.d/modsec_vendor_configs/OWASP3/rules/REQUEST-949-BLOCKING-EVALUATION.conf”] [line “80”] [id “949110”] [rev “”] [msg “Inbound Anomaly Score Exceeded (Total Score: 10)”] [data “”] [severity “2”] [ver “OWASP_CRS/3.3.2”] [maturity “0”] [accuracy “0”] [tag “application-multi”] [tag “language-multi”] [tag “platform-multi”] [tag “attack-generic”] [hostname “1.2.3.4”] [uri “/wp-admin/admin.php”] [unique_id “166938586991.594673”] [ref “”], client: 31.3.155.127, server: stiroporlajsne-aurora.rs, request: “POST /wp-admin/admin.php?page=litespeed-cache HTTP/1.1”, host: “x.rs”, referrer: “https://x.rs/wp-admin/admin.php?page=litespeed-cache”

---

How to fix 406 Not Acceptable nginx error?

To disable ModSecurity in WHM go to ModSecurity Vendors and disable OWASP:

[![](/blog/media/2022/11/image-35-1024x517.png)](/blog/media/2022/11/image-35.png)

Then restart Nginx.

```
service nginx restart
```
