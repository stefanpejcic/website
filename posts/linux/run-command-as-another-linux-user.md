---
title: "Run command as another 🐧 Linux user"
description: "To run a command as another user on Linux, use: or or"
date: "2018-03-30T21:16:00+00:00"
updated: "2021-03-13T16:32:58+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

To run a command as another user on Linux, use:

```
sudo -u USERNAME COMMAND
```

or

```
su USERNAME -s /bin/bash -c COMMAND
```

or

```
runuser -l  USERNAME -c 'COMMAND'
```
