---
title: "Forgot the root password? Reset it from LILO single user mode"
description: "Reset a forgotten root password on older Linux systems: boot with linux single at the LILO prompt, run passwd and continue booting with Ctrl+D."
date: "2021-01-27T10:14:37+00:00"
updated: "2021-01-27T10:14:37+00:00"
categories: ["linux"]
tags: ["Security"]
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
