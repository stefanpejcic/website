---
title: "Reboot an AWS EC2 instance: console, CLI or PowerShell"
description: "Reboot an EC2 instance from the AWS console, with aws ec2 reboot-instances or PowerShell, and what happens to its IP address compared with stop and start."
date: "2022-08-03T19:45:00+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux", "aws"]
image: "/blog/media/2022/07/reboot-aws-instance.png"
---

The fastest way to reboot an EC2 instance is the AWS CLI:

```
aws ec2 reboot-instances --instance-ids i-1234567890abcdef5
```

You can do the same in the EC2 console or with PowerShell. A reboot keeps the public IP address and the data on the disks. **Stop** and **Start** is different: the instance then gets a new public IP address, unless it has an Elastic IP.

## 1. Reboot EC2 Instance using AWS Console

1. Login into your AWS EC2 Console
2. Navigate to “Instances” and Select instance which you want to restart, right-click on it and then select “Reboot instance”
3. Confirm

![](/blog/media/2022/07/reboot-aws-instance-1024x484.png)

---

## 2. Reboot EC2 Instance using CLI

NOTE: No success message will be shown. If you have more than one region, add `--region`, for example `--region eu-central-1`.

```
aws ec2 reboot-instances --instance-ids i-1234567890abcdef5
```

---

## 3. Reboot EC2 Instance using Powershell

For Powershell you will need to create AWS key:

1. Go to your account, select Security Credentials and create an AWS access key and secret key.
2. Open Power-Shell for AWS, then add your AWS Access Key and Secret Key.
3. Find the instance ID in the EC2 console, or run this on the instance itself. The address `169.254.169.254` is the same on every instance, don't replace it:

```
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")
curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/instance-id
```

4. Restart the instance with command:

```
Restart-EC2Instance -InstanceId i-1234567890abcdef5
```

---

## If the instance doesn't come back

If the system doesn't shut down cleanly in a few minutes, AWS does a hard reboot on its own, so wait a little first. Then check the status:

```
aws ec2 describe-instance-status --instance-ids i-1234567890abcdef5
```

If it still doesn't respond, stop it and start it again. That usually moves it to other hardware, but remember that the public IP address changes.

To check that the reboot really happened, log in and run `uptime`.
