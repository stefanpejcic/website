---
title: "Install Node.js 19 on CentOS (AWS EC2)"
description: "Install Node.js 19 and npm on a CentOS server on AWS EC2 from the NodeSource repository with yum, then check the installed versions of node and npm."
date: "2023-05-12T14:45:27+00:00"
updated: "2023-04-21T14:46:33+00:00"
categories: ["linux"]
tags: ["CentOS", "Node.js"]
image: "/blog/media/2023/04/firefox_yUthRjN07V.png"
---

```
sudo yum update
```

```
curl –sL https://rpm.nodesource.com/setup_19.x | sudo bash -
```

```
sudo yum install –y nodejs
```

```
node --version
npm --version
```
