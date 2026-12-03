---
title: "APPCMD: Manage IIS from the Command Line"
description: "AppCmd.exe is the single command-line tool for managing IIS 7+. It exposes all key server management functionality through a set of intuitive management…"
date: "2020-07-18T14:40:24+00:00"
updated: "2020-08-09T16:13:24+00:00"
categories: ["iis", "win"]
tags: ["appcmd", "cli", "cmd", "command line", "IIS", "windows"]
image: "/blog/media/2020/07/Untitled-1.png"
---

[AppCmd.exe](https://docs.microsoft.com/en-us/iis/get-started/getting-started-with-iis/getting-started-with-appcmdexe) is the single command-line tool for managing IIS 7+. It exposes all key server management functionality through a set of intuitive management objects that can be manipulated from the command line or from scripts.

AppCmd enables you to easily control the server without using a graphical administration tool and to quickly automate server management tasks without writing code.

## Getting started with APPCMD

AppCmd.exe is located in the **%systemroot%\system32\inetsrv\** directory which is not path, so you will have to use the full path to executable or add the inetsrv directory to the path of your machine.

So, first let’s cd into the directory where AppCmd.exe file is located:

```
cd %systemroot%\system32\inetsrv\
```

![Getting started with APPCMD](/blog/media/2020/07/image-28.png)

*cd into the directory where AppCmd.exe file is located*

**NOTE:** You need to make sure that you run AppCmd.exe from an elevated command prompt since otherwise, you will not be running as Administrator, and will receive an error message as the one on the screenshot below:

![](/blog/media/2020/07/image-29.png)

## APPCMD Syntax

The APPCMD tool works by executing a command on one of the supported management objects, with optional parameters used to further customize the behavior of the command:

```
APPCMD (command) (object-type) <identifier> < /parameter1:value1 ... >*
```

### Commands

Most objects support this basic set of commands:

- **LIST** Display the objects on the machine. An optional &lt;ID&gt; can specify a unique object to list, or one or more parameters can be specified to match against object properties.
- **ADD** Create a new object with the specified object properties to set during creation.
- **DELETE** Delete the object specified by the &lt;ID&gt;.
- **SET** Set parameters on the object specified by &lt;ID&gt;.
- **START** / **STOP** Supported only for the Site object, can also be specified by the &lt;ID&gt;.

### Objects

The current set of objects available through AppCmd is (where `<OBJECT>` is one of the management objects supported by the tool):

<table><thead><tr><th>Object</th><th>Description</th></tr></thead><tbody><tr><td>Site</td><td>Administration of virtual sites</td></tr><tr><td>App</td><td>Administration of applications</td></tr><tr><td>VDir</td><td>Administration of virtual directories</td></tr><tr><td>Apppool</td><td>Administration of application pools</td></tr><tr><td>Config</td><td>Administration of general configuration sections</td></tr><tr><td>Backup</td><td>Management of server configuration backups</td></tr><tr><td>WP</td><td>Administration of worker processes</td></tr><tr><td>Request</td><td>Display of active HTTP requests</td></tr><tr><td>Module</td><td>Administration of server modules</td></tr><tr><td>Trace</td><td>Management of server trace logs</td></tr></tbody></table>

## APPCMD CheatSheet

Make sure to check out the [AppCmd CheatSheet](/blog/cheatsheets/iis-cheatsheet/) that demonstrates the syntax and shows the most used snippets that can save you the time by not having to use the IIS GUI.

[![](/blog/media/2020/07/image-30-1024x479.png)](/blog/cheatsheets/iis-cheatsheet/)
