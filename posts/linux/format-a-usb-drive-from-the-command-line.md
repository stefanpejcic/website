---
title: "Format a USB drive from the Linux command line"
description: "Format a USB drive from the Linux terminal: find it with lsblk, unmount it and create a FAT32, exFAT or ext4 file system without touching the wrong disk."
date: "2022-01-19T00:57:00+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux"]
image: "/blog/media/2022/01/image-9.png"
---

To format a USB drive from the Linux command line, find its name with `lsblk`, unmount it and create a new file system:

```
lsblk -o NAME,SIZE,MODEL,MOUNTPOINT
sudo umount /dev/sdb1
sudo mkfs.vfat -F 32 -n "USB" /dev/sdb1
```

**This deletes everything on the drive.** Replace `sdb1` with the name of your drive and check it twice, because the wrong name can be your system disk.

## Find the USB drive

Although we have applications to format USB drives like “gparted” in Linux, knowing the process in the command line is useful when working remotely or working on computers with few resources. The steps as well as the process is compatible with any Linux distribution.

The USB Drive’s route in our file system is one of the **most important points** when we are formatting an  usb drive. First, we must know the address that the Linux assigned the usb drive when mounted it. For that, we just need to write the **df** command on the terminal and tell us which drives are mounnted to the system. Normally Linux always assigns the letters “sdbX”, so if we only have one usb drive connected, it will be something like **sdb1**.

```
df
```

![](/blog/media/2022/01/image-9.png)

Once we have located the usb drive, we have to **unmount** it from the system before it can be formatted. In this case we have to write the following command in the terminal:

```
sudo umount /dev/sdb1
```

Now that the usb drive is unmounted, we have to write the following command in the terminal:

```
sudo mkfs.vfat -F 32 -n "usb_name" /dev/sdb1
```

The parameter **-F** 32 tells the system that the formatting must be done with the **Fat32** file system. If we use the variable **-n** we have to indicate the **name** of the unit, it will appear each time we plug the usb drive in our computer.

## FAT32, exFAT or ext4

- **FAT32** works everywhere, but one file can't be larger than 4 GB.
- **exFAT** works on Linux, Windows and macOS and has no such limit: `sudo mkfs.exfat -n "USB" /dev/sdb1`
- **ext4** is for drives you use only on Linux: `sudo mkfs.ext4 -L "USB" /dev/sdb1`

If the command is not found, install `dosfstools` for FAT32 or `exfatprogs` for exFAT.

## Check the result

To verify that the formatting process completed successfully:

```
sudo fsck /dev/sdb1
```

Once you have finished this process, we just have to mount the usb drive and we will see now the empty drive. Finally, to emphasize that **we must know what is the usb drive route EXACTLY**, because if we confuse drive names and put a wrong route, such as the route of the hard disk, we can delete the whole operating system.
