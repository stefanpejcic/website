---
title: "Configure smtp2go email relay on WHM/cPanel"
description: "Send all outgoing email from a cPanel server through smtp2go's free relay: create the account, set the smarthost in WHM Exim configuration and test delivery."
date: "2022-10-26T09:59:00+00:00"
updated: "2022-10-24T10:01:40+00:00"
categories: ["cp"]
image: "/blog/media/2022/10/email-smtp2go-cpanel-test.png"
tags: ["Email", "WHM", "Exim", "SMTP"]
---

In this guide, I will set up an email relay on WHM/cPanel to smtp2go.com

 I choose [smtp2go](https://www.smtp2go.com/) to register for free mail relay service because their free plan supports:

- 5 domains
- 1,000 emails/day

---

## Register on smtp2go

Register for a free account on smtp2go and after activating the account navigate to **Settings &gt; SMTP Users** and create a new user that will be used for sending emails.

![](/blog/media/2022/10/image-21-1024x499.png)

Save those login details for the next step.

Under **Settings &gt; Verified Senders** add your domain or email address from which the emails will be sent:

![](/blog/media/2022/10/image-27-1024x452.png)

If you selected a single email address, click on the verification link sent to it:

![](/blog/media/2022/10/image-28.png)

---

## Configure Email Relay on WHM/cPanel

Go to **WHM** &gt; **Service Configuration** &gt; **Exim Configuration Manager** &gt; **Advanced Editor**

![](/blog/media/2022/10/image-20-1024x662.png)

Find **Section: AUTH** and add the following:

```
mail_login:
driver = plaintext
public_name = LOGIN
client_send = :UserRelay:PasswdRelay
```

**UserRelay** is the username and **PasswdRelay** is the password created in step 1 on smtp2go.

![](/blog/media/2022/10/image-22.png)

Find **Section: POSTMAILCOUNT** or **Section: ROUTERSTART** and edit only one of them!

```
remoteserver_route:
driver = manualroute
transport = mail_smtp
domains = !+local_domains
route_list = * mail.smtp2go.com::587 randomize byname
```

![](/blog/media/2022/10/image-23.png)

Find **Section: TRANSPORTSTART** and in it add:

```
mail_smtp:
driver = smtp
hosts_require_auth = *
tls_tempfail_tryclear = true
headers_add = X-AuthUser: ${if match {$authenticated_id}{.*@.*}\
{$authenticated_id} {${if match {$authenticated_id}{.+}\
{$authenticated_id@$primary_hostname}{$authenticated_id}}}}
```

![](/blog/media/2022/10/image-24.png)

After adding all the information, don’t forget to click on the **Save** button at the bottom and if the Exim server resets successfully, you have configured Email Relay and can check sending and receiving emails via the Relay system.

![](/blog/media/2022/10/chrome_3ZaRv1Fwc2.png)

---

## Test (and retest) emails

Create a new email account and test sending emails from it:

![](/blog/media/2022/10/image-30.png)

If everything is okay you will receive the email via smtpservice.net

![](/blog/media/2022/10/email-smtp2go-cpanel-test.png)

---

## Change Exim retry interval (optional)

I recommend changing the Exim delivery retry interval under **Section: RETRYSTART**

```
* data_4xx F,4h,1m
* rcpt_4xx F,4h,1m
* timeout F,4h,1m
* refused F,1h,5m
* lost_connection F,1h,1m
* * F,6h,5m
```

![](/blog/media/2022/10/image-31.png)

Edit /etc/default/exim or /etc/sysconfig/exim and set:

```
QUEUE= 60s
```

Change the maximum number of concurrent users in the queue in/etc/exim.conf

```
queue_run_max = 50
```

and restart Exim to apply changes.
