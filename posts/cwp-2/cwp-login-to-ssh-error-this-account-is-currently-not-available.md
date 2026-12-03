---
title: "CWP SSH login error: This account is currently not available"
description: "SSH login to a CWP user fails with 'This account is currently not available' because the user has no valid shell. Enable shell access and set one with chsh."
date: "2023-02-27T09:22:31+00:00"
updated: "2023-02-21T09:23:13+00:00"
categories: ["cwp-2"]
tags: ["SSH"]
image: "/blog/media/2023/02/image-16.png"
---

The SSH login error *This account is currently not available* indicates that the user does not have a proper shell set.

![](/blog/media/2023/02/image-16.png)

*SSH error: This account is currently not available*

First, check if your CWP user has access to the terminal:

![](/blog/media/2023/02/image-14-1024x517.png)

*Add SSH access to CWP user*

Then check the /etc/passwd file for the shell

![](/blog/media/2023/02/image-15.png)

*/etc/passwd*

To fix this error **set a shell for the user**. You can do this via “*chsh*” command or by editing */etc/passwd* file.

To list all available shells:

```
chsh --list-shells
```

To set new shell fo the user:

```
chsh -s /bin/bash USERNAME
```
