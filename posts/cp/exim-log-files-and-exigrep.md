---
title: "Exim log files and exigrep: read the logs on cPanel"
description: "Where Exim logs delivered, rejected and failed emails on cPanel, how exigrep returns whole message entries unlike grep, and what every log flag and field means."
date: "2021-08-29T13:36:11+00:00"
categories: ["cp", "linux"]
tags: ["Exim", "Logs", "Email"]
image: "/blog/media/2021/08/Exim.jpg"
---

- **/var/log/exim_mainlog** – logs every email that is processed by Exim
- **/var/log/exim_rejectlog** information about all rejected emails
- **/var/log/exim_paniclog** error related to Exim itself

Exim has it’s own version of grep: exigrep

exigrep vs grep? Exigrep returns complete entries and grep returns only single lines.

Here is an example of an email that was delivered.

```
# exigrep paypal.co.uk /var/log/exim_mainlog
2020-02-09 10:31:43 1j0jsN-0002hA-Li <= service@paypal.co.uk T="Notification of Payment Received" for sales@example.net
2020-02-09 10:31:43 1j0jsN-0002hA-Li => sales  R=virtual_user T=dovecot_virtual_delivery
2020-02-09 10:31:43 1j0jsN-0002hA-Li Completed
```

- 10:31:43 – timestamp
- 1j0jsN-0002hA-Li – **Exim ID**
- *&lt;= service@paypal.co.uk* – incoming email from service@paypal.co.uk
- “Notification of Payment Received” – subject
- *sales@example.net* – recipent
- R=virtual_user T=dovecot_virtual_delivery – delivered to local user
- Completed – 🙂

## Status indicators

Status indicators tell us where the email came from and where it is going to (outgoing, incoming, filter, forwarder..)

<table><tbody><tr><td>&lt;=</td><td>incoming email</td></tr><tr><td>=&gt;</td><td>outgoing email</td></tr><tr><td>-&gt;</td><td>additional address in the same delivery</td></tr><tr><td>*&gt;</td><td>delivery suppressed by -N</td></tr><tr><td>**</td><td>delivery failed – address bounced</td></tr><tr><td>==</td><td>delivery deferred – temporary problem</td></tr></tbody></table>

## Router and transport

Router and transport specify where the email was delivered (user on the same server, remote server..)

- R=virtual_user – user on the same server (delivered by Dovecot)
- R=lookuphost – user on remote server (delivered by Exim)
- R=central_filter – matched a filter rule created by the cPanel user

## Other field identifiers

<table><tbody><tr><td>A</td><td>authenticator name (ID is optional)</td></tr><tr><td>C</td><td>SMTP confirmation on delivery</td></tr><tr><td>CV</td><td>certificate validation status</td></tr><tr><td>D</td><td>duration</td></tr><tr><td>DT</td><td>delivery time – time taken to deliver the email</td></tr><tr><td>F</td><td>from – sender address</td></tr><tr><td>H</td><td>hostname an IP address</td></tr><tr><td>I</td><td>interface used</td></tr><tr><td>ID</td><td>message ID for the incoming messages</td></tr><tr><td>P</td><td>protocol used for incoming and return path for outgoing</td></tr><tr><td>QT</td><td>time spent in queue so far for outgoing and completed</td></tr><tr><td>R</td><td>router name for outgoing and reference for incoming</td></tr><tr><td>S</td><td>size of the message</td></tr><tr><td>ST</td><td>shadow transport time</td></tr><tr><td>T</td><td>topic on incoming and transport name on outgoing</td></tr><tr><td>U</td><td>identity of the local user or RFC 1413</td></tr><tr><td>X</td><td>TLC cypher suite</td></tr></tbody></table>
