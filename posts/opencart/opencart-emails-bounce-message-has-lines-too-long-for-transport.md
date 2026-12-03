---
title: "OpenCart emails bounce: message has lines too long for transport"
description: "OpenCart emails on cPanel bounce with 'message has lines too long for transport'. Wrap base64_encode() in chunk_split() in mail.php to fix the line length."
date: "2022-06-14T13:24:14+00:00"
updated: "2022-06-13T13:28:45+00:00"
categories: ["opencart"]
tags: ["Email", "PHP", "cPanel"]
image: "/blog/media/2022/06/chrome_LPTZmj5uYA.png"
---

In cPanel emails from OpenCart are bouncing back with the error message: **message has lines too long for transport**

![](https://i.imgur.com/iAoRFEC.png)

To fix this edit the **/system/library/mail/mail.php**and encase every instance of **base64_encode()**with **chunk_split()**

`$message .= base64_encode($this->html) . $eol;`
becomes

`$message .= chunk_split(base64_encode($this->html)) . $eol;`

![](/blog/media/2022/06/chrome_LPTZmj5uYA.png)
