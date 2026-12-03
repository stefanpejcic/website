---
title: "Change the header text in DSpace XMLUI"
description: "Replace the 'DSpace Repository' header text in the DSpace XMLUI interface: edit messages.xml in the Tomcat webapps folder and restart Tomcat."
date: "2021-02-08T21:18:00+00:00"
updated: "2021-03-06T08:52:02+00:00"
categories: ["tomcat"]
tags: ["Tomcat"]
image: "/blog/media/2021/03/dspace.png"
---

Here is how to change the header text in DSpace xmlui interface.

Open file messages.xml:

```
nano /var/lib/tomcat8/webapps/xmlui/i18n/messages.xml
```

Locate the following line:

```
<message key="xmlui.dri2xhtml.structural.head-subtitle">DSpace Repository</message>
```

And replace the text and restart TomCat service:

```
systemctl restart tomcat8
```
