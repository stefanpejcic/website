---
title: "Troubleshoot Virtualizor VPS backups"
description: "Find out why Virtualizor backups are missing or failing: check the .inf and .img files and logs in the terminal, and fix the common backup errors."
date: "2022-06-26T10:53:22+00:00"
updated: "2022-10-04T10:40:59+00:00"
categories: ["virtualizor"]
image: "/blog/media/2022/06/vps-log-error.png"
tags: ["Backups", "Logs", "Disk space & inodes"]
---

Virtualizor saves backups for each VPS in two files:

- .inf which contains JSON information about the VPS
- .img file which contains the actual OS image

Because the Virtualizor interface allows you to see backup logs only for the last 50 backups, I recommend using the terminal instead. To check if a backup exists simply navigate to the backup directory and see if there are both .inf and .img files for each hostname.

![](/blog/media/2022/06/mspaint_17tuZWAu5s.png)

So if the backup file is present, that means the backup was successful, but what if there is no backup file?

Then you should check the Virtualizor backup logs for that VPS.Virtualizor backup logs are stored in **/var/virtualizor/log/backup/** and named **ID.log**

![](/blog/media/2022/06/vps-virtualizor-backup-log.png)

So, to check the status of a backup for VPS with the ID **476**, we open the **476.log** file

![](/blog/media/2022/06/vps-log-error.png)

This error indicates that there was a problem generating the backup on the VPS itself, so the next things you should check are:

- network problems between the VPS and backup server that could have caused this issue
- status of the VPS – if it is turned off or has network suspended

Another important thing to note is the time when the file was last edited, because Virtualizor doesn’t record time in these log files.

![](/blog/media/2022/06/vps-log.png)

Here are a few cases that I’ve encountered so far:

---

## .log file says backup was successful but the files are missing

1. Check if the VPS has a backup plan assigned:

![](/blog/media/2022/06/chrome_uXQ4a6JK4y.png)

2. Make sure you are checking on the right backup destination:

![](/blog/media/2022/06/mspaint_uE9o0I7SsN.png)

## no logs and the backup files are missing

Logs for each VPS Backup plan are stored under /var/virtualizor/log/vpsbackups_plan

![](/blog/media/2022/06/MobaXterm_Personal_20.3_9cmlSZvYoF.png)

use less to go over the backup file and check if backups were successful:

![](/blog/media/2022/06/MobaXterm_Personal_20.3_RnW51UvlAX.png)

Starting backup means that it started, and Sleeping that it’s working.. if the backup failed for some reason, the end of the file will contain the error:

![](/blog/media/2022/06/MobaXterm_Personal_20.3_Cy4AXjwDVA.png)

---

## VPS was not added to the backup plan

In the above log file, We checked if the VPS backup plan run and we can grep VPS ID in it. In this example the VPS was not added to the backup plan:

![](/blog/media/2022/06/MobaXterm_Personal_20.3_HBS1EsgRuu.png)

To fix this, add the VPS to the backup plan.

![](/blog/media/2022/06/chrome_lrkADfYPru.png)

---

## ERROR: Unable to create the backup folders on selected backup server(There was an error while creating the backup start directory)

![](/blog/media/2022/10/image.png)

Virtualizor was unable to create the backup directory on the remote server. Check if the user used for transfer has privileges to create new folders on the specified location.

---

## ERROR: Unable to create the temporary backup locations(create_temp_storage() : There is not enough space to create temporary storage.)

![](/blog/media/2022/10/image-1-1024x315.png)

Disk usage was filled on the local node, check logs and monitoring at the time the error was encountered. If the issue persists, contact Virtualizor support.
