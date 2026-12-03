---
title: "LiteSpeed ModSecurity error: unknown server variable MULTIPART_STRICT_ERROR"
seo_title: "Fix ModSecurity MULTIPART_STRICT_ERROR on LiteSpeed"
description: "After switching to LiteSpeed, WordPress uploads were owned by nobody and the log showed MULTIPART_STRICT_ERROR. The fix was LiteSpeed's suEXEC setting."
date: "2021-02-19T20:30:53+00:00"
updated: "2021-03-06T08:49:27+00:00"
categories: ["cp", "linux"]
tags: ["ModSecurity", "LiteSpeed", "File permissions"]
image: "/blog/media/2021/02/suexec.png"
---

After installing LiteSpeed in our server, new uploads in WordPress websites (wp-content/uploads directory) are showing “nobody” permissions.

If switched back to Apache, uploads work fine and are uploaded under the correct user.

Error log when uploading files:

```
2020-12-21 05:25:24.815 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:28:06.123 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:34:12.019 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:35:02.188 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:40:07.987 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:42:46.542 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:45:08.357 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:47:41.341 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 05:52:12.195 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
2020-12-21 06:00:00.886 ERROR [ModSecurity] unknown server variable while parsing: MULTIPART_STRICT_ERROR
```

To fix this head over to WHM » Plugins » LiteSpeed Web Server Plugin » LiteSpeed Configuration » PHP suEXEC Quick Configuration

![](/blog/media/2021/02/1-1024x484.png)

*LiteSpeed Web Server cPanel plugin*

**NOTE:** On older versions of cPanel & LiteSpeed this setting is located under: Server » General »  PHP suEXEC

![](/blog/media/2021/02/2-1024x708.png)

*LiteSpeed Web Server configuration settings*

Change the Enable PHP suEXEC option to YES and update the settings.

![](/blog/media/2021/02/3-1024x423.png)

*PHP suEXEC option in LiteSpeed Web Server cPanel plugin*

The Enable PHP suEXEC option in the LiteSpeed Web Server plugin specifies whether to run PHP scripts in suEXEC mode when User and Group are specified for a virtual host.

- When set to yes, PHP scripts will be executed under the user (and group unless Force GID is set) specified.
- When set to User Home Directory Only, scripts outside a user’s home directory will run as the global user/group that the webserver runs as.
