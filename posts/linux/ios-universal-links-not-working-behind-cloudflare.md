---
title: "iOS Universal Links not working behind Cloudflare"
description: "iOS Universal Links failed because Cloudflare served a challenge page instead of the apple-app-site-association file. Exclude that file from Cloudflare checks."
date: "2023-03-04T10:54:23+00:00"
updated: "2023-02-09T11:09:03+00:00"
categories: ["linux"]
tags: ["Cloudflare"]
image: "/blog/media/2023/02/image-8.png"
---

Support universal links are used for iOS developers so that users can tap a link to the website and get seamlessly redirected to their installed app without going through Safari.

Apple has pretty well-explained [documentation on how to setup universal links](https://developer.apple.com/library/archive/documentation/General/Conceptual/AppSearch/UniversalLinks.html).

In there it is specified that you should create an **apple-app-site-association** file on your domain and that file will contain json, but the big BUT is not to have .json extension.

On one of the domains that file when opened through the browser shows the content:

![](/blog/media/2023/02/image-7.png)

Apple and online tools such as show that the file does not contain valid JSON.

![](/blog/media/2023/02/image-8.png)

So what is the catch?

When testing with curl I get an error from Cloudflare, and it looks like Cloudflare protection is blocking access to the file:

```
vvcurl https://shop.XXXXXX.com/apple-app-site-association
```

![](/blog/media/2023/02/image-9-1024x588.png)

To confirm this is indeed the case, I bypassed Cloudflare by faking in my hosts file the website to the server IP, and curl gave JSON output:

![](/blog/media/2023/02/image-10.png)

The solution?

Disable Cloudflare protection or create a rule to exclude this file from the checks.
