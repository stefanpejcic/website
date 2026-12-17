---
title: "Rename an existing screen session on Linux"
description: "Rename a running screen session with screen -S old -X sessionname new, from outside or from inside the session, without stopping what runs in it."
date: "2021-05-20T19:04:00+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["linux"]
image: "/blog/media/2021/05/rename-session.png"
---

To rename a screen session without stopping it, run this from any terminal:

```
screen -S oldname -X sessionname newname
```

Everything inside the session keeps running, only the name changes.

## Rename a screen session from outside

First list the sessions to get the current name:

```
# screen -ls
There is a screen on:
        19415.something       (Detached)
1 Socket in /var/run/screen/S-root.
```

The number is the process ID and the part after the dot is the name. Then rename it:

```
screen -S 19415.something -X sessionname newname
```

- `-S 19415.something` picks the session. The name alone (`something`) is enough if only one session has it.
- `-X` sends a command to that session instead of opening it.
- `sessionname newname` is the command that sets the new name.

![Renaming an existing screen session on Linux](/blog/media/2021/05/rename-session.png)

## Rename the session you are in

If you are attached to the session, press `Ctrl+a`, then `:` and type:

```
sessionname newname
```

Press Enter and the session has the new name.

## Check the new name

```
screen -ls
```

The process ID stays the same, only the name after the dot is different. From now on attach with the new name:

```
screen -r newname
```

## Name a session when you create it

```
screen -S testsession
```

Without `-S` screen makes a name from the terminal and the hostname, which is hard to recognise later when you have several of them.

## Session name and window title

These are two different things. `sessionname` changes what you see in `screen -ls`. To rename one window inside the session, press `Ctrl+a` and then `A` (capital letter).
