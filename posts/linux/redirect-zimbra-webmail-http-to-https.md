---
title: "Redirect Zimbra webmail from HTTP to HTTPS"
description: "Force Zimbra webmail to HTTPS with one command: switch to the zimbra user and set zimbraReverseProxyMailMode to redirect with zmprov for the server."
date: "2018-03-06T15:24:00+00:00"
updated: "2021-03-06T15:30:11+00:00"
categories: ["linux"]
tags: ["Zimbra", "SSL/TLS"]
---

To redirect HTTP to HTTPS, switch to zimbra user:

```
su - zimbra
```

then run:

```
zmprov ms SERVER_HOSTNAME zimbraReverseProxyMailMode redirect
```

that’s it!
