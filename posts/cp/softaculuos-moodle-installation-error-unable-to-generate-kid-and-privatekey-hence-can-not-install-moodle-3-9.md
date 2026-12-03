---
title: "Softaculous Moodle error: Unable to generate kid and privatekey"
description: "Installing Moodle with Softaculous failed with 'Unable to generate kid and privatekey'. A .htaccess file blocked Softaculous' temp file; rename it and retry."
date: "2022-03-26T09:18:00+00:00"
updated: "2022-08-12T14:36:49+00:00"
categories: ["cp", "moodle"]
image: "/blog/media/2022/03/image-8.png"
tags: ["Softaculous", ".htaccess"]
---

When installing Moodle 3.5 via Softaculous auto installer the following error is displayed: *Unable to generate kid and privatekey, hence can not install Moodle 3.9*

![](/blog/media/2022/03/image-8-1024x453.png)

The problem isn’t with Moodle, but with the Softaculous application. Softaculous creates a temporary file in your installation folder and then uses curl call to access that file and generate the cookie key needed for autologin.. Softaculous failed to create keys in this scenario, most likely because of an issue with the .htaccess file in the installation or parent directory.

- [Installing and upgrading help Unable to generate kid and privatekey](https://moodle.org/mod/forum/discuss.php?d=391890)
- [When trying to install Moodle 3.7.2 I get the error message “Unable to generate kid and privatekey, hence cannont install Moodle 3.7”](https://www.inmotionhosting.com/support/questions/en/communities/1/topics/1214-when-trying-to-install-moodle-372-i-get-the-error-message-unable-to-generate-kid-and-privatekey)

To fix this, simply open File Manager and navigate to the destination directory then rename the .htaccess file.

![](/blog/media/2022/03/image-10.png)

or from the terminal:

```
cd /home/USER/public_html/
mv .htaccess .htaccessOLD
```

Then go back to Softaculous and run the installation process again.

![](/blog/media/2022/03/image-9.png)

If you are still having problems, open a support ticket to Softaculous here: <https://softaculous.deskuss.com/open.php>
