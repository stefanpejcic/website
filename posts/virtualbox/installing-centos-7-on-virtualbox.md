---
title: "Installing CentOS 7 🐧 on VirtualBox"
description: "the VirtualBox and VMware images are created in such a way that they are less in size but contains all the standard packages required for instant run."
date: "2021-01-16T10:48:48+00:00"
updated: "2021-03-06T07:48:15+00:00"
categories: ["virtualbox", "linux"]
tags: ["centos", "virtualbox"]
image: "/blog/media/2021/01/c8-hue-6.png"
---

First lets download the VM image from [this website](https://www.linuxvmimages.com/images/centos-7/).

Why use VM images instead of the real CentOS ico? The VirtualBox and [VMware](/blog/category/vmware/) images are created in such a way that they are less in size but contains all the standard packages required for instant run.

Head over to the LinuxVMimages.com website, select the VirtualBox image file and wait for the download to finish.

[![](/blog/media/2021/01/image.png)](https://www.linuxvmimages.com/images/centos-7/)

After the downlaod finished, extract all files:

![](/blog/media/2021/01/image-1.png)

Then open the VMimage file in VirtualBox and click on Import:

![](/blog/media/2021/01/image-2.png)

it may take a few minutes..

![](/blog/media/2021/01/image-3.png)

and Whoala!

![](/blog/media/2021/01/image-4-1024x412.png)

Make sure that you set Bridged Adapter under Network Setting.

![](/blog/media/2021/01/image-5.png)
