---
title: "How to Install dig on Windows 10"
description: "dig stands for Domain Information Groper and it’s a DNS lookup tool that is popular on Linux. The Windows NSLookup tool is the same DNS tool for Windows.…"
date: "2020-10-15T18:11:00+00:00"
updated: "2020-10-24T10:36:11+00:00"
categories: ["win"]
tags: ["command", "dig", "tool", "windows 10"]
image: "/blog/media/2020/11/dig.png"
---

dig stands for *Domain Information Groper* and it’s a DNS lookup tool that is popular on Linux. The [Windows NSLookup tool](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) is the ~~same~~ DNS tool for Windows.

So, why would you use dig instead NSLookup tool on Windows? Well for one the dig tool is more flexible and powerful than it’s Windows counterparty.

To add the dig tool on Windows 10 we have to install [BIND tools](https://www.isc.org/dns-tools/).

## Step 1. Download BIND for Windows 10

Head over to the ISC website <https://www.isc.org/download/#BIND> and download the latest stabile version of BIND tools.

[![](/blog/media/2020/10/image-1024x414.png)](https://www.isc.org/download/#BIND)

*BINT tools stable version*

For Windows 10 we’re gonna download the 64-bit version.

![](/blog/media/2020/10/image-1-1024x378.png)

*BIND tools win 64-bit*

## Step 2. Install BIND Tools

After the download has finished, extract the ZIP file and run the **BINDInstall** as Administrator.

![](/blog/media/2020/10/image-3.png)

*Run as Administartor*

Windows (being the good protector it is 😀 ) is going to block the installer so go to More &gt; Run anyway

![](/blog/media/2020/10/image-2.png)

*Windows protected your PC*

make sure to select Tools only on the BIND installer:

![](/blog/media/2020/10/image-4.png)

*BIND Installer*

If successful, you will see the message: “BIND installation completed successfully”.

## Step 3.Add Dig to Windows Path

One more thing before we start using the dig tool: We need to add the bin dir (C:\Program Files\ISC BIND 9\bin) containing the **dig.exe** file to the Windows PATH variable.

Right-click on **This PC** and select **Properties**. Go to **Advanced system settings** &gt; **Environment Variables**. Edit the PATH variable under the System variables.

![add-dig-to-windows-path-variable](/blog/media/2020/10/edit-windows-path-variable.png)

*Windows PATH Variable*

On **New,** paste the path to the installation: **C:\Program Files\ISC BIND 9\bin**

![add-dig-to-windows-path-variable](/blog/media/2020/10/add-dig-to-windows-path-variable.png)

*BIND variable*

## Step 4. Using the dig command

In Order to run the dig command you can use either **PowerShell** or **Windows CMD**.

The basic usage is to specify the doamin name you want to lookup and the type of the redord that you want to query. Here are a few examples:

Find IPv4 address of a domain (A record):

```
dig A example.com
```

![](/blog/media/2020/10/image-5.png)

*dig A record*

Find IPv6 address of a dig domain (AAAA record):

```
dig AAAA example.com
```

![](/blog/media/2020/10/image-6.png)

*dig AAAA record*

Keep the answer short:

```
dig AAAA example.com +short
```

![](/blog/media/2020/10/image-7.png)

*dig +short*

We can specify the nameserver we’d like to query:

```
dig A example.com @8.8.8.8
```

looks up MX records:

```
dig mx example.com
```

![](/blog/media/2020/10/image-9.png)

*dig MX records*

The -x option performs a reverse lookup:

```
dig -x 8.8.8.8
```

![](/blog/media/2020/10/image-10.png)

*reverse lookup*

Querying only the answer section:

```
dig example.com +nocomments +noquestion +noauthority +noadditional +nostats
```

![](/blog/media/2020/10/image-11.png)

*Query the answer section*

For a more detailed guide on the dig command make sure to checkout the [dig Wikipedia page](https://en.wikipedia.org/wiki/Dig_(command)).
