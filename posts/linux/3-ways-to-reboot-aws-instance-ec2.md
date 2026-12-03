---
title: "Reboot an AWS EC2 instance: console, CLI or PowerShell"
description: "Three ways to reboot an AWS EC2 instance: from the EC2 console, with aws ec2 reboot-instances in the AWS CLI, or with Restart-EC2Instance in PowerShell."
date: "2022-08-03T19:45:00+00:00"
updated: "2022-08-02T09:10:02+00:00"
categories: ["linux", "aws"]
image: "/blog/media/2022/07/reboot-aws-instance.png"
---

Here are 3 different ways to restart EC2 AWS Instance:

## 1. Reboot EC2 Instance using AWS Console

1. Login into your AWS EC2 Console
2. Navigate to “Instances” and Select instance which you want to restart, right-click on it and then select “Reboot”
3. Click “Yes, Reboot” and confirm

![](/blog/media/2022/07/reboot-aws-instance-1024x484.png)

---

## 2. Reboot EC2 Instance using CLI

NOTE: No success message will be shown

```
aws ec2 reboot-instances --instance-ids i-1234567890abcdef5
```

---

## 3. Reboot EC2 Instance using Powershell

For Powershell you will need to create AWS key:

1. Go to your account, select Security Credentials and create an AWS access key and secret key.
2. Open Power-Shell for AWS, then add your AWS Access Key and Secret Key.
3. Get your instance ID by using this URL from EC2 instance

```
http://179.255.178.262/latest/meta-data/instance-id

//REPLACE THE IP WITH YOUR INSTANCE
```

4. Restart the instance with command:

```
Restart-EC2Instance -InstanceId i-12345678?
```
