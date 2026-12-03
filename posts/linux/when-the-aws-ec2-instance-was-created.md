---
title: "Find when an AWS EC2 instance was created"
description: "AWS doesn't show an EC2 instance's creation date directly. Check its root volume attachment time in the console, or read the volume's create_time with boto3."
date: "2022-08-25T09:20:00+00:00"
updated: "2022-08-21T15:29:08+00:00"
categories: ["linux", "aws"]
tags: ["Python"]
image: "/blog/media/2022/08/image.png"
---

Here is how to check when an EC2 instance was created:

## Option 1. Check the Volume attachment time

![](/blog/media/2022/08/image.png)

---

## Option 2. Using a Python script

```
import boto3
ec2 = boto3.resource('ec2', region_name='instance_region_name')
volume = ec2.Volume('vol-id')
print volume.create_time.strftime("%Y-%m-%d %H:%M:%S")
```
