---
title: "Getting file information using stat"
description: "stat prints file information, including last modified, changed or accessed time. On Unix systems every file has 4 timestamps: By default ls -l shows only…"
date: "2020-05-11T18:30:00+00:00"
updated: "2021-05-11T18:44:59+00:00"
categories: ["linux"]
image: "/blog/media/2021/05/stat.png"
---

**stat** prints file information, including last modified, changed or accessed time.

On Unix systems every file has 4 timestamps:

<table><tbody><tr><td><strong>ctime</strong></td><td>change time – when the file was modified, permissions changed, etc.</td><td></td></tr><tr><td><strong>atime</strong></td><td>accessed time – when file was read (counting utilities such as grep)</td><td></td></tr><tr><td><strong>mtime</strong></td><td>modified time – when the file content was changed</td><td></td></tr><tr><td><strong>birth</strong></td><td>created time – not used because it has no value</td><td></td></tr></tbody></table>

By default **ls -l** shows only *mtime*, **ls –time=** option can display *atime* or *ctime* instead, but it’s much convenient to use stat:

![](/blog/media/2021/05/stat.png)

*stat example linux*

For more options run **[man 1 stat](https://man7.org/linux/man-pages/man1/stat.1.html)**
