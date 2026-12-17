---
title: "Open the Ubuntu terminal as root by default"
description: "Open a root terminal on Ubuntu with sudo -i, or make GNOME Terminal open as root every time with a custom command in the profile, with or without a password."
date: "2021-12-20T21:59:31+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux"]
image: "/blog/media/2021/12/default-root-terminal-ubuntu.png"
tags: ["Ubuntu"]
---

To get a root shell in a terminal that is already open, run:

```
sudo -i
```

The prompt changes from `$` to `#`, and `exit` takes you back to your user. To open every new terminal as root, set `sudo -i` as the command of the terminal profile.

## Open the terminal as root every time

In GNOME Terminal go to *Preferences* &gt; *Profile* &gt; *Command*, check “Run a custom command instead of my shell” and as the custom command set:

```
sudo -i
```

![Custom command in the GNOME Terminal profile](/blog/media/2021/12/image-11.png)

On the screenshot I used `sudo gnome-terminal`, but that opens the terminal twice. With `sudo -i` you stay in the same window.

Now every new terminal asks for your password and opens as root. Check it with `whoami`, it should print `root`.

I suggest making a separate profile for this and leaving the default one as it is. As root, one wrong command can delete the system.

## Without a password

**NOTE:** With this setting every program that runs as your user can become root without asking. Use it only on a test computer, never on a server.

Edit the sudoers file with:

```
sudo visudo
```

**visudo** is a command created with the sole purpose of locking the configuration file for **sudo** command located at **/etc/sudoers**

Add to the end of the file:

```
<username> ALL=NOPASSWD: ALL
```

![](/blog/media/2021/12/image-10.png)

Syntax is defined as: **username hosts=(users:groups) commands** so in our case **username ALL= NOPASSWD:ALL** means that the user can run any command anywhere without password.

Save the file and exit. From now on sudo doesn't ask for the password.

To run only one command as root or as somebody else, see [how to run a command as another user](/blog/linux/run-command-as-another-linux-user/).
