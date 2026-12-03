---
title: "Linux free command: understand used, cached and available memory"
description: "Read the output of free correctly: what used, buff/cache, swap and available memory mean, and why cached memory isn't really used memory on Linux."
date: "2020-02-11T18:45:00+00:00"
updated: "2021-05-11T19:18:38+00:00"
categories: ["linux"]
image: "/blog/media/2021/05/memory.png"
---

`free` utility shows the amount of free / used memory.

![](/blog/media/2021/05/memory.png)

*free*

The biggest misinterpretations that I’ve seen on both Windows and Linux systems are with the *swap* and *cached* memory.

**Cached memory** is exactly what it sounds: memory dedicated for cache. Cache from this memory can be dropped at any time when needed, for example if some process needs a big chunk of memory, the kernel can simply give it some of the cached memory.

**swap** is a part of disk that is used when physical RAM memory is full. Unlike Cached memory, Swap will never use caching.

So, in plain English: **available memory is both cached memory and used, while swap is only used.**

`free` shows the following information:

<table><tbody><tr><td><strong>total</strong></td><td>total physical memory: RAM + SWAP</td></tr><tr><td><strong>used</strong></td><td>used memory excluding buffered/cached memory</td></tr><tr><td><strong>free</strong></td><td>unused memory</td></tr><tr><td><strong>shared</strong></td><td>sum of memory used by tmpfs file system</td></tr><tr><td><strong>cache (buff)</strong></td><td>memory dedicated for caching that can be released if needed</td></tr><tr><td><strong>available</strong></td><td>actually available memory</td></tr></tbody></table>

Available memory includes both free memory and buffered/cached memory.

![](/blog/media/2021/05/available.png)

*available RAM*

Total memory is obviously total: RAM and SWAP.

![](/blog/media/2021/05/total.png)
