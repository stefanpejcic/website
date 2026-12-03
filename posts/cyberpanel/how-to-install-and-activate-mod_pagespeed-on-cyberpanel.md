---
title: "Install and enable mod_pagespeed on CyberPanel (OpenLiteSpeed)"
description: "Add Google's PageSpeed module to OpenLiteSpeed on CyberPanel from the WebAdmin console, enable it and check in the page source that it optimizes the site."
date: "2021-10-02T16:56:37+00:00"
categories: ["cyberpanel", "lsws"]
image: "/blog/media/2021/10/mod_pagespeed.png"
tags: ["LiteSpeed"]
---

The [PageSpeed modules](https://developers.google.com/speed/pagespeed/module) are open-source server modules that optimize your site automatically.  To set up mod_pagespeed on Cyberpanel there are two ways: from the webadmin console, or appending it to the OLS main configuration.

In this guide I will be adding the PageSpeed Module from the WebAdmin Console.

After logging into OpenLiteSpeed WebAdmin Console navigate to **Server Configuration &gt; Modules &gt; Add** – as shown on the screenshot bellow.

[![](/blog/media/2021/10/3tS7dvE7Qt-1024x517.png)](/blog/media/2021/10/3tS7dvE7Qt.png)

*navigate to **Server Configuration &gt; Modules &gt; Add** – as shown on the screenshot bellow.*

Fill in the following information:

<table><tbody><tr><td>Module name</td><td>modpagespeed</td></tr><tr><td>Module Parameters</td><td>pagespeed on<br/>pagespeed FileCachePath /tmp/lshttpd/pagespeed<br/>pagespeed RewriteLevel CoreFilters</td></tr><tr><td>Enable Module</td><td>Yes</td></tr></tbody></table>

as shown on the screenshot below:

[![](/blog/media/2021/10/lv2NK2s6wu-1024x517.png)](/blog/media/2021/10/lv2NK2s6wu.png)

*Fill in the Module information and save it*

After saving the newly created module, navigate to **CyberPanel &gt; LiteSpeed Status** and REBOOT SERVER

[![](/blog/media/2021/10/DYwmhRyPTJ-1024x517.png)](/blog/media/2021/10/DYwmhRyPTJ.png)

*navigate to **CyberPanel &gt; LiteSpeed Status** and REBOOT SERVER*

After saving the new module information and rebooting LSWS, the PageSpeed Module should start optimizing the website right away. To check if it’s working navigate to your website and check the source code (CTRL + U) and look for the pagespeed parameters:

![](/blog/media/2021/10/YDoszbeuQJ.png)![](/blog/media/2021/10/Jmd6owSYB0.png)

*Before and after activating PageSpeed Module on LSWS*
