---
title: "How To Install Node.js 16 LTS on CentOS"
description: "How To Install Node.js 16 LTS on CentOS"
date: "2023-06-11T14:57:13+00:00"
updated: "2023-05-26T06:17:27+00:00"
categories: ["linux"]
tags: ["CentOS", "Node.js"]
image: "/blog/media/2023/04/firefox_E5uuzlWNaq.png"
---

```
yum -y update
```

```
curl -sL https://rpm.nodesource.com/setup_16.x | bash -
```

```
yum clean all && yum makecache fast
```

```
yum install -y gcc-c++ make
```

```
yum install -y nodejs
```
