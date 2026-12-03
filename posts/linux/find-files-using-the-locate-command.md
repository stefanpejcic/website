---
title: "Find files 🔍 using the locate command"
description: "locate = find data files, programs, directories, & objects matching your search. For example: Since you usually receive quite a long list when running…"
date: "2021-03-06T08:19:56+00:00"
updated: "2021-03-06T08:19:56+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

**locate**= find data files, programs, directories, & objects matching your search.

For example:

```
locate license
```

Since you usually receive quite a long list when running locate, you’ll probably want to do this:

```
locate <search term> | more -or-
locate <search term> | less
```

**locate**searches a database called **slocate.db**on your hard drive which is updated every night. To manually update the database, login as root & then run:

```
updatedb
```

Note that locate searches by name only. To search by any other attribute, use **find**. To search only for commands, use **whereis**.
