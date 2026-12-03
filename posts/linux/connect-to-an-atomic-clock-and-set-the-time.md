---
title: "Set the Linux clock from an atomic clock with rdate"
description: "Sync the Linux system time with an atomic clock by running rdate against an NTP server, by hand or at every boot from rc.local, as root."
date: "2021-01-27T09:41:06+00:00"
updated: "2021-01-27T09:41:06+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

Insert this line at the end of /etc/rc.d/rc.local:

```
rdate -s time.ucla.edu
```

You can use any Network Time Protocol (NTP) server. For a full list, try [http://www.eecis.udel.edu/~mills/ntp/servers.htm](https://web.archive.org/web/20040430173305/http://www.eecis.udel.edu/~mills/ntp/servers.htm). Or search Google for “ntp servers”.

You can also run **rdate -s time.ucla.edu** at the command line anytime to set the system time. Note that you have to run the command as root.
