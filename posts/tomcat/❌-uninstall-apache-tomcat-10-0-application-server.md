---
title: "Uninstall Apache Tomcat on Linux or Windows"
description: "Uninstall Apache Tomcat on Ubuntu or Debian with apt, remove a Tomcat unpacked from an archive with its systemd service, or uninstall it on Windows."
date: "2020-07-15T20:03:28+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["tomcat", "apache"]
tags: ["Tomcat", "Windows"]
image: "/blog/media/2020/07/maxresdefault.jpg"
---

How you uninstall Tomcat depends on how it was installed. If it came from a package, remove the package. If you unpacked it yourself, stop it, remove its service and delete the folder.

**Before you start**, copy what you want to keep: your applications in `webapps` and the configuration in `conf`.

## Uninstall Tomcat on Ubuntu and Debian

Check which package is installed:

```
dpkg -l | grep tomcat
```

Then remove it, here for Tomcat 10:

```
sudo systemctl stop tomcat10
sudo apt purge tomcat10
sudo apt autoremove
```

`purge` also deletes the configuration in `/etc/tomcat10`. To keep it, use `apt remove`.

## Uninstall Tomcat installed from an archive on Linux

Stop it with the script from its `bin` folder:

```
/opt/tomcat/bin/shutdown.sh
```

If you made a systemd service for it, remove the service:

```
sudo systemctl disable --now tomcat
sudo rm /etc/systemd/system/tomcat.service
sudo systemctl daemon-reload
```

Check that the path is right, then delete the folder:

```
ls /opt/tomcat
sudo rm -rf /opt/tomcat
```

## Uninstall Tomcat on Windows

1. Open **Services**, click Apache Tomcat in the **Name** column and then click **Stop**.

![Stopping the Apache Tomcat service on Windows](/blog/media/2020/07/image-24.png)

2. Open **Control Panel**, then **Uninstall a program**, right-click **Apache Tomcat** and click **Uninstall**.
3. Delete the folder that is left in `C:\Program Files\Apache Software Foundation`.

If you used the zip archive, there is no entry in the list of programs. Open the command prompt as Administrator in Tomcat's `bin` folder, remove the service and then delete the folder:

```
service.bat remove
```

## Check that Tomcat is gone

On Linux, both commands should print nothing:

```
pgrep -fa org.apache.catalina.startup.Bootstrap
sudo ss -ltnp | grep 8080
```

If the second one still prints something, another program uses port 8080.
