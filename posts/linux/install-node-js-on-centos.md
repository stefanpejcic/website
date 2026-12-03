---
title: "Install Node.js on CentOS from NodeSource"
description: "Install Node.js on CentOS as root with the NodeSource setup script and yum, follow its prompts for dependencies and verify the version with node -v."
date: "2020-06-03T18:54:00+00:00"
updated: "2021-01-28T18:57:58+00:00"
categories: ["linux"]
tags: ["CentOS", "Node.js"]
image: "/blog/media/2020/11/nodejs.jpeg"
---

To install Node.js on CentOS perform (as root):

```
curl -sL https://rpm.nodesource.com/setup | bash -
yum install -y nodejs
```

It will output each step as it moves along, prompting you to manually install any 3rd party dependencies.

Verify the install with:

```
node -v
```
