---
title: "cPanel icons missing after an update: fix"
description: "Some icons disappeared from cPanel after an update. How to check the icon sprite file in the browser inspector and rebuild the sprites so the icons return."
date: "2023-04-11T15:48:21+00:00"
updated: "2023-05-23T10:03:41+00:00"
categories: ["cp"]
image: "/blog/media/2023/04/2023-04-10_17-43.png"
---

After a recent cPanel update, some cPanel icons are missing:

![](/blog/media/2023/04/2023-04-10_17-43.png)

*cPanel Icons are missing!*

To troubleshoot the issue right click on one of the missing icons and click on “Inspect Element”

![](/blog/media/2023/04/2023-04-10_17-44.png)

in cpanel, all icons are merged into one single file icon_spritemap.png and you can click on the image link to view if cpanel icons are missing from this file.

I’ve compared the icon_spritemap.png file from two cpanel servers, and on this one where icons are missing, they are not located in the icon_spritemap.png file:

![](/blog/media/2023/04/icon_spritemap.png)

*All cPanel icons*

![](/blog/media/2023/04/icon_spritemap-2.png)

*cPanel icons are missing*

To regenerate this file, run:

```
 /usr/local/cpanel/bin/rebuild_sprites -force -verbose
```

The “/usr/local/cpanel/bin/rebuild_sprites” command is utilized to rebuild the cPanel interface’s sprite map (essentially refreshes the icons in the cPanel interface).

And for Jupiter theme:

```
/usr/local/cpanel/bin/sprite_generator
```

If you add icons or components to the theme directory manually, the contents may not appear in the cPanel interface unless you run the sprite_generator.
