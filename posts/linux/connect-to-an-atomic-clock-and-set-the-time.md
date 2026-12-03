---
title: "Connect to an atomic clock and set the time 🕒"
description: "Insert this line at the end of /etc/rc.d/rc.local: You can use any Network Time Protocol (NTP) server. For a full list, try…"
date: "2003-01-27T09:38:00+00:00"
updated: "2021-01-27T09:41:06+00:00"
categories: ["linux"]
tags: ["atomic", "clock", "rdate", "time"]
image: "/blog/media/2020/11/linux.jpg"
---

Insert this line at the end of /etc/rc.d/rc.local:

```
rdate -s time.ucla.edu
```

You can use any Network Time Protocol (NTP) server. For a full list, try [http://www.eecis.udel.edu/~mills/ntp/servers.htm](https://web.archive.org/web/20040430173305/http://www.eecis.udel.edu/~mills/ntp/servers.htm). Or search Google for “ntp servers”.

You can also run **rdate -s time.ucla.edu** at the command line anytime to set the system time. Note that you have to run the command as root.
