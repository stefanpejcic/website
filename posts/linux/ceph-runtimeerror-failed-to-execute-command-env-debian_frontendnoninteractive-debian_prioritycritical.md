---
title: "ceph-deploy RuntimeError: Failed to execute command env DEBIAN_FRONTEND"
seo_title: "Fix ceph-deploy 'Failed to execute command' on Ubuntu"
description: "ceph-deploy failed with 'RuntimeError: Failed to execute command: env DEBIAN_FRONTEND=noninteractive' because apt couldn't fetch packages. The fix."
date: "2022-03-09T16:57:00+00:00"
updated: "2022-02-24T16:59:40+00:00"
categories: ["linux"]
image: "/blog/media/2022/02/notepad_3vMumvKVvq.png"
tags: ["Ubuntu"]
---

Encountered an error when deploying ceph cluster with the command:

```
ceph-deploy new ceph-node1 ceph-node2 ceph-node3
```

[ceph-node][DEBUG ] Err:1 http://us.archive.ubuntu.com/ubuntu xenial-updates/main amd64 apt-transport-https amd64 1.2.24 [ceph-node][DEBUG ] Temporary failure resolving ‘us.archive.ubuntu.com’ [ceph-node][WARNIN] E: Failed to fetch http://us.archive.ubuntu.com/ubuntu/pool/main/a/apt/apt-transport-https_1.2.24_amd64.deb Temporary failure resolving ‘us.archive.ubuntu.com’ [ceph-node][WARNIN] [ceph-node][WARNIN] E: Unable to fetch some archives, maybe run apt-get update or try with –fix-missing? [ceph-node][ERROR ] RuntimeError: command returned non-zero exit status: 100 [ceph_deploy][ERROR ] RuntimeError: Failed to execute command: env DEBIAN_FRONTEND=noninteractive DEBIAN_PRIORITY=critical apt-get –assume-yes -q –no-install-recommends install ca-certificates apt-transport-https

to fix this run:

```
sudo apt-get update --fix-missing
```
