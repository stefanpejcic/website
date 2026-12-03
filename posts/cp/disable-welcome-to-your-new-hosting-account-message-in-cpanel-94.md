---
title: "Disable the Welcome panel in cPanel 94 and newer"
description: "cPanel 94 added a Welcome panel to new accounts. Hide it for a user with one uapi NVData command that marks the panel as dismissed, no theme edits needed."
date: "2021-02-12T20:27:01+00:00"
updated: "2021-03-06T08:50:25+00:00"
categories: ["cp"]
image: "/blog/media/2021/02/cpanel-welcome-area.png"
---

Back in December 2020, cPanel introduced [the Welcome panel](https://docs.cpanel.net/cpanel/the-cpanel-interface/the-cpanel-interface/#the-welcome-panel) for new cPanel accounts in the [cPanel version 94](https://cpanel.net/version-94/). This feature by default shows *Creating an email* and *Site Publisher* sections. If you have the Site Publisher option disabled globally in WHM then it will display only the *Creating an email section*.

![](/blog/media/2021/02/welcome-cpanel.png)

*cPanel 94 Welcome section*

To suppress this option for new accounts use the following command:

```
uapi --user=username NVData set names=xmainwelcomedismissed xmainwelcomedismissed=1
```
