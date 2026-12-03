---
title: "Send a message to users logged in over RDP"
description: "Ask users on a Windows server to log off: send a pop-up message to every RDP session with msg * /server, with a time limit to acknowledge it."
date: "2022-01-22T09:43:00+00:00"
updated: "2022-01-01T09:50:17+00:00"
categories: ["win"]
tags: ["Windows"]
image: "/blog/media/2022/01/msg.png"
---

There are already 2 users logged on a server via remote desktop protocol (RDP) and We want to ask them nicely to logout so that We can join. We will be using a buil-in utility in Windows called [MSG](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/msg). It is a utility to send a message to a user that’s currently logged onto a system.

To send a message to a remote server, from the terminal:

```
msg * /server:SERVER1 /time:30 /v "Could either USER1 or USER4 logout until 1PM? I need access to prepare for the migration next week"
```

<table><tbody><tr><td><strong>*</strong></td><td>send message to all active sessions</td></tr><tr><td><strong>/server</strong></td><td>the name of the server we’re sending message to</td></tr><tr><td><strong>/time:30</strong></td><td>We are giving users 30 sec. to acknowledge the message</td></tr><tr><td><strong>/v</strong></td><td>verbose</td></tr></tbody></table>

The message displayed to users logged into the server:

![](/blog/media/2022/01/msg.png)
