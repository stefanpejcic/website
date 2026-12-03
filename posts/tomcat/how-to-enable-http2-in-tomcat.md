---
title: "Enable HTTP/2 in Apache Tomcat"
description: "Turn on HTTP/2 in Tomcat: add the HTTP/2 upgrade protocol to the SSL connector in server.xml, set the port and certificate paths and restart Tomcat."
date: "2021-11-12T16:30:00+00:00"
updated: "2022-01-02T16:43:49+00:00"
categories: ["tomcat"]
image: "/blog/media/2022/01/tomcat.png"
tags: ["Tomcat", "SSL/TLS"]
---

HTTP/2 connectors use non-blocking I/O, only utilizing a container thread from the thread pool when there is data to read and write.

For more information read The HTTP2 upgrade protocol – Apache [Tomcat 8 Configuration Reference](https://tomcat.apache.org/tomcat-8.5-doc/config/http2.html).

There are two steps in enabling HTTP2 in Tomcat:

1. Edit the server.xml file
2. Restart Tomcat server

---

1. Open the server.xml file:

```
nano conf/server.xml
```

Add the following to the configuration:

```
<Connector port="443" protocol="org.apache.coyote.http11.Http11AprProtocol"
               maxThreads="150" SSLEnabled="true" >
        <UpgradeProtocol className="org.apache.coyote.http2.Http2Protocol" />
        <SSLHostConfig>
            <Certificate certificateKeyFile="conf/key.pem"
                         certificateFile="conf/cert.pem"
                         certificateChainFile="conf/chain.pem"
                         type="RSA" />
        </SSLHostConfig>
    </Connector>
```

If you are using a custom port for SSL/TLS make sure to change 443 port, and if your certificate files are not in the conf folder, make sure to update the file path of .pem files.

2. Save the changes and restart Tomcat server:

```
./shutdown.sh
./startup.sh
```
