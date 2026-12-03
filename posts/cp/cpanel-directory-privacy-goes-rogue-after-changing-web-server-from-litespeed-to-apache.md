---
title: "cPanel Directory Privacy goes rogue after changing web server from LiteSpeed to Apache"
description: "At one point cPanel user has password-protected the public_html folder using the cPanel Directory Privacy option. Then He removed it at one time, however…"
date: "2022-06-01T09:36:00+00:00"
updated: "2022-05-05T09:43:29+00:00"
categories: ["cp", "apache"]
image: "/blog/media/2022/05/image-6.png"
tags: ["Apache", "LiteSpeed"]
---

At one point cPanel user has password-protected the public_html folder using the [cPanel Directory Privacy](https://docs.cpanel.net/cpanel/files/directory-privacy/) option. Then He removed it at one time, however, cPanel didn’t rebuild the cache files for some reason inside userdata folder: /var/cpanel/userdata/$USERNAME

![](/blog/media/2022/05/image-5.png)

so when the webserver was switched from LiteSpeed to Apache, files were password protected again:

![](/blog/media/2022/05/image-6-1024x557.png)

I removed the password protection from **cPanel &gt; Directory Privacy** for the public_html folder

![](/blog/media/2022/05/image-8.png)

but the directory is still protected:

![](/blog/media/2022/05/image-7.png)

Restarted Apache webserver with the command:

```
service httpd restart
```

After checking files in the userdata folder I noticed that they weren’t updated even after restarting apache:

```
ll /var/cpanel/userdata/$USERNAME
```

So I used the following sripts to regenerate userdata cache and rebuild apache conf files:

```
/scripts/updateuserdatacache
/scripts/rebuildhttpdconf
service httpd restart
```

The website was then made available again.
