---
title: "Make the Statistics section clickable in the cPanel Jupiter theme"
description: "Jupiter is the name of the new default cPanel theme, and one of the annoying things on this new theme is that the Statistics section on the right has no…"
date: "2023-03-03T02:36:52+00:00"
categories: ["cp"]
tags: ["cpanel"]
image: "/blog/media/2023/03/image-1.png"
---

Jupiter is the name of the new default cPanel theme, and one of the annoying things on this new theme is that the Statistics section on the right has no clickable links.

![](/blog/media/2023/03/image.png)

To make the section clickable open the theme file

```
nano /usr/local/cpanel/base/frontend/jupiter/tools/index.tt
```

Find the Statistics section and add the links:

![](/blog/media/2023/03/image-3-1024x143.png)

```
<a ng-if="::app.url" id="lnkstats_{{::app.id}}" class="app-name" href="{{::app.url}}">{{::app.description}}</a>
<span ng-if="::!app.url" id="lblStatsName_{{::app.id}}" class="app-name">{{::app.description}}</span>
```

To also display the percentage bar bellow each section, add:

```
<!-- end limits-wrapper -->
<div class="progress" ng-if="::app.showPercent">
   <div id="progressbar_{{::app.id}}" class="progress-bar" ng-attr-style="width:{{::app.percent}}%"></div>
</div>
```

![](/blog/media/2023/03/image-2-1024x109.png)

The end result:

![](/blog/media/2023/03/image-1.png)
