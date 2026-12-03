---
title: "cPanel WebDAV not working for one account: Can't locate Cpanel/Carp.pm"
description: "WebDAV failed for one cPanel account with 400 Bad Request and 'Can't locate Cpanel/Carp.pm in @INC'. Deleting a stale webdav_locks.bin.lock file fixed it."
date: "2023-02-11T15:56:07+00:00"
updated: "2023-03-23T10:21:46+00:00"
categories: ["cp"]
tags: ["Logs"]
image: "/blog/media/2023/01/image-5.png"
---

cPanel WebDav not working for a single cPanel account:

![](/blog/media/2023/01/image-5.png)

```
tail /usr/local/cpanel/logs/cpdavd_error_log
```

PROPFIND: / -&gt; 400 ‘Bad Request’ {Can’t locate Cpanel/Carp.pm in @INC (you may need to install the Cpanel::Carp module) (@INC contains:) at /usr/local/cpanel/Cpanel/Logger.pm line 514.      }

---

To fix this problem, navigate to .cpanel directory and remove the **webdav_locks.bin.lock** file

![](/blog/media/2023/01/image-6.png)
