---
title: "Enable the multiple PHP version selector on DirectAdmin"
description: "Let DirectAdmin users choose their PHP version: set extra PHP releases in CustomBuild 2.0 from the GUI, or in options.conf from the terminal, and rebuild PHP."
date: "2021-10-16T14:33:13+00:00"
categories: ["directadmin"]
image: "/blog/media/2021/10/djSPDa9F9Z.png"
tags: ["PHP"]
---

In DirectAdmin Multi PHP version selector can be enabled either from the GUI or the terminal:

## Enable PHP Selector on Directadmin from the GUI

1. Login into Directadmin and under Extra Feature select **CustomBuild 2.0**

[![](/blog/media/2021/10/LlaEaHbnUK-1024x517.png)](/blog/media/2021/10/LlaEaHbnUK.png)

2. Under **Edit Options** set the desired PHP versions for the selector: php2_mode, php3_mode, php4_mode

[![](/blog/media/2021/10/djSPDa9F9Z-1024x514.png)](/blog/media/2021/10/djSPDa9F9Z.png)

After selecting desired PHP versions click on the UPDATE button in the top-right corner and head over to the **Build Software** tab.

3. Under Build PHP click on the **Build** button and wait for the process to finish:

[![](/blog/media/2021/10/6mJXpakTHY-1024x517.png)](/blog/media/2021/10/6mJXpakTHY.png)

[![](/blog/media/2021/10/chrome_U0dgqZKoJb-1024x517.png)](/blog/media/2021/10/chrome_U0dgqZKoJb.png)

After the PHP build is done the selector will show new versions:

![](/blog/media/2021/10/chrome_NeqcguEvco.png)

## Enable PHP Selector on Directadmin from the terminal

1. SSH to the server

2. Edit the **options.conf** file

```
nano /usr/local/directadmin/custombuild/options.conf
```

3. Set php2_release php3_release php4_release and save file

![](/blog/media/2021/10/conf.jpg)

4. Run PHP Build:

```
cd /usr/local/directadmin/custombuild
./build set_fastest
./build update
./build php n
```
