---
title: "Find Windows hosts and shares from Linux: nbtscan, nmblookup, smbclient"
description: "Three Linux commands for Windows networks: nbtscan and nmblookup to resolve NetBIOS names, and smbclient -L to list the shares a Windows host offers."
date: "2020-02-29T20:01:00+00:00"
updated: "2021-02-14T20:03:34+00:00"
categories: ["win"]
tags: ["Windows", "Networking"]
image: "/blog/media/2021/01/windows-10-2018-insider-wallpaper.jpg"
---

- nbtscan ip_addr: bios network name resolution.
- nmblookup -A ip_addr: bios network name resolution.
- smbclient -L ip_addr / hostname: show remote actions of a host in windows.
