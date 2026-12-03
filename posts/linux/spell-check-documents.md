---
title: "✔️ Spell check documents in Linux using ispell"
description: "You should really only run this command on text documents, not binary (Word, StarOffice, etc.) documents. At the command line, enter: The following screen…"
date: "2022-08-12T09:24:07+00:00"
updated: "2022-08-12T09:24:07+00:00"
categories: ["linux"]
image: "/blog/media/2022/08/image-14.png"
---

You should really only run this command on text documents, not binary (Word, StarOffice, etc.) documents.

At the command line, enter:

```
ispell <document name>
```

The following screen will appear highlighting the word with spell errors and suggestions will be shown at the bottom:

![](/blog/media/2022/08/image-14-1024x580.png)

If you encounter an error:

![](/blog/media/2022/08/image-13.png)

then you first need to run:

```
yum install aspell-en.x86_64
```

---

MAN page: <https://www.commandlinux.com/man-page/man1/ispell.1.html>
