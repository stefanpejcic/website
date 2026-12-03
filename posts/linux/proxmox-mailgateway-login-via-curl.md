---
title: "Log in to the Proxmox Mail Gateway API with curl"
description: "Get an authentication ticket and CSRF token from the Proxmox Mail Gateway API with one curl command, to use in later API calls, with an example response."
date: "2023-09-25T11:28:39+00:00"
categories: ["linux"]
tags: ["Proxmox"]
image: "/blog/media/2023/09/chrome_gJoMvrsPqr.png"
---

Proxmox MailGateway login via Curl:

```
curl -k -d 'username=root@pam' --data-urlencode 'password=YOUR_PASSWORD' --insecure https://PMG_HOSTNAME:8006/api2/json/access/ticket
```

Example response:

```
{"data":{"CSRFPreventionToken":"65116E08:CSRF_TOKEN","role":"root","ticket":"PMG:root@pam:65116E08::TICKET","username":"root@pam"}}
```
