---
title: "Postfix Configuration settings to prevent incoming SPAM"
description: "In this post, I'll share the configuration file I use for Postfix installations and highlight some of the directives I use to combat incoming SPAM. If you want…"
date: "2022-05-24T12:02:00+00:00"
updated: "2022-04-15T12:04:19+00:00"
categories: ["linux"]
tags: ["Postfix", "Spam"]
image: "/blog/media/2022/04/MobaXterm_Personal_20.3_ByCOPcuqOk.png"
---

In this post, I’ll share the configuration file I use for [Postfix](http://www.postfix.org/) installations and highlight some of the directives I use to combat incoming SPAM. If you want to use it, go ahead.

```
nano /etc/postfix/main.cf
```

![](/blog/media/2022/04/MobaXterm_Personal_20.3_ByCOPcuqOk-1024x690.png)

*nano /etc/postfix/main.cf*

<table><tbody><tr><td><strong>smtpd_helo_required = yes</strong></td><td>Require that a remote SMTP client introduces itself with the HELO or EHLO command before sending the MAIL command.</td></tr><tr><td><strong>smtpd_delay_reject = yes</strong></td><td>Log recipient address information when rejecting a client name/address or sender address.</td></tr><tr><td><strong>strict_rfc821_envelopes = yes</strong></td><td>Require that addresses received in SMTP MAIL FROM and RCPT TO commands are enclosed with &lt;&gt;, and that those addresses do not contain RFC 822 style comments or phrases.</td></tr></tbody></table>

### smtpd_recipient_restrictions

I also use the following access restrictions that the Postfix SMTP server applies in the context of the RCPT TO command:

<table><tbody><tr><td><strong>reject_invalid_helo_hostname</strong></td><td>Reject requests when the HELO or EHLO hostname is malformed.</td></tr><tr><td><strong>warn_if_reject reject_unknown_helo_hostname</strong></td><td>Reject requests when the HELO or EHLO hostname has no A / MX record.</td></tr><tr><td><strong>warn_if_reject reject_non_fqdn_helo_hostname</strong></td><td>Reject request when the HELO or EHLO hostname is not in fully-qualified domain or address literal form.</td></tr><tr><td><strong><strong>warn_if_reject reject_unknown_reverse_client_hostname</strong></strong></td><td>Reject requests when the client IP address has no address.</td></tr><tr><td><strong>reject_unknown_sender_domain</strong></td><td>Reject requests when Postfix is not final destination for the sender address, and the MAIL FROM domain has no MX / A record.</td></tr><tr><td><strong>reject_unknown_recipient_domain</strong></td><td>Reject requests when Postfix is not final destination for the recipient domain, and the RCPT TO domain has no MX / A record.</td></tr><tr><td><strong>reject_non_fqdn_sender</strong></td><td>Reject requests when the MAIL FROM address is not an FQDN.</td></tr><tr><td><strong>reject_non_fqdn_recipient</strong></td><td>Reject requests when the RCPT TO address is not an FQDN.</td></tr></tbody></table>

---

### Postfix Configuration file example
