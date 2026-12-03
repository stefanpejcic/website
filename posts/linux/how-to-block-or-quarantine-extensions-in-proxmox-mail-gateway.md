---
title: "Block or quarantine attachment types in Proxmox Mail Gateway"
description: "Block or quarantine emails with dangerous attachments like .cab in Proxmox Mail Gateway by matching both the content type and the file name."
date: "2022-02-26T10:21:00+00:00"
updated: "2022-01-26T10:23:39+00:00"
categories: ["linux"]
image: "/blog/media/2022/01/image-21.png"
tags: ["Proxmox", "Email", "Spam"]
---

To block incoming emails in [Proxmox Mail Gateway](https://www.proxmox.com/en/proxmox-mail-gateway) that contain attachments with a specific extension, for example, .cab I recommend blocking both the extension (MIME type) and the filename (files that end with .cab).

To do this first log in to Proxmox Mail Gateway and under **Mail Filter &gt; What Objects &gt; Dangerous Conten**t add the following:

**Content Type Filter**: extension name (e.g. .cab)

![](/blog/media/2022/01/image-19.png)

**Match Filename**: extension name (e.g. .cab)

![](/blog/media/2022/01/image-20.png)

So afterwards the Dangerous Content object should look like this:

![](/blog/media/2022/01/image-21.png)

After setting this extension and file name in the What objects section, the default action is to still deliver the emails but without the blocked attachment:

[![](/blog/media/2022/01/image-22-1024x217.png)](/blog/media/2022/01/image-22.png)

To quarantine or block emails containing these extensions, modify the **Mail FIlter &gt; Block Dangerous Files** rule and add the **Quarantine** or **Block** action depending on the desired action.

![](/blog/media/2022/01/image-24.png)

After that any emails that contain this extensions will be quarantined:

[![](/blog/media/2022/01/image-23-1024x142.png)](/blog/media/2022/01/image-23.png)
