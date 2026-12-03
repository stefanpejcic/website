---
title: "Find outdated WordPress installs on a server"
description: "Find every WordPress installation on a server that isn't running the latest version with one locate and grep command over wp-includes/version.php."
date: "2021-04-01T18:50:47+00:00"
updated: "2021-04-04T19:00:32+00:00"
categories: ["wp"]
tags: ["Security"]
image: "/blog/media/2020/09/wordpress-background-web-design-scaled.jpg"
---

This one-liner will help to find all WordPress installations running a specific version, where the current latest is 5.6

```
locate wp-includes/version.php | xargs grep "wp_version = " | grep -v " = '5-6'"
```

A more efficient shell script that will scan and create a list of all WordPress installations along with their version number can be found [here](https://www.assistanz.com/wordpress-outdated-installation-finder/).
