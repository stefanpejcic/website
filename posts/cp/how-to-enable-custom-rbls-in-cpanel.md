---
title: "Enable custom RBLs in cPanel's Exim"
description: "Add DNS blocklists other than Spamhaus and SpamCop to Exim on cPanel: open Exim Configuration Manager's RBLs tab, add a custom RBL and enable it."
date: "2015-09-19T06:27:00+00:00"
updated: "2022-08-12T10:28:17+00:00"
categories: ["cp"]
tags: ["Spam", "Exim", "Email"]
image: "/blog/media/2022/08/image-26.png"
---

By default, WHM gives you the option of using Spamhaus and/or Spamcop for added SPAM protection for incoming email. If you have additional DNSBL’s (DNS-based RBL’s) that you want Exim to check email against, you can easily enable them if you’re running cPanel 11.28 or higher.

First, go to **WHM &gt; Exim Configuration Editor**, and click the **RBLs tab**.

[![](/blog/media/2022/08/image-26-1024x517.png)](/blog/media/2022/08/image-26.png)

Click **Manage Custom RBLs**, and you’ll see a list of any existing RBL’s that have already been enabled.

[![](/blog/media/2022/08/image-27-1024x517.png)](/blog/media/2022/08/image-27.png)

Under Add a new RBL, enter the information for the RBL you would like to add:

<table><tbody><tr><td>RBL Name</td><td>the name of the RBL, used only for reference</td></tr><tr><td>RBL Info URL</td><td>the url that shows up in bounce messages for blocked email, telling the sender where a lookup can be done to verify or remove a listed IP</td></tr><tr><td>DNS list</td><td>The hostname of the DNSBL</td></tr></tbody></table>

[![](/blog/media/2022/08/chrome_QmPhunE2VS-1024x517.gif)](/blog/media/2022/08/chrome_QmPhunE2VS.gif)

Examples:

![](/blog/media/2022/08/image-28.png)
