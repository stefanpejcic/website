---
title: "How to check and change runlevels in RHEL"
description: "A runlevel is one of the modes that a Unix-based OS will run on. Each runlevel has a certain number of services stopped or started, giving the user…"
date: "2022-02-18T09:14:00+00:00"
updated: "2022-02-22T12:49:38+00:00"
categories: ["linux"]
image: "/blog/media/2022/01/Wallpaper-Linux-Red-Hat-Ubuntu-2910x1637-wallup-.jpg"
tags: ["CentOS"]
---

A **runlevel** is one of the modes that a Unix-based OS will run on. Each runlevel has a certain number of services stopped or started, giving the user control over the behavior of the machine.

The following runlevels are defined by default under Red Hat Enterprise Linux:

<table><tbody><tr><th>Run Level</th><th>Mode</th></tr><tr><td>0</td><td>Halt</td></tr><tr><td>1</td><td>Single-User Mode</td></tr><tr><td>2</td><td>Multi-User Mode</td></tr><tr><td>3</td><td>Multi-User Mode with Networking</td></tr><tr><td>4</td><td>Undefined</td></tr><tr><td>5</td><td>X11</td></tr><tr><td>6</td><td>Reboot</td></tr></tbody></table>

## RHEL 6

By executing command runlevel in RHEL6. You can find the current run level.

```
runlevel
```

If you want to check change the runlevel permanently . Then need to edit /etc/inittab

```
vi  /etc/inittab
```

Now your runlevel will be permanent.

Be very careful when editing /etc/inittab Simple typos can cause the system to become unbootable.

Want to change runlevel from terminal? Let say if you want to change to runlevel 3

```
init 3
```

---

## RHEL 7 & RHEL 8

By executing command runlevel in RHEL7. You can find the default run level.

```
systemctl get-default
```

In order to change default target:

```
systemctl set-default graphical.target
rm '/etc/systemd/system/default.target'
ln -s'/usr/lib/systemd/system/graphical.target''/etc/systemd/system/default.target
```

Runlevel change in RHEL 7 :

Switch to ‘runlevel 3′ by running

```
systemctl isolate multi-user.target
```

Switch to ‘runlevel 5′ by running

```
systemctl isolate graphical.target
```
