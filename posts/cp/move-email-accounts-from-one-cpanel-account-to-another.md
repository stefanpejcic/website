---
title: "Move email accounts from one cPanel account to another"
description: "Move email accounts with all their messages between two cPanel accounts: copy the mail folders with File Manager or FTP, or sync them over IMAP with imapsync."
date: "2022-05-19T15:28:00+00:00"
updated: "2022-04-29T15:53:30+00:00"
categories: ["cp"]
image: "/blog/media/2022/04/chrome_Etcm9oDiSv.png"
tags: ["Email"]
---

Moving email accounts along with all emails from one cPanel to another can be done in two ways:

1. **IMAPSync** – you need access to a terminal and passwords for email accounts
2. **FTP** (File Manager) – you need access to FTP or cPanel File Manager on both cPanels

---

## Migrating email accounts from one cPanel to another using cPanel File Manager

I recommend this option for non-tech users as all you are doing is creating new email accounts and then copying emails to them.

**Step 1.** Create a new email account on the new server

On the new cPanel server navigate to Email accounts and create all the email accounts that you wish to migrate. If you don’t know the passwords, but want to keep them the same as on the old host, then just set a random password now, and later in step 4. you can copy the old password from the old cpanel.

![](/blog/media/2022/04/image-131.png)

---

**Step 2.** Download emails from the old server

In cPanel emails are stored for each account under mail/DOMAIN/EMAILACCOUNT, for example, emails for account info@administrator.pejcic.rs are stored under mail/administrator.pejcic.rs/info

To copy those emails, simply open this folder from cPanel File Manager and create an archive from both the **cur** and **new** folders.

![](/blog/media/2022/04/chrome_Etcm9oDiSv.png)

Then download this archive to your computer.

![](/blog/media/2022/04/image-133.png)

---

**Step 3.** Upload files to the new server

Go back to the new server and navigate from File manager to the same directory mail/DOMAIN/EMAILACCOUNT then upload the downloaded archive here.

![](/blog/media/2022/04/image-134.png)

Delete the **cur** and **new** folders

![](/blog/media/2022/04/image-135.png)

then extract the uploaded archive.

![](/blog/media/2022/04/image-136.png)

Once it is done, you will have all the emails from the old server.

---

**Step 4.** (optional) Copy passwords from the old server

Passwords are stored encrypted in cpanel so you cant really see them, but you can copy them. They are stored in mail/DOMAIN/EMAILACCOUNT so if you want to keep all passwords the same, just copy these files from the old server to the new one.

![](/blog/media/2022/04/image-137.png)

---

**Step 5.** Change DNS so that new emails can be received on the new server

A mail exchanger record (MX record) specifies the mail server responsible for accepting email messages on behalf of a domain name. Once we have copied all the emails, we have to point the MX record to the new server, so that new emails get delivered there.

To change MX record, you have to enter the DNS zone of your domain and change this record.

<https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/>

For instructions on how to do this please contact your hosting provider.

---

## Migrating email accounts from one cPanel to another using IMAPsync

imapsync is an **IMAP transfer tool** that can be used to copy emails from one server to another. this tool has to be installed on a Linux server before it is used, but you don’t have to install it on either new or old server. For example, you can install it locally on your Linux OS.

First, install imapsync

```
yum install epel-release
yum install imapsync
```

Then migrate emails using the following command:

```
imapsync --host1 'mail.server1.com'  \
	   --user1 'email@domain.com' 	    \
	   --password1 'password'  	    \
	   --ssl1			    \
	   --host2 'mail.server2.com'   \
	   --user2 'email@domain.com'	    \
	   --password2 'password'  \
	   --ssl2
```

Replace information per your need:

<table><tbody><tr><td>mail.server1.com</td><td>OLD SERVER</td></tr><tr><td>mail.server2.com</td><td>NEW SERVER</td></tr><tr><td>email@domain.com</td><td>EMAIL ADDRESS</td></tr><tr><td>password</td><td>EMAIL PASSWORD</td></tr></tbody></table>

And run the command in the terminal. It will go through all folders and copy all emails one by one.

---
