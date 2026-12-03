---
title: "Migrate email accounts between cPanel servers manually"
description: "Where cPanel stores mail and mailbox metadata, and how to move a domain's mailboxes, passwords and quotas to another account or server by copying two folders."
date: "2021-01-18T18:34:49+00:00"
updated: "2021-01-24T19:18:06+00:00"
categories: ["cp"]
tags: ["Email"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

The mail for an individual cPanel account is stored in `/home/$username/mail/$domain/$mailbox/`, while metadata for the account (mailbox passwords and quotas) is stored in `/home/$username/etc/$domain/`.

For migrating a full domain to another account or server, copying these two folders and fixing their ownerships is sufficient to enact the migration. In addition, there are a few bonus files to look at:

- `/home/$username/.autorespond*`
- `/home/$username/.spamassassin*`
- `/home/$username/.sqmail*`
- `/home/$username/.cphorde/`
- `/etc/valiases/$domain`

These are, respectively, autoresponders, [SpamAssassin](https://spamassassin.apache.org/) settings, [SquirrelMail](https://squirrelmail.org/) settings, [horde](https://www.horde.org/) settings, and forwarders. Each of these metadata files will add to the completeness of your mail migration, making a smoother experience for the clients when they start using the new server.
