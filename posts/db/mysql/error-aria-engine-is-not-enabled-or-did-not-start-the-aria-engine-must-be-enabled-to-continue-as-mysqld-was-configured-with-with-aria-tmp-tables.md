---
title: "[ERROR] Aria engine is not enabled or did not start. The Aria engine must be enabled to continue as mysqld was configured with –with-aria-tmp-tables"
description: "[ERROR] Aria engine is not enabled or did not start. The Aria engine must be enabled to continue as mysqld was configured with --with-aria-tmp-tables"
date: "2022-02-04T14:57:21+00:00"
categories: ["mysql"]
image: "/blog/media/2022/02/MobaXterm_Personal_20.3_yNKz86a65v.png"
---

MariaDB failed to start outputing this error: [ERROR] Aria engine is not enabled or did not start. The Aria engine must be enabled to continue as mysqld was configured with –with-aria-tmp-tables

[![](/blog/media/2022/02/MobaXterm_Personal_20.3_yNKz86a65v-1024x222.png)](/blog/media/2022/02/MobaXterm_Personal_20.3_yNKz86a65v.png)

to fix this move the aria_log_control file:

```
mv /var/lib/mysql/aria_log_control /root/
```

restart mysqd and it should be working.
