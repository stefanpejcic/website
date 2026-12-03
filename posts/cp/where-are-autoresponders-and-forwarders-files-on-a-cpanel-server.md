---
title: "Where cPanel stores autoresponder and forwarder files"
description: "cPanel keeps every domain's forwarders and autoresponders in one /etc/valiases file. What each line in that file means and how to read it for a domain."
date: "2022-02-12T13:43:00+00:00"
updated: "2022-06-20T13:40:15+00:00"
categories: ["cp"]
tags: ["Email"]
image: "/blog/media/2022/01/image-16.png"
---

On cPanel servers user forwarders and autoresponders are located in the  **/etc/valiases/** directory and separate for each domain (Forwarders and autoresponders for all email addresses under domain example.net are located in the /etc/valiases/example.net file).

Here is an example file:

```
cat /etc/valiases/example.net
```

![](/blog/media/2022/01/image-16.png)

In our example:
– the first line is a forwarder from one email address to another
– the second line is a forwarder from stefan@example.com to a file (PHP script) and an autoresponder for the same address
– the last line is the default action for unrouted emails. In this case, the “No such person at this address.” message will be sent back.

You can also check forwarders/autoresponders by accessing the user’s cPanel account.

For individual email filters check this guide: [Where are individual email filter files on a cPanel server](/blog/?p=8936)
