---
title: "Purge Varnish Cache from wp-admin in OpenPanel"
description: "OpenPanel has a built-in Varnish module that allows you to enable Varnish Cache with a single click: By default, Varnish caches every GET request on your…"
date: "2026-02-28T00:24:13+00:00"
categories: ["wp", "openpanel"]
tags: ["openpanel", "plugin", "proxy", "varnish", "wordpress"]
image: "/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-00-21-36.png"
---

OpenPanel has a built-in Varnish module that allows you to enable Varnish Cache with a single click:

[![](/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-01-16-02-1024x563.png)](/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-01-16-02.png)

By default, Varnish caches every `GET` request on your website.

To purge cache, you can disable and enable Varnish service from **OpenPanel &gt; Caching &gt; Varnish** or install the **[Proxy Cache Purge](https://wordpress.org/plugins/varnish-http-purge/)** plugin to purge cache directly from wp-admin.

<iframe frameborder="0" height="282" src="https://wordpress.org/plugins/varnish-http-purge/embed/#?secret=E4LSU05OXg#?secret=x6U853z6FB" title="“Proxy Cache Purge” — Plugin Directory" width="500"></iframe>

Install and activate the plugin, then open it’s settings page and under ‘Set Custom IP’ option set: **varnish** then click on ‘Save IP Settings’ button:

![](/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-00-21-36.png)

---

To test if Varnish is working and that cache can be purged from wp-admin, navigate to **Check Caching** page under plugin settings and click on ‘Run Full Cache Test’:

![](/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-00-22-20.png)

If varnish is running, plugin is able to connect to it using the ‘varnish’ setting and can purge cache:

[![](/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-00-22-47-1024x563.png)](/blog/media/2026/02/Снимак-екрана-направљен-дана-2026-02-28-00-22-47.png)
