---
title: "Run terminal as root user by default in Ubuntu"
description: "Edit the sudoers file with: visudo is a command created with the sole purpose of locking the configuration file for sudo command located at /etc/sudoers…"
date: "2021-12-20T21:59:31+00:00"
categories: ["linux"]
image: "/blog/media/2021/12/default-root-terminal-ubuntu.png"
tags: ["Ubuntu"]
---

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

Save the file and exit, the next thing is to edit the shell command.

Navigate to *Preferences* &gt; *Profile* &gt; *Command* and check the “Run a custom command instead of my shell” then as a custom command set **sudo gnome-terminal**

![](/blog/media/2021/12/image-11.png)

---

That’s it, now every time you open the terminal icon it will start the terminal as root user.
