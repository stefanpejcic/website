---
title: "LiteSpeed: No request delivery notification from LSAPI application, possible dead lock"
seo_title: "Fix LSAPI 'possible dead lock' error on LiteSpeed"
description: "Nextcloud on CyberPanel hung with 'No request delivery notification has been received from LSAPI application, possible dead lock'. Recreate /tmp/lshttpd to fix it."
date: "2022-04-21T14:15:00+00:00"
updated: "2022-03-11T14:52:39+00:00"
categories: ["cyberpanel"]
image: "/blog/media/2022/03/image-3.png"
tags: ["LiteSpeed", "File permissions"]
---

On a small VPS runing CyberPanel and NextCloud the NextCloud pages were loading forever. When checking the cyberpanel error log the following error stood out:

No request delivery notification has been received from LSAPI application, possible dead lock.

![](/blog/media/2022/03/image-3-1024x498.png)

After restarting the LiteSpeed service, NextCloud started loading but after a few minutes failed again with the same error. upon rechecking the error log again, I noticed that the LSWS service upon restart re-creates swap file and unlocks pid file [/tmp/lshttpd/lsphp.sock.pid]

![](/blog/media/2022/03/image-4.png)

but when going to the /tmp/lshttpd folder the last modified date wasn’t changed, indicating that for some reason (permissions) LiteSpeed failed to recreate them. For a quick fix, instead of changing the permissions, simply stop litespeed web service, rename the directory and restart litespeed. That way Litespeed recreates the entire lshttpd folder in /tmp.

```
service litespeed stop
mv /tmp/lshttpd/ /tmp/lshttpd1/
service litespeed start
```
