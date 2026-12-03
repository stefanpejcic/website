---
title: "How to install Node 19 in AWS CentOS ?"
description: "How to install Node 19 in AWS CentOS ?"
date: "2023-05-12T14:45:27+00:00"
updated: "2023-04-21T14:46:33+00:00"
categories: ["linux"]
tags: ["node", "nodejs"]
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
