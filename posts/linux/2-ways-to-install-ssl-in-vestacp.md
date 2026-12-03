---
title: "2 ways to Install SSL in VestaCP"
description: "Installing an SSL via Vesta Control Panel Installing a free Let’s Encrypt SSL via terminal Installing SSL via Vesta Control Panel To add a SSL to a…"
date: "2022-12-27T09:24:45+00:00"
updated: "2022-12-23T07:33:58+00:00"
categories: ["linux"]
tags: ["letsencrypt", "ssl", "vestacp"]
image: "/blog/media/2022/11/image-8.png"
---

- Installing an SSL via Vesta Control Panel
- Installing a free Let’s Encrypt SSL via terminal

---

## Installing SSL via Vesta Control Panel

To add a SSL to a website in Vesta, you must first complete the following:

- Add the domain name
- Change DNS to the server
- Generate/Purchase SSL

When done, navigate to **WEB &gt; EDIT**

![](/blog/media/2022/11/image-8-1024x387.png)

Select SSL Support and add the SSL:

![](/blog/media/2022/11/image-9.png)

then scroll to the bottom and click **save**.

---

## Installing a free Let’s Encrypt SSL via terminal

This step will install LetsEncrypt the same way you can install it via Vesta web panel.

Run the script after adding the domain to VestaCP and confirming that it is pointing to the server:

```
v-add-letsencrypt-domain admin domain.com
```

💡 Replace admin with the **username** and **domain.com** with the actual domain name.

*/usr/local/vesta/bin/v-add-letsencrypt-domain* is a built-in tool that checks and validates domains via Let’s Encrypt.

---
