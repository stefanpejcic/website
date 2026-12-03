---
title: "Move JetBackup's jetindexd directory to another partition"
description: "On JetBackup below 5.3.0 the jetindexd directory keeps growing with S3 storage. Move it off a full /usr partition safely, step by step, then restart services."
date: "2023-03-30T08:57:04+00:00"
categories: ["cp"]
tags: ["JetBackup", "Backups", "Disk space & inodes"]
image: "/blog/media/2023/03/2023-03-27_09-50_1.png"
---

On Jetbackup &lt; v5.3.0  there is a known bug with WiredTiger that jetindex is based upon, causing the jetindexd directory to grow in size when using S3 storage.

[![](/blog/media/2023/03/2023-03-27_09-50_1.png)](/blog/media/2023/03/2023-03-27_09-50_1.png)

[![](/blog/media/2023/03/2023-03-27_09-50.png)](/blog/media/2023/03/2023-03-27_09-50.png)

If you are running out of space on the /usr partition, temporary workaround for the problem is to move the jetindexd directory to another partition. To do this:

1. Ensure that no restores or backup jobs are currently running.
2. **Remove/disable jetindexd and service monitoring from any monitoring tools that auto-restart stopped services, such as Chkservd in cPanel.**(WHM &gt; Service Configuration &gt; Service Manager)
3. Stop the jetindexd and jetbackup5d services:

```
service jetindexd stop
systemctl disable jetindexd
service jetbackup5d stop
```

4. MOVE the jetindexd directory to the home directory

```
mv /usr/local/jetapps/var/lib/jetindexd /home/jetindexd
```

5. Create the symlink. Verify the symlink exists in the expected path

```
ln -s /home/jetindexd /usr/local/jetapps/var/lib/jetindexd
```

6. Verify for safety before starting services

```
ls -ld /home/jetindexd
ls -al /usr/local/jetapps/var/lib/jetindexd
```

7. Start the jetindexd service.

```
service jetindexd start
systemctl enable jetindexd
service jetindexd status
```

8. Restart JetBackup 5 services

```
service jetbackup5d restart
service jetmongod restart
```
