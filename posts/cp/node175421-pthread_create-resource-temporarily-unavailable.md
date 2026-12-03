---
title: "Node.js on cPanel: pthread_create: Resource temporarily unavailable"
description: "A Node.js app on cPanel returned 503 with 'pthread_create: Resource temporarily unavailable' in stderr.log. Kill the user's node processes and restart the app."
date: "2023-08-28T10:15:50+00:00"
categories: ["cp"]
tags: ["Node.js", "CloudLinux"]
image: "/blog/media/2023/08/2023-08-28_12-15.png"
---

Restarting a NodeJS application in cPanel *(CloudLinux) gives 503 error and the stderr.log states:

```
Exception ignored in: <_io.TextIOWrapper name='<stdout>' mode='w' encoding='utf-8'>
BrokenPipeError: [Errno 32] Broken pipe
node[175421]: pthread_create: Resource temporarily unavailable
node[175468]: pthread_create: Resource temporarily unavailable
node[175524]: pthread_create: Resource temporarily unavailable
node[175583]: pthread_create: Resource temporarily unavailable
node[175654]: pthread_create: Resource temporarily unavailable
node[175713]: pthread_create: Resource temporarily unavailable
node[175979]: pthread_create: Resource temporarily unavailable
node[176032]: pthread_create: Resource temporarily unavailable
```

This occurs when NodeJS app was started from the terminal, and NodeJS Application Manager can’t acquire a lock on the application files.

To resolve the problem, simply terminate all node processes for the user and start the application from the cPanel &gt; NodeJS Application Manager.

![](/blog/media/2023/08/2023-08-28_12-16.png)
