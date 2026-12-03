---
title: "How to enable 🔐 SSH on VMware ESXi 6.0"
seo_title: "Enable SSH on VMware ESXi 6.0 via vSphere client or ESXi Host directly"
description: "There are two ways to enable SSH access on VMware ESXi host: via vSphere Client, or on a VMware ESXi 6.0 host directly."
date: "2020-07-13T06:11:09+00:00"
updated: "2020-08-06T08:08:28+00:00"
categories: ["vmware"]
tags: ["esxi", "https", "secure", "SSH", "vmware", "vsphere"]
image: "/blog/media/2020/07/VMware-Esxi-6.0-Enable-SSH.png"
---

There are two ways to enable SSH access on VMware ESXi host: via vSphere Client, or on a VMware ESXi 6.0 host directly.

## Enable SSH on VMware from vSphere

Open the VMware vSphere client and connected to your ESXi server and open the Configurations tab.

[![Enable SSH on VMware from vSphere](/blog/media/2020/07/VMware-ESXi-6.0-Configuration-1024x653-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-6.0-Configuration.png)

On the Configurations tab choose Security Profile.

[![Enable SSH on VMware from vSphere](/blog/media/2020/07/VMware-ESXi-6.0-Security-Profile-1024x653-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-6.0-Security-Profile.png)

Open the Properties tab so you cen see the Security Profile properties and the Remote Access services. Here you can enable the SSH Server on the VMware ESXi host.

[![Enable SSH on VMware from vSphere](/blog/media/2020/07/VMware-ESXi-6.0-Enable-SSH-Service-1024x652-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-6.0-Enable-SSH-Service.png)

If you have some issues check the firewall settings on your [VMware ESXi](https://www.vmware.com/products/vsphere-hypervisor.html) host.

[![Enable SSH on VMware from vSphere](/blog/media/2020/07/VMware-ESXi-6.0-Firewall-SSH-Port-1024x650-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-6.0-Firewall-SSH-Port.png)

## Enable SSH on VMware from ESXi Host

On the Login screen of your VMware ESXi host press “F2”

[![Enable SSH on VMware from ESXi Host](/blog/media/2020/07/VMware-ESXi-Logon-Screen-1024x768-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-Logon-Screen.png)

It will ask you about username and password to login to the VMware ESXi server:

[![Enable SSH on VMware from ESXi Host](/blog/media/2020/07/VMware-ESXi-6.0-Login-1024x768-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-6.0-Login.png)

After the login go to the **Troubleshooting Options** on the System Customization page.

[![Enable SSH on VMware from ESXi Host](/blog/media/2020/07/VMware-ESXi-6.0-Troubleshooting-Options-1024x768-1.png)](https://www.thomasmaurer.ch/wp-content/uploads/2015/04/VMware-ESXi-6.0-Troubleshooting-Options.png)

You can now enable SSH on your VMware ESXi 6.0 host. After you have enabled SSH you can connect to the ESXi host via your favorite SSH client.
