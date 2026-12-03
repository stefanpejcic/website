---
title: "I can’t remember the root password!"
description: "When the LILO: prompt appears (or boot: prompt if you inserted a boot disk), enter: or When the bash# prompt appears, enter: This will then prompt you for…"
date: "2005-03-09T10:13:00+00:00"
updated: "2021-01-27T10:14:37+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

When the LILO: prompt appears (or boot: prompt if you inserted a boot disk), enter:

```
linux -s
```

or

```
linux single
```

When the bash# prompt appears, enter:

```
passwd
```

This will then prompt you for a new root password, without asking for the old one.

Press **Ctrl+D**and startup Linux proper – log-in to the root account with your new password!
