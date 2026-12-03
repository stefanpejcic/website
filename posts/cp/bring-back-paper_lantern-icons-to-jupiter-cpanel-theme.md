---
title: "Bring back Paper Lantern icons to Jupiter cPanel theme"
description: "Don't like the new icons in cPanel's Jupiter theme? Copy the Paper Lantern icon set over the Jupiter icons with one command and get the old look back."
date: "2023-06-17T10:33:14+00:00"
categories: ["cp"]
image: "/blog/media/2023/06/image-1.png"
---

Jupiter is the name of the new default cPanel theme, and one of the most hated things about the new theme is the new icon style:

![jupiter cpanel theme icons](/blog/media/2023/06/image.png)

*jupiter cpanel theme icons*

To bring back the old icons from the Paper Lantern theme to Jupiter, simply copy the icons

```
cp -r /usr/local/cpanel/base/frontend/paper_lantern/styled/glass/icons /usr/local/cpanel/base/frontedend/jupiter/assets/application_icons
```

And run this script to [regenerate sprite icons](/blog/cp/cpanel-icons-are-missing/):

```
/usr/local/cpanel/bin/sprite_generator
```

Woala, we got color again:

![paper_lantern cpanel theme icons](/blog/media/2023/06/image-1.png)

*paper_lantern cpanel theme icons*

TIP: Because these icons get rewritten when Cpanel updates the Jupiter theme, you can add the above two lines of code to [the cpanel upcp script](https://docs.cpanel.net/whm/scripts/the-upcp-script/) so that even after every updated, the icons get re-added.
