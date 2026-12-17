---
title: "Find the Plesk version from the command line"
description: "Check which Plesk version a server is running: log in to the server over SSH and run the plesk version command, which prints the installed version."
date: "2019-03-14T17:27:00+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["plesk"]
tags: ["SSH"]
image: "/blog/media/2021/03/plesk.jpg"
---

To find the Plesk version, log in to the server over SSH as root and run:

```
plesk version
```

![Output of the plesk version command](/blog/media/2021/03/plesk-version.png)

The output shows the Plesk version, the operating system and the build date.

## Find the Plesk version without the plesk command

On Linux the version is also written in a file:

```
cat /usr/local/psa/version
```

This is useful when Plesk doesn't start or when you need the version in a script.

## Find the Plesk version in the panel

Log in to Plesk as the administrator. The version is shown on the Home page, in the block with the server information.
