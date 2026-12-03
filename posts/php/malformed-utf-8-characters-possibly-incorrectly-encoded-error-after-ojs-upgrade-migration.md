---
title: "Malformed UTF-8 characters, possibly incorrectly encoded error after OJS upgrade/migration"
description: "Recently I was dealing with migration of Open Journal Systems (OJS) website that wasn’t upgraded for 14 years but they decided that now is the time to do…"
date: "2021-10-18T19:31:00+00:00"
updated: "2021-10-22T06:56:54+00:00"
categories: ["php"]
tags: ["ojs"]
image: "/blog/media/2021/10/xy3zFZd.png"
---

Recently I was dealing with migration of [Open Journal Systems](https://pkp.sfu.ca/ojs/) (OJS) website that wasn’t upgraded for 14 years but they decided that now is the time to do it.

After the migration, the front-end was working smoothly, but on the backend when accessing the Submissions page the following error occurred:

![](/blog/media/2021/10/08VuGPA-1024x728.png)

And by inspecting the page I noticed the following JSON file was returning 500 error:

```
/index.php/eap/api/v1/_submissions?status=l&searchPhrase=&count=20&offset=0&_=1634820665911
```

[![](/blog/media/2021/10/xy3zFZd-1024x519.png)](/blog/media/2021/10/xy3zFZd.png)

So when opening the link directly the following error message was shown:

![](/blog/media/2021/10/yjU3Ri2yrD.png)

*Slim Application Error*

When checking the error log at the same time the following error message stood out:

[![](/blog/media/2021/10/NPvjtws-1024x656.png)](/blog/media/2021/10/NPvjtws.png)

*Malformed UTF-8 characters, possibly incorrectly encoded*

This explains why the JSON file was inaccessible, OJS failed to encode it, as it will turn out, this issue is related to the database characterset configuration which was different on the new server.

As Alec Smecher from the Public Knowledge Project Team stated [on the forums](https://forum.pkp.sfu.ca/t/ojs-dontt-display-character-set-in-utf-8/1777/18), these defaults were written before the UTF-8 adoption was well established, and the problem is solved in newer versions of OJS.

![](/blog/media/2021/10/xhy38Xl.png)

To set the characterset, edit the config.inc.php file and change these to the following:

- client_charset = utf-8
- connection_charset = utf8
- database_charset = utf8
