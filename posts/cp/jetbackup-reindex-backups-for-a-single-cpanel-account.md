---
title: "JetBackup 5: reindex backups for a single cPanel account"
description: "Reindex the backups of one cPanel account on a JetBackup 5 destination instead of the whole destination, with one jetbackup5api reindexDestination command."
date: "2023-04-16T14:38:43+00:00"
updated: "2023-03-30T14:46:23+00:00"
categories: ["cp", "linux"]
image: "/blog/media/2023/03/2023-03-30_16-45.png"
tags: ["Backups", "JetBackup"]
---

Here is a simple one-liner to reindex backups from the destination just for a single cpanel account:

```
jetbackup5api -F reindexDestination -D "_id={DESTINATIONID}&account_username={USERNAME}"
```

![](/blog/media/2023/03/2023-03-30_16-45.png)

Source: [Jetbackup5 API](https://docs.jetbackup.com/v5.2/api/Destinations/destinations.html#reindexdestinationapi)
