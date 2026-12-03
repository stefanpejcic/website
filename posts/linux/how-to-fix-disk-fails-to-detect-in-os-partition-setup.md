---
title: "Disks contain BIOS RAID metadata: fix for the OS installer"
description: "The Linux installer ignores disks that 'contain BIOS RAID metadata'. Switch SATA to AHCI in the BIOS, wipe the old RAID metadata and relabel the disk."
date: "2018-11-14T14:07:00+00:00"
updated: "2020-12-27T18:22:21+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux-errorP.jpg"
---

When trying to install OS, you may come upon this error message:

**“Disks sda, sdb contains BIOS RAID metadata, but are not part of any recognized BIOS RAID sets. Ignoring disks sda, sdb” .**

This is due to an existing or previously existing RAID configuration typically found in onboard RAID and configured in the BIOS.

To resolve,

1. Restart your system.
2. Go into your BIOS Setup and make sure your SATA type is set to AHCI or ATA and not RAID.
3. Boot into CentOS “Rescue Mode” from the boot media.
4. Enter into the shell or access terminal from the installer with Ctrl+Alt+2
5. Type the following commands:

```
dmraid -r -E /dev/sda
dmraid -r -E /dev/sdb
```

If the above solution fails to fix, follow the below steps which will for sure resolve the issue.

- Follow the steps 1-4, then use Parted command to see what Partition label the disk has and change the label to MsDos or GPT .

To see the label type:

```
 parted /dev/sda
```

To change the label:

```
parted mklabel msdos
```

or

```
parted mklabel gpt
```
