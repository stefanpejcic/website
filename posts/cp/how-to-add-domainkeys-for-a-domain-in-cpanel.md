---
title: "How to add Domainkeys for a Domain in cPanel"
description: "“DomainKeys” is an anti-spam software application that uses a public key, cryptography to authenticate the sender’s domain. cPanel offers a installer…"
date: "2021-01-13T06:24:00+00:00"
updated: "2021-02-13T06:26:09+00:00"
categories: ["cp"]
tags: ["cp", "cpanel", "domain", "domainkeys"]
image: "/blog/media/2021/01/what-is-cpanel.png"
---

“DomainKeys” is an anti-spam software application that uses a public key, cryptography to authenticate the sender’s domain. cPanel offers a installer script “domain_keys_installer” using which the DomainKeys can be created and added automatically for a domain.

By default the DomainKeys is not added when the account is created on the server, it has to be added manually. SSH to your server and execute:

```
/usr/local/cpanel/bin/domain_keys_installer <username>
```

where, &lt;username&gt; is the username of the domain.

The DomainKey is automatically added in the DNS zone file of the domain located at /var/named/domainname.db file. To add DomainKeys for the existing domains, use the following script

```
for i in `cat /etc/trueuserdomains | awk ‘{print $2}’`
do
/usr/local/cpanel/bin/domain_keys_installer $i;
done;
```

NOTE: If you are using a 3rd party name servers for your domain, you will have to add the DomainKeys in the DNS zone of your domain created on their servers.
