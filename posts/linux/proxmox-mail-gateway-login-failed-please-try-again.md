---
title: "Proxmox Mail Gateway Login failed. Please try again."
description: "Login failed to Proxmox MailGateway and 595 status code is reported: To fix simply reset the password: and run: Source: PMG Web login reset"
date: "2022-11-04T10:12:00+00:00"
updated: "2022-11-22T10:53:53+00:00"
categories: ["linux"]
tags: ["Proxmox"]
image: "/blog/media/2022/09/image-2.png"
---

Login failed to Proxmox MailGateway and 595 status code is reported:

![](/blog/media/2022/09/image-2.png)
![](/blog/media/2022/09/image-3.png)

To fix simply reset the password:

```
passwd
```

and run:

```
pmgconfig apicert --force 1​
systemctl restart pmgproxy pmgdaemon​
```

Source: [PMG Web login reset](https://forum.proxmox.com/threads/pmg-web-login-reset.73937/)
