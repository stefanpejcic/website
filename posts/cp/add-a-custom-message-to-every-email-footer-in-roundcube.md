---
title: "Add a custom message ✉️ to every email footer in Roundcube"
description: "Here is how to add a custom message to every outgoing email in Roundcube."
date: "2021-03-04T21:33:10+00:00"
updated: "2021-03-06T08:45:52+00:00"
categories: ["cp"]
tags: ["Roundcube", "Email"]
image: "/blog/media/2021/02/roundcube-html.png"
---

Here is how to add a custom message to every outgoing email in Roundcube:

Edit the config/default.php file:

```
nano /usr/local/cpanel/base/3rdparty/roundcube/config/config.inc.php
```

and add the following to it:

```
$config['generic_message_footer'] = 'message.txt';
$config['generic_message_footer_html'] = 'message.txt';
```

Now in root folder of roundcube, create a file named message.txt with the desired content:

```
-----------------------------
This email was sent from Roundcube cPanel.
```
