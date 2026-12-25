---
title: "🚨 cPanel information disclosure via env.cgi file"
description: "The env.cgi file on cPanel showed logged-in users their password and security token in plain text. How the leak worked and how to check that your server is fixed."
date: "2022-04-05T10:29:16+00:00"
updated: "2026-12-25T12:50:16+01:00"
categories: ["cp", "linux", "security"]
tags: ["Security"]
image: "/blog/media/2022/03/image-41.png"
---

<aside class="old-notice" role="note">
<p><strong>Update, December 2026: fixed.</strong> cPanel solved this in newer versions and the problem no longer exists. They didn't react right away when I wrote about it in 2022.</p>
<p>It was fixed on top of all the CVEs they had to patch in the last year, for example the login bypass <a href="https://support.cpanel.net/hc/en-us/articles/40073787579671-Security-CVE-2026-41940">CVE-2026-41940</a> in April and <a href="https://docs.cpanel.net/changelogs/136-change-log/">CVE-2026-29201, CVE-2026-29202 and CVE-2026-29203</a> in May. If your cPanel is old, update it. The rest of the post is as I wrote it in 2022.</p>
</aside>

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

In 2022 I also asked on the cPanel forum: [What's the purpose of ../backend/env.cgi](https://support.cpanel.net/hc/en-us/community/posts/19161968275223-What-s-the-purpose-of-backend-env-cgi).

## Check your server

See if the file is still there:

```bash
ls -l /usr/local/cpanel/base/backend/env.cgi
```

"No such file or directory" means that there is nothing to open. If the file exists, update cPanel and check again:

```bash
/scripts/upcp
```
