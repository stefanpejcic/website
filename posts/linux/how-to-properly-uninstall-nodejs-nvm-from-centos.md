---
title: "Completely uninstall Node.js and NVM from CentOS"
description: "Remove Node.js, npm and NVM from CentOS without leftovers: yum remove, delete every node folder and binary, remove the NodeSource repo and clean yum."
date: "2023-05-26T14:53:15+00:00"
updated: "2023-04-21T14:54:56+00:00"
categories: ["linux"]
tags: ["Node.js", "CentOS"]
image: "/blog/media/2023/04/firefox_ebKNbQhG6D.png"
---

```
yum remove nodejs
```

```
rm -rf ~/.nvm ~/.npm ~/.bower /usr/local/bin/npm /usr/local/bin/node* /usr/local/include/node* /usr/local/lib/node* /usr/local/share/man/man1/node* /usr/local/lib/dtrace/node.d ~/.npm ~/.node-gyp /opt/local/bin/node opt/local/include/node /opt/local/lib/node_modules bin/node bin/node-waf include/node lib/node lib/pkgconfig/nodejs.pc share/man/man1/node
```

```
yum remove nodesource-release* nodejs
```

```
yum clean all
```
