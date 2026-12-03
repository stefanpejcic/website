---
title: "Switch from Windows to Ubuntu – complete customization guide"
description: "So, the first thing that I did after setting up ubuntu 21.04 is to configure it to match my habits, and here are a few tools and software that I've used to do…"
date: "2021-12-22T20:15:24+00:00"
categories: ["linux"]
image: "/blog/media/2021/12/6565985.png"
tags: ["Ubuntu", "Windows", "SSH"]
---

I’ve been thinking about switching from Windows 10 to Linux for a while, and I finally did it a few days ago. I had some difficulties switching from Windows because most of the features that Windows have We take for granted and Linux ubuntu 21.04 doesn’t have them by default. I’m used to the following Windows software and features and just need to figure out how to get them on Ubuntu:

- [MobaXterm](https://mobaxterm.mobatek.net/) because it runs bith SFTP and SSH at the same time
- [ShareX](https://getsharex.com/) with the ability to take a screenshot and then both copy it to clipboard, and upload it to Imgur.
- Built-in Windows features: [virtual desktops](https://www.cnet.com/tech/services-and-software/virtual-desktops-how-to-use-multiple-desktops-in-windows-10/), different wallpapers on each monitor, [clipboard manager](https://support.microsoft.com/en-us/windows/clipboard-in-windows-c436501e-985d-1c8d-97ea-fe46ddf338c6) and [language switch](https://kb.wisc.edu/helpdesk/page.php?id=27310) shortcut.

So, the first thing that I did after setting up Ubuntu 21.04 is to configure it to match my habits, and here are a few tools and software that I’ve used to do just that.

## Enable ‘Minimize on Click’ on Ubuntu

The first thing that was missing is the click to minimize feature of Windows, so that when you click on an icon in the taskbar, the windows minimize.

![Image source: https://fostips.com/enable-click-to-minimize-ubuntu/](/blog/media/2021/12/click-minimize-impish.gif)

*Image credits: [FOSTips](https://fostips.com/enable-click-to-minimize-ubuntu/)*

To set this Windows-like feature run the following command:

```
gsettings set org.gnome.shell.extensions.dash-to-dock click-action 'minimize'
```

Or the even better option to minimize/maximize if only one window is open, but if there are multiple windows open then show preview:

```
gsettings set org.gnome.shell.extensions.dash-to-dock click-action 'minimize-or-previews'
```

---

## Set different wallpaper for each screen in Ubuntu 21.04

This is probably the problem that took me the most time to fix. I’ve used to work on two screens in Windows, and when I switched to Linux it was annoying that I can’t set different wallpapers to each monitor.

The obvious solution was the most recommended software for this purpose: [HydraPaper](https://flathub.org/apps/details/org.gabmus.hydrapaper)

```
flatpak install flathub org.gabmus.hydrapaper
flatpak run org.gabmus.hydrapaper
```

But I’ve encountered multiple issues running it in ubuntu 21.04: GUI is not opening, the terminal tool is not working, GUI doesn’t show any wallpapers available, etc.

![](/blog/media/2021/12/image-13.png)

But in the end, after reading the fucking manual I finally managed to get it working.

![](/blog/media/2021/12/readthemanualmeme.jpg)

*facepalm*

---

## CopyQ – Clipboard manager alternative to Sharex

[![](/blog/media/2021/12/image-5.png)](https://hluk.github.io/CopyQ/)

CopyQ is an advanced clipboard manager with editing and scripting features that is similar to the Sharex Windows tool.

```
sudo add-apt-repository ppa:hluk/copyq
sudo apt install copyq
```

Then run it with “copyq” command or click the CopyQ icon

![](/blog/media/2021/12/image-6.png)

---

## Flameshot – screenshot creation tool (ShareX alternative for Linux)

[![](/blog/media/2021/12/image-4-1024x624.png)](https://flameshot.org/)

Flameshot offers basically the same features on Linux as Sharex does to Windows users, but the one feature that I think is missing is the built-in replacement of the PrtScr shortcut.

So that when you press the PrtSCR button it will open the Flameshot tool, so after installing the Flameshot Screenshot Tool in Ubuntu We are going to assign this shortcut to it.

First, install Flameshot:

```
sudo apt install flameshot
```

Then from the terminal run the following command to release the `PrtScr` binding:

```
gsettings set org.gnome.settings-daemon.plugins.media-keys screenshot '[]'
```

under *Settings* -&gt; *Devices* -&gt; *Keyboard*  scroll to the end and Press **+** to create custom shortcut.

Enter name: “*flameshot*“, command: `/usr/bin/flameshot gui` and set shortcut to `PrtScr` (print).

![](/blog/media/2021/12/image-3.png)

That is it. Next time you push `PrtScr` flameshot will be launched.

![](/blog/media/2021/12/flameshot-demo.gif)

---

## Right click to paste in terminal

Typical Windows user 😀 -just use middle mouse click instead.

---

## Save SSH session in Linux

I mentioned earlier that I like the MobXtrem program for Windows since it allows me to utilize both SFTP and SSH at the same time, but another excellent feature is that the free version allows you to save up to 20 sessions.

On Linux, it’s even easier to save SSH session logins:

Create a file ~/.ssh/config and in it set the following:

```
HOST <yourHost>
    HostName <IP or domain name>
    Port <port if not using the default 22>
    User <username>
    IdentityFile <path to an private keyfile (if using privatekey for authentification)>
```

![](/blog/media/2021/12/image-7.png)

*So in the future, I can just run “ssh vps” and it will connect to my server.*

---

Those are the basic tweaks I did when switching from Windows to Ubuntu. But again, I switched from Ubuntu to ZorinOS in approximately 12 hours, so I had to do everything all over again. 😀
