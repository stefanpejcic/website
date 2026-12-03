---
title: "Generate and setup free hostname SSL on WHM with ZeroSSL"
description: "Step 1. Navigate to zerossl website and create a free account: Start the process of generating an SSL by filling in the domain name: For Validity select…"
date: "2021-12-07T11:03:42+00:00"
categories: ["cp"]
image: "/blog/media/2021/12/ShareX_DuY824Xbvg.png"
tags: ["SSL/TLS", "WHM"]
---

**Step 1.** Navigate to [zerossl website](https://zerossl.com/) and create a free account:

![](/blog/media/2021/12/chrome_mW9vD8sw7C-1024x517.png)

Start the process of generating an SSL by filling in the domain name:

![](/blog/media/2021/12/chrome_XcVu7ZYvrE.png)

For Validity select 90 days

![](/blog/media/2021/12/chrome_x1S0doY6PE.png)

and for CSR & Contact select the Free option

![](/blog/media/2021/12/chrome_s2IcB1QwfS.png)

There are multiple verification methods available, for this example I will use the HTTP File Upload

![](/blog/media/2021/12/chrome_MzxMywAmNC.png)

Download the file and save it on your device.

---

**Step 2.** Upload the verification file to the server.

```
cd /usr/local/apache/htdocs/.well-known/pki-validation/

```

make sure the name is the same as the original and test if you can call it by URL: <https://yourserver-com/ /.well-known/pki-validation/FILENAMEHERE.txt>

If you can open it by URL, go back to zerossl website and finish the verification process to get your new ssl.

![](/blog/media/2021/12/ShareX_0LbbBXRMz3.png)

You should see your newly generated SSL and download the files.

![](/blog/media/2021/12/ShareX_HNKQqlpv9n.png)

---

**Step 3.** Login to your WHM and navigate to **Install an SSL Certificate on a Domain**

Under Domain set the IP of the server and fill in the certificate along with the private key.

![](/blog/media/2021/12/ShareX_LNz8pNyG7l.png)

---

**Step 4.** From WHM navigate to ![](https://srv.oracalpolikarbonati.com:2087/cPanel_magic_revision_1629832140/themes/x/icons/manage_services_ssl_certificates.png) Manage Service SSL Certificates

From the list of services select them all:

![](/blog/media/2021/12/image-2.png)

Then click on **Browse Certificates** and under **Apache** select your SSL

![](/blog/media/2021/12/ShareX_WfughJ2JNw.png)

Click on the “Use Certificate” button, then on “Install” button confirm the cpsrvd service restart.

that’s it.
