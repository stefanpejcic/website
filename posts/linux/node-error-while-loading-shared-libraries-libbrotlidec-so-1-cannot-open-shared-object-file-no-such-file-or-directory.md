---
title: "node: error while loading shared libraries: libbrotlidec.so.1"
description: "Node.js fails to start with 'error while loading shared libraries: libbrotlidec.so.1: cannot open shared object file'. Install the missing library with yum."
date: "2023-04-20T11:00:04+00:00"
categories: ["linux"]
tags: ["Node.js"]
image: "/blog/media/2023/04/slika.png"
---

node: error while loading shared libraries: libbrotlidec.so.1: cannot open shared object file: No such file or directory

![](/blog/media/2023/04/slika-1024x284.png)

Solution:

```
yum install broccoli
```
