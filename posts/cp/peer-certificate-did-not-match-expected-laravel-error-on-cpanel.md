---
title: "stream_socket_enable_crypto(): Peer certificate did not match expected Laravel Error on cPanel"
description: "If you are running WHM / cPanel navigate to WHM and Under Tweak Settings change the “Restrict outgoing SMTP to root, exim, and mailman (FKA SMTP Tweak)” from…"
date: "2021-11-03T18:25:00+00:00"
updated: "2021-10-21T18:33:34+00:00"
categories: ["cp"]
tags: ["laravel", "ssl"]
image: "/blog/media/2021/10/image-6.png"
---

Here is how to solve the following error in WHM / cPanel:

```
stream_socket_enable_crypto(): Peer certificate CN=`xxxx.com' did not match expected CN=`smtp.sendgrid.net'
```

As of PHP 5.6 peer verification is enabled by default (<http://php.net/manual/en/migration56.openssl.php>).

If you are running WHM / cPanel navigate to WHM and Under **Tweak Settings** change the “*Restrict outgoing SMTP to root, exim, and mailman (FKA SMTP Tweak)*” from “On” to “Off”, or navigate to “SMTP Restrictions” and disable it.

![](/blog/media/2021/10/image-6.png)
