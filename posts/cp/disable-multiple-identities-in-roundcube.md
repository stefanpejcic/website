---
title: "Disable multiple identities in Roundcube"
description: "Stop Roundcube users from adding identities or changing their From address by setting identities_level in the Roundcube config, with every level explained."
date: "2020-04-04T21:24:00+00:00"
updated: "2021-03-06T07:52:32+00:00"
categories: ["cp"]
tags: ["Roundcube", "Email"]
image: "/blog/media/2021/02/roundcube-html.png"
---

To disable multiple identities in Roundcube you need to edit the following file: *config/main.inc.php*

and in it locate this section:

```
// Set identities access level:
// 0 - many identities with possibility to edit all params
// 1 - many identities with possibility to edit all params but not email address
// 2 - one identity with possibility to edit all params
// 3 - one identity with possibility to edit all params but not email address
$rcmail_config['identities_level'] = 3;
```

Setting the value of identities_level to 3 disables users to change the *from* email address.
