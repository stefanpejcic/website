---
title: "Proxmox Mail Gateway: Login failed. Please try again (595)"
description: "Proxmox Mail Gateway rejects the web login with status 595. Reset the root password, regenerate the API certificate and restart pmgproxy and pmgdaemon."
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
