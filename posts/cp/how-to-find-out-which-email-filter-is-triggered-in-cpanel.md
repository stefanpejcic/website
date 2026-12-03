---
title: "Find out which email filter was triggered in cPanel"
description: "Too many email filters in cPanel? Paste the message source into the Global Email Filters test, or run exim -bf from SSH, to see exactly which filter matches."
date: "2022-07-20T11:24:00+00:00"
updated: "2022-07-30T16:23:17+00:00"
categories: ["cp"]
image: "/blog/media/2022/07/chrome_N0XcJxovNQ.png"
tags: ["Email", "Exim"]
---

When you have 30+ email filters set in cpanel, and you want to know exactly which one was triggered here is how to test:

Step 1. Find the email location.

Inside your Webmail look for the **View Source** or **View Original** option:

![](/blog/media/2022/07/chrome_Fqcn6BPLz1.png)

Or navigate to the files and find the email:

![](/blog/media/2022/07/chrome_xJ6OfTyPaf.png)

Step 2. Test the email from **cPanel &gt; Global Email Filters &gt;  Filter Test**

Copy the message from step 1. and paste it into the box, then click on **Test Filter**.

![](/blog/media/2022/07/chrome_RbxAFAihil.png)

and you will see exactly which filter was triggered:

![](/blog/media/2022/07/chrome_N0XcJxovNQ.png)

Another way to test is from the terminal:

`exim -d-all+filter -bf /etc/vfilters/domain.com </home/username/mail/path/to/mail`
