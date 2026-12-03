---
title: "⚙️ Apache Tomcat: Check Version"
seo_title: "⚙️ Tomcat Check Version - How to determinate Apache Tomcat version"
description: "Nn this quick article I'll show you how you can check Apache Tomcat version. We will be using only the cmd and a method from catalina.jar"
date: "2020-07-10T09:34:09+00:00"
updated: "2020-08-06T08:09:16+00:00"
categories: ["apache", "tomcat"]
tags: ["apache", "check", "script", "server", "tomcat", "version"]
image: "/blog/media/2020/07/Apache-Tomcat-Dashboard.png"
---

![](/blog/media/2020/07/tomcat-version-in-error-page.png)

Hi, in this quick article I’ll show you how you can check Apache Tomcat version.

To check the Tomcat version, we are going to use

```
org.apache.catalina.util.ServerInfo
```

method in [Catalina](https://www.mulesoft.com/tcat/tomcat-catalina).jar

Here is an example on a virtual machine (VMware vSphere that uses Apache Tomcat).

With the following command we can locate the *java.exe* and the *catalina.jar* and call

```
"C:\Program files\VMware\vCenter Server\jre\bin\java.exe" -cp "C:\Program files\VMware\vCenter Server\apachetomcat\lib\catalina.jar" org.apache.catalina.util.ServerInfo
```

The result looks like this:

![](/blog/media/2020/07/image-1.png)
