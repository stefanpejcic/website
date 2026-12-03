---
title: "Whitelist a hostname or dynamic DNS domain in CSF"
description: "Whitelist a hostname instead of an IP in CSF on cPanel with csf.dyndns, so a dynamic home IP stays allowed, and why cPHulk still blocks it unless disabled."
date: "2021-04-22T19:53:30+00:00"
categories: ["cp"]
tags: ["CSF Firewall", "Firewall", "DNS"]
image: "/blog/media/2021/04/before_edits.png"
---

If you use dynamic DNS privately and need to whitelist a hostname or domain name in cPanel/WHM, you can use the DYNDNS feature of ConfigServer Security and Firewall plugin.

**csf.dyndns** is a file that is specifically used for allowing hostnames in CSF. The domain names have to be FQDN and you can specify the interval in seconds to re/check the IP of that hostname and update it in the iptables.

**Step 1.** Login to the server via SSH

**Step 2.**Open the file “**/etc/csf/csf.dyndns**” with your favourite editor and add the hostname

```
nano /etc/csf/csf.dyndns
subdomain.some-site.com
```

**Step 3.** Now open file “**/etc/csf/csf.conf**” and under DYNDNS set the time interval in seconds to poll for a change in the IP address.

```
nano /etc/csf/csf.conf
DYNDNS = "300"
```

**Step 4.** Now restart the firewall for the changes to take effect.

```
csf -ra
```

That’s it. The hostnames in csf.dyndns will now be automatically allowed and the rules will refresh every 300 sec.

You can tail the lfd.log to make sure everything is working and if there are failed logins from the hsotname you should see **– ignored** on each line.

```
tail -f /var/log/lfd.log
```

![](/blog/media/2021/04/tail-lfd-log.png)

**Note:** If you also use CPHulk on your cPanel/WHM server you need to disable it because it does not have an ability to whitelist a hostname and will still be triggered even if you are whitelisted in CSF.
