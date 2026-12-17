---
title: "Enable HTTP/2 in Apache Tomcat"
description: "Turn on HTTP/2 in Tomcat with the UpgradeProtocol line in server.xml, why Http11AprProtocol fails on Tomcat 10.1 and newer, and how to check that it works."
date: "2021-11-12T16:30:00+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["tomcat"]
image: "/blog/media/2022/01/tomcat.png"
tags: ["Tomcat", "SSL/TLS"]
---

To enable HTTP/2 in Tomcat, add one line, `<UpgradeProtocol className="org.apache.coyote.http2.Http2Protocol" />`, inside the SSL connector in `conf/server.xml` and restart Tomcat. This works on Tomcat 8.5 and newer.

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
<Connector port="443" protocol="org.apache.coyote.http11.Http11NioProtocol"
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

**NOTE:** Older examples use `Http11AprProtocol`. That connector was removed in Tomcat 10.1, and there the log shows `ClassNotFoundException: org.apache.coyote.http11.Http11AprProtocol`. Use `Http11NioProtocol` as above.

If your `cert.pem` already has the whole chain in it, leave out the `certificateChainFile` line.

If you are using a custom port for SSL/TLS make sure to change 443 port, and if your certificate files are not in the conf folder, make sure to update the file path of .pem files.

2. Save the changes and restart Tomcat server:

```
./shutdown.sh
./startup.sh
```

---

## Check that HTTP/2 works

```
curl -skI --http2 -o /dev/null -w "%{http_version}\n" https://localhost/
```

It prints `2` when HTTP/2 is on. In the Tomcat log, `logs/catalina.*.log`, you will also find a line that ends with:

```
connector has been configured to support negotiation to [h2] via ALPN
```

Browsers use HTTP/2 only over HTTPS, so the plain connector on port 8080 stays on HTTP/1.1.
