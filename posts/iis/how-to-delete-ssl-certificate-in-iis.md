---
title: "Delete an SSL certificate in IIS"
description: "Delete an SSL certificate in IIS Manager or with PowerShell, and check with netsh that no site still uses it, so that HTTPS doesn't stop working."
date: "2018-03-06T15:20:00+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["iis"]
image: "/blog/media/2021/03/iis-server-certificate.png"
tags: ["SSL/TLS", "Windows"]
---

To delete an SSL certificate in IIS:

1. Start Internet Information Services (IIS) Manager
2. Click on the server name (server hostname)
3. Open **Server Certificates**
4. Right-click the certificate and click **Remove**

![Server Certificates page in IIS Manager](/blog/media/2021/03/iis-server-certificate.png)

## Check that no site uses it

Do this before you delete it. A site that still uses the certificate stops working over HTTPS. Open the command prompt as Administrator and run:

```
netsh http show sslcert
```

Every binding has a **Certificate Hash**. Compare it with the **Thumbprint** of the certificate, which you find in IIS when you double-click the certificate and open **Details**. If it is in the list, first choose the new certificate in **Bindings** of that site.

## Delete the certificate with PowerShell

Open PowerShell as Administrator and list the certificates with their thumbprints and expiry dates:

```
Get-ChildItem Cert:\LocalMachine\My | Format-Table Thumbprint, Subject, NotAfter
```

Delete the one you don't need. `-DeleteKey` also deletes its private key:

```
Remove-Item Cert:\LocalMachine\My\THUMBPRINT -DeleteKey
```

There is no undo. If you may need the certificate again, first export it with the private key: right-click it in IIS and click **Export**.

IIS shows certificates from the **Personal** and **Web Hosting** stores. If yours isn't in the list above, look in `Cert:\LocalMachine\WebHosting`.
