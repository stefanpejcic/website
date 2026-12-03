---
title: "Exim SSL_accept error: SSL23_GET_CLIENT_HELLO unknown protocol"
seo_title: "Fix SSL23_GET_CLIENT_HELLO unknown protocol in Exim"
description: "Old Outlook clients fail to connect to cPanel mail with SSL23_GET_CLIENT_HELLO: unknown protocol. Why it happens and how to allow TLS 1.0/1.1 in Exim if needed."
date: "2022-06-08T09:28:00+00:00"
updated: "2022-05-09T09:29:53+00:00"
categories: ["cp"]
tags: ["SSL/TLS", "Exim", "Email"]
image: "/blog/media/2022/05/image-20.png"
---

A lot of Web Hosting providers only allow newer versions of TLS ciphers to be used, so only will be available:

```
+no_sslv2 +no_sslv3
```

This is good security practice and should be followed on every [cPanel setup](/blog/cp/cpanel-installation-and-setup-on-vps/). But if you have clients that use older versions of Outlook that use tlsv1/1.1 this will cause an error when they try to connect to email accounts:

```
SSL Connection has failed.
```

exim_mainlog:

```
exim_mainlog:2022-09-09 18:02:10 SMTP connection from [10.20.30.40]:51785 (TCP/IP connection count = 2)
exim_mainlog:2022-09-09 18:02:10 TLS error on connection from 10-020-030-040.administrator.pejcic.rs (PCx3) [10.20.30.40]:51785 (SSL_accept): error:140760FC:SSL routines:SSL23_GET_CLIENT_HELLO:unknown protocol
exim_mainlog:2022-09-09 18:02:10 SMTP connection from 10-020-030-040.administrator.pejcic.rs (PCx3) [10.20.30.40]:51785 closed by EOF
```

---

## Solution

The recommended solution is for the end-user to update its email client, but if this is not an option, you can enable the use of the older TLS ciphers on cPanel from: **WHM &gt; Service Configuration &gt; Exim Configuration Manager &gt; Advanced Editor**

[![](/blog/media/2022/05/image-20-1024x654.png)](/blog/media/2022/05/image-20.png)

Bear in mind that this is a server-wide setting and will affect all cPanel users.

Possible options:

- `all`
- `allow_unsafe_legacy_renegotiation`
- `cipher_server_preference`
- `dont_insert_empty_fragments`
- `ephemeral_rsa`
- `legacy_server_connect`
- `microsoft_big_sslv3_buffer`
- `microsoft_sess_id_bug`
- `msie_sslv2_rsa_padding`
- `netscape_challenge_bug`
- `netscape_reuse_cipher_change_bug`
- `no_compression`
- `no_session_resumption_on_renegotiation`
- `no_sslv2`
- `no_sslv3`
- `no_ticket`
- `no_tlsv1`
- `no_tlsv1_1`
- `no_tlsv1_2`
- `single_dh_use`
- `single_ecdh_use`
- `ssleay_080_client_dh_bug`
- `sslref2_reuse_cert_type_bug`
- `tls_block_padding_bug`
- `tls_d5_bug`
- `tls_rollback_bug`
