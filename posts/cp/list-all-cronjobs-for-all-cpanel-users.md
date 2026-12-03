---
title: "List all cron jobs for all cPanel users"
description: "Print the cron jobs of every user on a cPanel server with one loop over crontab or by reading /var/spool/cron, and check a single user's crontab."
date: "2022-03-01T13:58:00+00:00"
updated: "2022-09-22T13:01:08+00:00"
categories: ["cp", "linux"]
image: "/blog/media/2022/01/image-27.png"
tags: ["Cron jobs"]
---

To list all cronjobs for all users on a cPanel server use the following command

```
for user in $(cut -f1 -d: /etc/passwd); do crontab -u $user -l; done
```

![](/blog/media/2022/01/image-27.png)

or:

```
cat /var/spool/cron/*
```

---

To list cronjobs for a single user, navigate to /var/spool and view the user file:

```
cd /var/spool/cron/
cat USERNAME
```

For example, if the username is nupsn:

![](/blog/media/2022/01/image-25.png)

---

Or, use the command crontab -l -u USERNAME

```
crontab -l -u root
```

![](/blog/media/2022/01/image-26.png)
