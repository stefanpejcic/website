---
title: "How to check the Apache Tomcat version"
description: "Check the Tomcat version with version.sh on Linux or version.bat on Windows, with catalina.jar when there is no script, or from the default error page."
date: "2020-07-10T09:34:09+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["apache", "tomcat"]
tags: ["Tomcat"]
image: "/blog/media/2020/07/Apache-Tomcat-Dashboard.png"
---

To check the Tomcat version on Linux, run `version.sh` from Tomcat's `bin` folder:

```
/opt/tomcat/bin/version.sh
```

On Windows it is `version.bat` in the same folder. Look for the **Server version** line:

```
Server version: Apache Tomcat/10.1.63
```

Tomcat doesn't have to be running. Replace `/opt/tomcat` with the folder where yours is installed.

## Find the Tomcat folder

If Tomcat is running, its folder is in the process list, after `-Dcatalina.home=`:

```
ps aux | grep -o 'catalina.home=[^ ]*' | sort -u
```

## Check the version with catalina.jar

When there is no `version.sh`, for example when Tomcat is part of another program, ask the `ServerInfo` class in **catalina.jar**:

```
java -cp /opt/tomcat/lib/catalina.jar org.apache.catalina.util.ServerInfo
```

Here is an example on Windows, with the Tomcat that comes with VMware vCenter. The first path is *java.exe* and the second is *catalina.jar*:

```
"C:\Program files\VMware\vCenter Server\jre\bin\java.exe" -cp "C:\Program files\VMware\vCenter Server\apachetomcat\lib\catalina.jar" org.apache.catalina.util.ServerInfo
```

The result looks like this:

![Tomcat version from the ServerInfo class](/blog/media/2020/07/image-1.png)

## Check the version without access to the server

By default Tomcat writes its version at the bottom of error pages. Open an address that doesn't exist, for example `http://example.com:8080/test123`:

![Tomcat version on an error page](/blog/media/2020/07/tomcat-version-in-error-page.png)

Visitors see it too, so it is a good idea to hide it. Add this line inside the `<Host>` element in `conf/server.xml` and restart Tomcat:

```
<Valve className="org.apache.catalina.valves.ErrorReportValve" showReport="false" showServerInfo="false" />
```

For other Tomcat files see [configuration and properties files](/blog/tomcat/tomcat-configuration-and-properties-files/).
