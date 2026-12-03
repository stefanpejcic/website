---
title: "How to rename an existing screen session in Linux?"
description: "To create a named session use: to list all session: to rename an active session use -X sessionname where: rename an existing session in linux"
date: "2021-05-20T19:04:00+00:00"
updated: "2021-05-25T19:15:10+00:00"
categories: ["linux"]
image: "/blog/media/2021/05/rename-session.png"
---

To create a named session use:

```
screen -S testsession
```

to list all session:

```
# screen -ls
There is a screen on:
        19415.something       (Detached)
1 Socket in /var/run/screen/S-root.
```

to rename an active session use **-X sessionname**

```
screen -S 19415.something -X sessionname newname
```

where:

<table><tbody><tr><td>19415.something</td><td>old session name</td></tr><tr><td>newname</td><td>new session name</td></tr></tbody></table>

![](/blog/media/2021/05/rename-session.png)

*rename an existing session in linux*
