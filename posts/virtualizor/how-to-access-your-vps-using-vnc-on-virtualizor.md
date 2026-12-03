---
title: "How to access your VPS using VNC on Virtualizor (and common errors)"
description: "In an emergency, such as when a firewall blocks your IP or the Internet connection on your VPS is down, and you are unable to access your VPS via SSH, you…"
date: "2022-11-27T19:11:42+00:00"
categories: ["virtualizor", "linux"]
tags: ["NoVNC", "VNC"]
image: "/blog/media/2022/11/image-11.png"
---

In an emergency, such as when a firewall blocks your IP or the Internet connection on your VPS is down, and you are unable to access your VPS via SSH, you can access your VPS via VNC.

[Virtual Network Computing (VNC)](https://en.wikipedia.org/wiki/Virtual_Network_Computing) is a remote access protocol similar to DRP on Windows.

There are 2 ways to access VNC on your Virtualizor VPS:

- Using Virtualizor HTML5 VNC Client (noVNC)
- Using a standalone client such as VNC® Viewer

---

## VNC login information

To login to VNC you will need to know the VNC IP and VNC port:

In Virtualizor this information is located under **List VPS &gt; Manage &gt; VNC**

![](/blog/media/2022/11/image-10.png)

*Virtualizor VNC Information*

When logging to VNC you use the same credentials as for SSH, for example:

- username: root
- password: 6eg2fg632

---

## How to access NoVNC on Virtualizor

 From **List VPS &gt; Manage &gt; VNC** click on **HTML5 VNC Client**. A new popup will appear:

![](/blog/media/2022/11/image-11.png)

*Virtualizor NoVNC*

💡 For login use the same username&password as for the SSH account.

---

## How to access VNC via VNC® Viewer

VNC® Viewer is a free software that can be used to connect to VNC.

[Download link](https://www.realvnc.com/en/connect/download/viewer/)

[![](/blog/media/2022/11/image-12-1024x517.png)](https://www.realvnc.com/en/connect/download/viewer/)

After installing the program type in the VNC IP address and VNC port:

![](/blog/media/2022/11/image-13.png)

*VNC® Viewer*

If prompted, accept the certificate:

![](/blog/media/2022/11/image-14.png)

*VNC Certificate prompt*

Now use your SSH credentials to login:

![](/blog/media/2022/11/image-15.png)

💡 NOTE: VNC Clients don’t allow paste (Ctrl + V) so you might need to type in the password.

---

## Common Virtualizor VNC errors

If you can’t connect to VNC ask your hosting provider to check if VNC is enabled for your server under **Manage Virtual Server &gt; Edit VPS**

![](/blog/media/2022/11/image-16.png)

*Virtualizor enable VNC*

---

If you have **reset the VNC password** and still can’t login, then restart the VPS so that the new VNC password takes effect.

---

If nothing happens when you click the **Launch HTML5 VNC Client** button, then check if Java is enabled on your device.

---

If **HTML5 VNC Client** shows an error “New connection has been rejected with reason: Authentication failed”:

![](/blog/media/2022/11/image-17.png)

*noVNC: New connection has been rejected with reason: Authentication failed*

ask your hosting provider to check if the [websockets service](https://www.virtualizor.com/docs/admin/novnc/) is active on the master server.

---

If you don’t see VNC information in Virtualizor, ask your hosting provider if VNC is enabled under Virtualizor Admin Panel &gt; Configuration&gt; Master Settings

![](/blog/media/2022/11/NoVNC.png)

*NoVNC Setting in Virtualizor*
