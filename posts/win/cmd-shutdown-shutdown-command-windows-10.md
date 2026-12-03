---
title: "Windows shutdown command (CMD): all parameters"
description: "Shut down, restart, hibernate or log off Windows 10 from CMD with the shutdown command, set a timer, abort it, or shut down a remote PC on the network."
date: "2020-10-13T21:47:00+00:00"
updated: "2020-10-06T22:03:18+00:00"
categories: ["win"]
tags: ["Windows"]
image: "/blog/media/2020/10/shutdown-r-w10-a99f7ffce607419d833019b3bd8d23c8.png"
---

I remember watching a “How to create a computer virus” video on youtube maybe a decade ago, where the guy basically made a bat file with a shutdown command and called it a virus!

To a kid like me that was amazing: Being able to shutdown ones computer by running a file on it.

![Blown Away Wow GIF by Aminé](https://media0.giphy.com/media/SACoDGYTvVNhZYNb5a/giphy.gif?cid=ecf05e478h6vp00eliuy9s10m72vyl8a4fut3zb7umscubh0&rid=giphy.gif)

Fast forward 10+ years into the future and I know its a simple command that does exactly what it’s made for: shutdown Windows.

The [CMD SHUTDOWN](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/shutdown) command performs a graceful shutdown of the computer running Windows.

```
shutdown [/i | /l | /s | /r | /a | /p | /h | /e] [/f] [/m \\<computername>] [/t <XXX>] [/d [p|u:]<XX>:<YY> [/c "comment"]]
```

## SHUTDOWN CMD Parameters

- /s – graceful shutdown with a warning
- /r – restart Windows
- /p – force shutdown without a warning
- /F – close all programs and force shutdown
- /t – time interval (seconds)
- /a – abort (if using time interval)
- /L – log off current user
- /H – enter hibernation mode
- /M – shutdown remote PC in the network
- /i – display Remote Shutdown box
- /e – document the reason for shutdown
- /c – comment the reason for the shutdown
