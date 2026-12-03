---
title: "Create a .zip or .tar.gz archive in Ubuntu Linux (command line)"
description: "With Gnome, this is as easy as opening a file browser > select file(s) > right click > Compress… Here are the simple cases for the command line. For many…"
date: "2019-02-16T13:12:00+00:00"
updated: "2021-02-16T13:14:16+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
tags: ["Ubuntu"]
---

With Gnome, this is as easy as opening a file browser &gt; select file(s) &gt; right click &gt; Compress…

Here are the simple cases for the command line.  For many more advanced options, check the man pages for zip and tar.

```
zip -r my_archive.zip /path/of/files/to/compress/

tar -zcvf my_archive.tar.gz /path/of/files/to/compress/
```

…and to uncompress an archive on the command line:

```
unzip my_archive.zip

tar -xvf my_archive.tar.gz
```

I know this is really basic stuff, right?  Perhaps now that I’ve blogged it I won’t forget again.
