---
title: "Create a custom 404 error page for static sites with Caddy"
description: "Serve your own 404 page for a static site on Caddy 2 with the handle_errors directive and a rewrite to a custom template, with the full Caddyfile example."
date: "2022-08-08T08:26:00+00:00"
updated: "2022-08-02T08:31:13+00:00"
categories: ["caddy"]
image: "/blog/media/2022/08/MobaXterm_Personal_20.3_1w7YtBj5mL.png"
---

If you are using [Caddy 2](https://caddyserver.com/v2) web server, the *handle_errors* directive allows creating a new rule for serving a custom page on a 404 error.

In this example I have created a custom 404 template in a file named **404.php** and the following directive is set:

```
administrator.pejcic.rs {
    root * /var/www/html/administrator.pejcic.rs/public
    file_server

    handle_errors {
        @404 {
            expression {http.error.status_code} == 404
        }
        rewrite @404 /404.php
        file_server
    }
}
```
