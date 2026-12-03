---
title: "Make an ISO image on Linux with dd and mkisofs"
description: "Create an ISO image from a CD or DVD with dd, or from a folder of files with mkisofs, then mount the ISO to check it, all from the Linux command line."
date: "2021-01-27T09:34:10+00:00"
updated: "2021-01-27T09:34:10+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

To make an ISO from your CD/DVD, place the media in your drive but do not mount it. If it automounts, unmount it.

```
dd if=/dev/dvd of=dvd.iso # for dvd
dd if=/dev/cdrom of=cd.iso # for cdrom
dd if=/dev/scd0 of=cd.iso # if cdrom is scsi
```

To make an ISO from files on your hard drive, create a directory which holds the files you want. Then use the mkisofs command.

```
mkisofs -o /tmp/cd.iso /tmp/directory/
```

This results in a file called cd.iso in folder /tmp which contains all the files and directories in /tmp/directory/.

For more info, see the man pages for mkisofs, losetup, and dd, or see the CD-Writing-HOWTO at [http://www.tldp.org](https://www.tldp.org/).

If you want to create ISO images from a CD and you’re using Windows, [Cygwin](http://sources.redhat.com/cygwin/) has a dd command that will work. Since dd is not specific to CDs, it will also create disk images of floppies, hard drives, zip drives, etc.

For the Windows users, here are some other suggestions:

- WinISO ~ [http://www.winiso.com](http://www.winiso.com/)
- VaporCD ~ [http://vaporcd.sourceforge.net](http://vaporcd.sourceforge.net/) ~ You can create ISOs from CD and mount them as ‘virtual’ CD drives. Works flawlessly with games and other CD based software. Unfortunately, it appears to be unmaintained now. Good thing it works so well. (P.B., 13 February 2002)
