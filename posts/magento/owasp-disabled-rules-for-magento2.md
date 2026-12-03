---
title: "OWASP ModSecurity rules to disable for Magento 2 admin"
description: "The OWASP ModSecurity rule IDs that break the Magento 2 admin, ready to paste as SecRuleRemoveById lines, and where to disable them on CentOS Web Panel."
date: "2023-02-22T12:56:32+00:00"
categories: ["magento"]
image: "/blog/media/2023/02/image-17.png"
tags: ["ModSecurity"]
---

Here is a list of all OWASP rules that should be disabled for the MAgento2 admin to work properly:

```
SecRuleRemoveById 981248
SecRuleRemoveById 973336
SecRuleRemoveById 958051
SecRuleRemoveById 958039
SecRuleRemoveById 973302
SecRuleRemoveById 973306
SecRuleRemoveById 973331
SecRuleRemoveById 973315
SecRuleRemoveById 973330
SecRuleRemoveById 973335
SecRuleRemoveById 973334
SecRuleRemoveById 973344
SecRuleRemoveById 973316
```

To disable the rules on CWP edit the file */usr/local/apache/modsecurity-owasp-old/global_disabled_rules.conf* or from Admin &gt; ModSecurity

[![](/blog/media/2023/02/image-17-1024x517.png)](/blog/media/2023/02/image-17.png)

*CWP disable ModSecurity rules*
