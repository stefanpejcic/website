---
title: "cPanel Zone Editor: can't add a CNAME when a TXT record exists"
description: "cPanel's Zone Editor refused a CNAME with 'The request failed, ask your hosting provider to research this error'. A TXT record on the same name was the cause."
date: "2021-10-24T19:23:00+00:00"
updated: "2021-10-07T19:41:19+00:00"
categories: ["cp"]
image: "/blog/media/2021/10/chrome_SjQJaLXwzh.png"
tags: ["DNS"]
---

Recently encountered a weird issue with cPanel DNS Zone Editor that wasn’t mentioned anywhere on cPanel official documentation nor their forums, so I decided to write a quick guide for anyone else that might experience this issue in the future.

The problem was that cPanel was not accepting CNAME record for a subdomain with the following error message:

```
Error: The request failed. (Error ID: xxxxxx) Ask your hosting provider to research this error in cPanel & WHM's main error log.
```

[![](/blog/media/2021/10/chrome_SjQJaLXwzh-1024x326.png)](/blog/media/2021/10/chrome_SjQJaLXwzh.png)

*Error: The request failed. (Error ID: xxxxxx) Ask your hosting provider to research this error in cPanel & WHM’s main error log.*

As I suspected the problem was with that domain’s DNS zone and after troubleshooting the issue I noticed that the line that was causing this problem is a TXT record on that same subdomain:

![](/blog/media/2021/10/T5qPa2zfpj.png)

*line 173*

After removing this TXT record from the DNS zone the CNAME could be successfully added.

Later I was also able to reproduce the issue if the domain already has a CNAME record, cPanel does not allow TXT records to be added:

[![](/blog/media/2021/10/greska-1024x351.png)](/blog/media/2021/10/greska.png)

*Error: The request failed. (Error ID: xxxxxx) Ask your hosting provider to research this error in cPanel & WHM’s main error log.*
