---
title: "Run several Linux commands in a row with ;"
description: "Run Linux commands one after another on one line by separating them with a semicolon, and why to be careful when stacking commands that delete files."
date: "2021-01-27T09:49:08+00:00"
updated: "2021-01-27T09:49:08+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2020/11/linux.jpg"
---

This is called command stacking.

To stack commands, use a **semicolon** (**;**) between commands, like this:

```
cd /etc ; ls -l
```

Be very careful when command stacking, especially when deleting or moving files! Make sure what you typed is what you want!
