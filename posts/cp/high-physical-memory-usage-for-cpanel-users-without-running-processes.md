---
title: "High Physical Memory Usage for cPanel users without running processes"
description: "Here is how to fix high physical memory usage for cPanel users without any running processes. Memory Usage cPanel In cPanel graphs on the right sidebar…"
date: "2021-06-29T17:15:10+00:00"
updated: "2023-01-13T09:46:43+00:00"
categories: ["cp", "linux"]
image: "/blog/media/2021/06/drop-caches.png"
tags: ["CloudLinux"]
---

Here is how to fix high physical memory usage for cPanel users without any running processes.

![](/blog/media/2021/06/pwQ6l.png)

*Memory Usage cPanel*

In cPanel graphs on the right sidebar “Physical Memory Usage” contains “Cached” memory in its calculation which may confuse most of the users.

Cached memory is used but can be free up if the system needs it, but it can be confusing to see high physical memory usage warning, without any processes actively using this memory.

```
free -mh
htop
```

You can check your disk cache by doing the following where XXX is your user ID and looking for `Cached:` value.

```
cat /proc/bc/XXX/meminfo
```

On CloudLinux OS 7 hybrid with a 4.18 kernel this file is located:

```
cat /sys/fs/cgroup/memory/lveXXX/memory.stat
```

To get your user id all you need to do is `id username` where ‘username’ is your username (eg `id root`, `id cpanelusername`, `id apache`, etc…) and this will give you a numerical ID to replace the XXX with.

### How to clear cPanel cache for all users

To clear cache in Linux OS, run the following command:

```
sync; echo 1 > /proc/sys/vm/drop_caches
```

![](/blog/media/2021/06/drop-caches.png)

[CloudLinux Docs Reference](https://docs.cloudlinux.com/index.html?memory_limits.html), [ZenDesk KB Reference](https://cloudlinux.zendesk.com/hc/en-us/articles/115004580905-Checking-personal-users-disk-cache-if-lveinfo-shows-memory-usage-but-no-processes-there-)
