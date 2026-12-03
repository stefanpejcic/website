---
title: "Tomcat ⚙️ Configuration and properties files"
description: "The following are the configuration files that are located in the Tomcat's /conf directory."
date: "2020-07-15T19:17:55+00:00"
updated: "2020-08-06T08:05:45+00:00"
categories: ["tomcat"]
tags: ["apache", "code", "conf", "file", "linux", "tomcat"]
image: "/blog/media/2020/07/image-23.png"
---

The following are the configuration files that are located in the Tomcat’s /conf directory.

## catalina.properties

A standard Tomcat properties file that was extended to access common shared libraries and to supply external Java properties used by server.xml.

![catalina.properties](/blog/media/2020/07/image-22.png)

*catalina.properties*

For more information, open the conf/catalina.properties.README file.

## logging.properties

Self explanatory and located in your $JAVA_HOME/jre/lib directory

![](/blog/media/2020/07/image-21.png)

## server.xml

A standard Tomcat configuration file that was tailored for the Tomcat Server to use Java system properties that are defined externally configured in the **catalina.properties** file.

![server.xml](/blog/media/2020/07/image-23.png)

*server.xml*

**NOTE:**Although these files can be edited in a text editor, it is always safer to use a utility like tcman.sh config to set, add, or remove properties.
