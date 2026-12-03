---
title: "cPanel information disclosure via env.cgi file"
description: "An env.cgi file on cPanel showed every logged-in user the cPanel password and security token from the CGI environment. How the leak works and how to check."
date: "2022-04-05T10:29:16+00:00"
categories: ["cp", "linux"]
tags: ["Security"]
image: "/blog/media/2022/03/image-41.png"
---

[CGI Environment Variables](http://www.cgi101.com/book/ch3/text.html) are used to display information when debugging applications or to pass that information to another script. If you search google for “env.cgi” you will find thousands of files that disclose sensitive information to the public, one example is: <http://staff.washington.edu/ken/env.cgi>

File /backend/env.cgi is accessible to any logged-in cPanel user and displays information such as cpanel username, password, and cp_security_token.

![](/blog/media/2022/03/image-41.png)

It’s a simple file that displays all environment variables:

```
foreach my $env ( sort keys %ENV ) {
    print "${env} = $ENV{$env}\n";
}
```

---

Because the fie is only visible to logged-in users, how can it be misused?

1. Phishing emails sent to a logged-in cpanel user that will open this file from the user side and send sensitive information to the attacker
2. Information can be [accidentally disclosed](https://wpxss.com/wp-admin/what-is-data-breach-information-disclosure-and-how-to-prevent-wordpress-information-disclosure/) when making video tutorials (streaming)

The real question is why this file was put into production on cPanel. Is it a leftover of cPanel developers’ testing, or does it actually serve a purpose? I don’t see anything malfunctioning inside WHM or cPanel after removing the file, thus it appears that is just a leftover file..

---

**UPDATE:** I’ve opened a new thread on cpanel.net forums: [What’s the purpose of ../backend/env.cgi](https://forums.cpanel.net/threads/whats-the-purpose-of-backend-env-cgi.699829/#post-2915421) and hopefully I’ll have more information soon. 🙂
