---
title: "Generate new email password via SSH on a cPanel server to stop outgoing SPAM emails"
description: "Here is a one-liner command that will allow you to generate a new random password for an email account. Simply change the email address and hit enter. You…"
date: "2023-03-10T12:56:10+00:00"
updated: "2023-02-10T13:05:18+00:00"
categories: ["cp"]
image: "/blog/media/2023/02/chrome_ZcOS804mSl.png"
tags: ["Email", "Spam", "SSH"]
---

Here is a one-liner command that will allow you to generate a new random password for an email account. Simply change the email address and hit enter.

```
email=stefan@pejcic.rs ; uapi --user="$(/scripts/whoowns ${email#*@})"  Email passwd_pop email="${email%@*}" password="$(tr -dc 'A-Za-z0-9<=>?@[]\#)(' < /dev/urandom | head -c 64 | xargs)" domain="${email#*@}"
```

You can also restart Exim and Dovecot services by adding the following code to the command because changing the email password doesn’t end any open sessions with the mail server, allowing them to continue sending emails:

```
; /scripts/restartsrv_dovecot ; /scripts/restartsrv_exim
```

to also remove ALL emails in the mail queue that are from the email you are changing the password for, add:

```
; exim -bp|grep "$email"| awk {'print $3'}| xargs exim -Mrm
```
