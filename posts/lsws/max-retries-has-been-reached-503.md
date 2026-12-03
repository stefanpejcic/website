---
title: "LiteSpeed 503: Max retries has been reached"
description: "A shop on cPanel with LiteSpeed returned 503 and logged 'Max retries has been reached'. Restart CageFS, raise suEXEC limits, disable suEXEC or change PHP."
date: "2022-05-02T09:55:00+00:00"
updated: "2022-06-22T06:55:16+00:00"
categories: ["lsws", "cp", "linux", "php"]
image: "/blog/media/2022/04/image-120.png"
tags: ["PHP", "CloudLinux"]
---

![](/blog/media/2022/04/image-123.png)

503 Service Unavailable error on a shop hosted on shared cPanel server, apache error log:

```
tail /usr/local/apache/logs/error_log
```

2022-04-29 11:04:21.728438 [T0] [31.32.33.34:49768-H3:3D8F707E6843B0DF-0#APVH_XXXXXX.com:443] **Max retries has been reached, 503!**
2022-04-29 11:04:21.728438 [NOTICE] [186810] [T0] [31.32.33.34:49768-H3:3D8F707E6843B0DF-0#APVH_XXXXXX.com:443] **oops! 503 Service Unavailable**
2022-04-29 11:04:21.728443 [NOTICE] [186810] [T0] [31.32.33.34:49768-H3:3D8F707E6843B0DF-0#APVH_XXXXXX.com:443] Content len: 0, Request line: ‘GET / HTTP/1.1’
2022-04-29 11:04:21.728448 [INFO] [186810] [T0] [31.32.33.34:49768-H3:3D8F707E6843B0DF-0#APVH_XXXXXX.com:443] abort request…, code: 4
2022-04-29 11:04:21.728499 [INFO] [186810] [T0] [31.32.33.34:49768-H3:3D8F707E6843B0DF-0#APVH_XXXXXX.com:443] File not found [/home/username/public_html/503.shtml]

![](/blog/media/2022/04/image-120-1024x269.png)

In my case, the user is hitting these limits because both [PHP suEXEC Max Conn](https://www.litespeedtech.com/docs/webserver/config/general#phpSuExecMaxConn) and NPROC are set to 100 and user is hitting this number.

So to fix it, there are different options:

1. Restart CageFS
2. Set PHP suEXEC Max Conn limit lower than NPROC limits
3. Disable PHP suEXEC completely
4. Change PHP version or handler to something different than suEXEC

---

## Restart CageFS

If you use Cloudlinux, the first thing to do is to disable CageFS for that user and test if the issue is still present. If not, enable CageFS again and re-test. In 2/3 cases, CageFS is the problem.

![](/blog/media/2022/05/chrome_U37LhyiyQ6.png)

## Change Suexec limits

Since I also use CloudLinux on this server, I also have to take into consideration the [LVE limits](https://cloudlinux.zendesk.com/hc/en-us/articles/115004516985-EP-and-NPROC-limits-a-look-from-inside) and [make sure that Suexec limits in LSWS are lower than EP and NPROC limits defined in Cloudlinux](https://www.litespeedtech.com/support/wiki/doku.php/litespeed_wiki:cloudlinux:cl_lve_vs_lsws_php_suexec_max_conn).

To change Limits, navigate to LiteSpeed WebAdmin Console at SERVER:7080

![](/blog/media/2022/04/image-125.png)

From the terminal set a new user/password by running the script:

```
/usr/local/lsws/admin/misc/admpass.sh
```

![](/blog/media/2022/04/image-124.png)

After logging in the LSWS WebAdmin Console navigate to **Server &gt; General &gt; Using Apache Configuration File** and set *PHP suEXEC Max Conn* to a number lower than NPROC:

![](/blog/media/2022/04/image-121.png)

In my case, NPROC is set to 200, so I will set 45 for suEXEC

![](/blog/media/2022/04/image-122-1024x236.png)

Now just restart LSWS and the website should load as expected.

---

## Disable PHP suEXEC

To disable PHP suEXEC server-wide navigate to **WHM &gt; LiteSpeed &gt; LiteSpeed configuration**

![](/blog/media/2022/04/image-129.png)

Select **PHP suEXEC Quick Configuration**

![](/blog/media/2022/04/image-127.png)

And disable it.

![](/blog/media/2022/04/image-128-1024x354.png)

---

## Change PHP version

From **WHM &gt; MultiPHP Manager &gt; User Domain Settings** find the domain and change the PHP version:

![](/blog/media/2022/04/image-126-1024x700.png)
