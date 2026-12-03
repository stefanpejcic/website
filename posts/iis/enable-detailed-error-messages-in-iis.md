---
title: "Enable detailed error messages in IIS"
description: "IIS hides error details by default. Show detailed errors for one site or application with a web.config setting while debugging, and why not on production."
date: "2020-07-14T18:34:28+00:00"
updated: "2020-11-14T13:59:14+00:00"
categories: ["iis"]
tags: ["Windows", "Security"]
image: "/blog/media/2020/07/Untitled.png"
---

By default, due to security reasons, IIS hides detailed information about all errors, but you can enable them when needed.

Open the web.config file for the Website or Application that you want to enable detailed error messages and add the following code:

```
<configuration>
 <system.webServer>
   <httpErrors errorMode="Detailed" />
 </system.webServer>
</configuration>
```

Now restart the IIS and you will see detailed error messages for your Application.

## Default Error Messages in IIS

![Default Error Messages in IIS](/blog/media/2020/07/image-13.png)

## Detailed Error Messages in IIS

![Detailed Error Messages in IIS](/blog/media/2020/07/image-14.png)

**NOTE:** You should never enable detailed error messages in IIS for production websites, as this reveals too much information which may lead to different security issues.
