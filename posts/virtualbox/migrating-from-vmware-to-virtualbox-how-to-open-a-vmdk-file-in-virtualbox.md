---
title: "Migrating from VMware to VirtualBox: How to open a VMDK File in VirtualBox"
seo_title: "How to open a VMDK File in VirtualBox - VMware to VirtualBox Migration"
description: "Need to open a VMDK (Virtual Machine Disk) file in VirtualBox? In this article, I will be exporting a .vmdk file from VMware vSphere and then importing it into…"
date: "2020-08-05T07:48:18+00:00"
updated: "2021-03-06T12:27:59+00:00"
categories: ["virtualbox"]
tags: ["migrate", "virtual machine", "virtualbox", "vm", "vmdk", "vmware", "vsphere"]
image: "/blog/media/2020/08/import-vmware-1.jpg"
---

Need to open a VMDK (Virtual Machine Disk) file in VirtualBox? In this article, I will be exporting a .vmdk file from VMware vSphere and then importing it into VirtualBox.

## Export the VMDK file from VMware

The first thing to do when migrating from VMware to VirtualBox is ofcourse to download the VMDK files from the VMware vSphere. Simply navigate to your datastore and download the .vmdk file for the machine that you would like to export.

![Export the VMDK file from VMware](/blog/media/2020/08/image-1-1024x455.png)

*.vmdk VMware*

Depending on the size of the VM’s hard drive, the download may take a while.

**TIP:** Turn off the VM first, in order to get rid of the lock files.

After downloading the VMDK file, the next step is to import it into VirtualBox.

## Import VMDK in VirtualBox

- Open the VirtualBox application, then choose “New” to create a new virtual machine

![virtual hard disk file](/blog/media/2020/08/image-2.png)

*New VM in VirtualBox*

- Give the new virtual machine a name and set the type, OS version, RAM, and then click to choose “Use an existing virtual hard disk file” and click the folder icon to navigate the file system

![virtual hard disk file](/blog/media/2020/08/image-3.png)

*Existing VM in VirtualBox*

- Click “Add” to add a virtual hard disk file

![Import VMDK in VirtualBox](/blog/media/2020/08/image-4.png)

*Add new VM in VirtualBox*

- Navigate to and select the VMDK file and choose “Open”

![Import VMDK in VirtualBox](/blog/media/2020/08/image-5.png)

*Open VMDK file in VirtualBox*

- Confirm the VMDK drive is selected then select “Choose”

![How to open VMDK File in VirtualBox](/blog/media/2020/08/image-6.png)

*Confirm VMDK file dialog in VirtualBox*

- Now choose “Create” to create the new virtual machine using the VMDK file

![How to open VMDK File in VirtualBox](/blog/media/2020/08/image-7.png)

*Create VM from VMDK in VirtualBox*

- Click “Start” at the VirtualBox Manager screen to boot the VMDK virtual machine

![How to open VMDK File in VirtualBox](/blog/media/2020/08/image-8.png)

*Start VM in VirtualBox*

Once you click Start the virtual machine will boot using the VMDK file you selected as the virtual hard disk file.

Congratulations! If you’ve followed all the steps from this article, you’ve successfully imported a VMDK file from VMware to VirtualBox.
