---
title: "⚠️ Error message: conflicting credentials"
description: "After you’ve set up Samba, when you try to connect to your Samba share from a Windows machine, you might get this error: “The credentials supplied…"
date: "2002-02-12T10:08:00+00:00"
updated: "2021-03-06T08:20:22+00:00"
categories: ["win"]
image: "/blog/media/2021/01/windows-10-2018-insider-wallpaper.jpg"
---

After you’ve set up Samba, when you try to connect to your Samba share from a Windows machine, you might get this error: “The credentials supplied conflict with an existing set of credentials.”

Ths occurs because you’ve already connected to a share from that Windows machine. To fix the problem, do the following on the Windows computer:

1. Open the command prompt.
2. Type **net use** to see what connections exist currently to other shares on other machines.
3. Type **net use \computernamesharename /delete** for each share in order to remove it.

You should now be able to connect to the Samba share.
