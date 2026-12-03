---
title: "CWP login keeps redirecting back to the login page"
description: "CentOS Web Panel accepted the login but kept returning to the login page. A full disk and an nginx PID error in cwpsrv were the cause; here is the fix."
date: "2022-04-07T09:19:00+00:00"
updated: "2022-04-08T09:32:12+00:00"
categories: ["cwp"]
image: "/blog/media/2022/04/chrome_CbDAYeao73.png"
tags: ["Disk space & inodes", "Nginx"]
---

A strange problem with the CentOS Web panel was caused by 100% disk usage. The user gets redirected to the login page despite the fact that the login was successful.

![](/blog/media/2022/04/image-69.png)

According to cwpsrv status the error is: **Failed to parse PID from file /usr/local/cwpsrv/var/run/nginx.pid: Invalid argument**

![](/blog/media/2022/04/image-70.png)

Again, this is odd because just Apache is installed… However, I googled the error and found that it is a known issue with nginx on Ubuntu: <https://bugs.launchpad.net/ubuntu/+source/nginx/+bug/1581864>

But, in my case the disk usage was full since the user had enabled local backups:

![](/blog/media/2022/04/image-71.png)

So, I first removed all files in the /backups directory and restarted cwpsrv.

```
rm -rf /bvackup/* && sh /scripts/restart_cwpsrv
```

Since this still gave the same error: **Failed to parse PID from file /usr/local/cwpsrv/var/run/nginx.pid: Invalid argument** I followed this workaround for above mentioned bug on nginx:

```
mkdir /etc/systemd/system/nginx.service.d
printf "[Service]\nExecStartPost=/bin/sleep 0.1\n" > /etc/systemd/system/nginx.service.d/override.conf
systemctl daemon-reload
systemctl restart cwpsrv
```

After which I was able to log into the CWP admin account and disable backups.

![](/blog/media/2022/04/image-72.png)
