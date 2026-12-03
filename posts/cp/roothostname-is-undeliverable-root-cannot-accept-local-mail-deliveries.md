---
title: "WHM: root@hostname is undeliverable, root cannot accept local mail"
description: "WHM system emails fail with 'root@hostname is undeliverable: root cannot accept local mail deliveries'. Set a real address in Edit System Mail Preferences."
date: "2021-09-11T17:53:00+00:00"
updated: "2021-09-08T17:59:09+00:00"
categories: ["cp"]
tags: ["Email", "WHM"]
image: "/blog/media/2021/09/image-3.png"
---

By default on WHM system emails are sent to root@hostname – but it you don’t have that email address created on the server, email delivery will be failed and th**e following error message can be seen on the Sent Summary** page in WHM:

```
root@hostname is undeliverable: root cannot accept local mail deliveries
```

![](/blog/media/2021/09/image-3.png)

*root@hostname is undeliverable: root cannot accept local mail deliveries*

You can either create this email address root@hostname or change the email address to which system emails are delivered on the following page: **WHM &gt; Edit System Mail Preferences**

![](/blog/media/2021/09/unnamed-1024x878.png)
