---
title: "Auto-delete File Manager trash in cPanel"
description: "cPanel keeps files in the File Manager trash forever by default. Set Tweak Settings in WHM to purge trash older than N days for all users, or run it manually."
date: "2021-06-13T16:49:29+00:00"
categories: ["cp"]
tags: ["WHM", "Disk space & inodes"]
image: "/blog/media/2021/06/delete-trash-cpanel.png"
---

By default in WHM this setting is set to “Disabled” which means that the content in .trash folder is kept indefinitely. To auto-delete content from the .trash folder for all cPanel users simply do the following:

**Step 1.** login to WHM and go to **Tweak Settings**  (*WHM &gt;&gt; Home &gt;&gt; Server Configuration &gt;&gt; Tweak Settings*)

**Step 2.** select  “**Age, in days, of content to purge from users’ File Manager Trash** ” and select the number of days (i.e., 30)

![](/blog/media/2021/06/delete-trash-1024x87.png)

**Step 3.** Scroll down to the bottom of the page and click on “**Save**“.

That’s it, now this script will run and auto delete content from users’ .trash folder each night. You can also trigger the script manually when needed:

```
/urs/local/cpanel/bin/empty_user_trash
```
