---
title: "Allow and deny access by IP address on Apache"
description: "Allow only certain IP addresses or block one on Apache 2.4 with Require ip and Require not ip, in .htaccess or in the virtual host, with examples to copy."
date: "2020-04-21T20:40:00+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["apache"]
tags: ["Networking", ".htaccess"]
image: "/blog/media/2020/10/htaccess2.png"
---

To allow access only from certain IP addresses on Apache 2.4, put this in the `.htaccess` file or in the virtual host:

```
Require ip 203.0.113.10
```

Everyone else gets **403 Forbidden**. To do the opposite, block one address and let everyone else in:

```
<RequireAll>
    Require all granted
    Require not ip 203.0.113.10
</RequireAll>
```

Replace `203.0.113.10` with the real address.

**NOTE:** [.htaccess files](/blog/cheatsheets/htaccess-cheatsheet/) apply to the folder they are in and to everything below it. For the entire website put the file in the document root. If Apache ignores the file, `AllowOverride` is turned off for that folder. If you can edit the virtual host, put the rules there inside a `<Directory>` block.

## Allow only certain IP addresses

You can write more addresses, whole networks and IPv6:

```
Require ip 203.0.113.10 203.0.113.11
Require ip 192.168.0.0/24
Require ip 2001:db8::/32
```

It is enough that one of the lines matches. You don't need `Require all denied` here, everyone who isn't listed is denied.

## Block an IP address

```
<RequireAll>
    Require all granted
    Require not ip 203.0.113.10
    Require not ip 198.51.100.0/24
</RequireAll>
```

`<RequireAll>` is required. Without it, `Require not ip` gives **500 Internal Server Error**, because a negative rule can't allow access on its own.

## Deny all access

```
Require all denied
```

## Allow access only from the local network

```
Require ip 192.168.0.0/24
Require local
```

`Require local` allows requests from the server itself.

## Block user agents

```
RewriteEngine On
RewriteCond %{HTTP_USER_AGENT} "BadBot|Another Crawler" [NC]
RewriteRule ^ - [F]
```

`[NC]` ignores upper and lower case, `[F]` returns 403.

## Deny access to a file

```
<Files "your-file-name.txt">
    Require all denied
</Files>
```

## Order, Allow and Deny on Apache 2.2

Old examples use these rules:

```
Order deny,allow
Deny from all
Allow from 192.168.0.0/24
```

That is the Apache 2.2 syntax. On 2.4 it works only with the `mod_access_compat` module, so use `Require` and don't mix the two in the same folder.

## Behind Cloudflare or a proxy

When the site is behind a proxy, Apache sees the address of the proxy and not of the visitor. Set up `mod_remoteip` first, otherwise you block or allow everyone at once.

## Check the rules

Open the site from an allowed and from a blocked address, or look only at the response code:

```
curl -I https://example.com/
```

A blocked address gets `403`. If you get `500`, the reason is in the Apache error log.
