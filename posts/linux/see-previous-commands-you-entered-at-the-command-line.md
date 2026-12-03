---
title: "See and rerun previous commands with bash history"
description: "Find commands you ran before: the up arrow, !! to repeat the last command, !cp to rerun by name, and history with grep to search your bash history."
date: "2021-03-06T08:19:39+00:00"
updated: "2021-03-06T08:19:39+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2020/11/linux.jpg"
---

To see and choose previous commands, use the **up arrow**. Up to 500 of your last commands are stored in **.bash_history**(note the period before the file name).

To automatically run the previous command, use this:

```
!!
```

To run a command that you ran a while ago, use **!&lt;command&gt;**, like this:

```
!cp
```

To see the list of commands in .bash_history, use:

```
history
```

To see a specific number of commands from history, use **history &lt;number&gt;**, like this:

```
history 50
```

You can also use grep with history to find a specific command, like this:

```
history | grep m
```

This causes the entire history list to be sent to grep, which then prints to the screen only those commands that begin with m.
