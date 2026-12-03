---
title: "Spade Mini Shell: a PHP web shell found on WordPress"
description: "Analysis of Spade Mini Shell, a PHP web shell hidden as wp-blogs.php in a WordPress site: what it does and why a file name like that should raise alarms."
date: "2021-02-11T19:02:05+00:00"
updated: "2021-03-06T08:50:56+00:00"
categories: ["linux", "cp"]
tags: ["WordPress", "Malware", "PHP"]
image: "/blog/media/2021/02/SPADE-SHELL.png"
---

During a regular anaysis of a WordPress website for a new user I’ve noticed a file named [wp-blogs.php](https://github.com/stefanpejcic/wordpress-malware/blob/master/11.02.2021/wp-blogs.php) in the public_html folder.

As an experienced WordPress user, the name itself drew attention, as I do not recall ever seeing a file called wp-blogs.php in WordPress core.

After opening the file it’s obvious that it is NOT part of WordPress CMS.

[![](/blog/media/2021/02/shell-code.png)](https://raw.githubusercontent.com/stefanpejcic/wordpress-malware/master/11.02.2021/wp-blogs.php)

*Source code of the Spade Mini Shell*

Same as the [LeafMailer PHP Script](/blog/cp/leafmailer-php-mailer-script/) or the [WSO Shell](/blog/linux/wso-2-6-shell/) – this script is NOT detected by ConfigServer eXploit Scanner (cxs) but [Imunify360](https://www.imunify360.com/) DOES detect it!

The script itself doesn’t even deserve to be called *a web shell* as it provides no option to execute any arbitrary commands.

It provides a pretty basic file manager and some server information, but that’s pretty much it.

![](/blog/media/2021/02/SPADE-SHELL-1024x520.png)

*File manager of the Spade Mini Shell*

A notable feature is the Kill Me link which tries to remove the script itself and prints a message *Sayonara Suckers!*

File editor is also spartan:

![](/blog/media/2021/02/FILE-EDITOR-1024x520.png)

*File Editor from the Spade Mini Shell*

System information page gives a lot of usefull information:

![](/blog/media/2021/02/SYSTEM-INFO-1024x516.png)

*System information from Spade Mini Shell*

A lot of links in the code are loaded from the now-expired domain name xbox.nu which at the time when this script was uploaded looked like this:

[![](/blog/media/2021/02/xbox.nu_-1024x515.png)](https://web.archive.org/web/20170921164300/http://xbox.nu/)

*Screenshot of the xbox.nu website on 18.07.02017 from the WebArchive*
