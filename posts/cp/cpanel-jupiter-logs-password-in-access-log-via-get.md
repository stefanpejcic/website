---
title: "🚨 cPanel Jupiter logs the account password in access_log when changepass runs over GET"
description: "The Jupiter Change Password page in cPanel also accepts a GET request, so the old and new password end up in access_log in plain text. How to check your logs."
date: "2026-11-15T10:00:00+01:00"
categories: ["cp", "linux", "security"]
tags: ["Security", "cPanel"]
---

The "Change Password" page of the cPanel Jupiter theme doesn't check if the request is POST or GET. When it is GET, the old and the new password are in the URL, and cPanel writes the whole URL to `access_log` in plain text.

I confirmed it on cPanel & WHM v138. The normal form uses POST, so this doesn't happen when a user changes the password in the browser. The severity is low, but it is easy to check.

## Where the problem is

In `/usr/local/cpanel/base/frontend/jupiter/passwd/changepass.html.tt`:

```
SET passwd_change_password = Api2.exec("Passwd", "change_password", {
    "enabledigest" => FORM.item('enabledigest'),
    "oldpass"      => RAW_FORM.item('oldpass'),
    "enablemysql"  => FORM.item('enablemysql'),
    "newpass"      => RAW_FORM.item('newpass')
});
```

`RAW_FORM` contains values from both the URL and the request body, and nothing in the template checks the method.

## How to reproduce it

Open this in a logged-in cPanel session, with a wrong old password so that nothing is changed:

```
GET /cpsessXXXX/frontend/jupiter/passwd/changepass.html?oldpass=OLD&newpass=NEW
```

cPanel answers "The password that you entered is incorrect." Then look at the log:

```bash
grep 'changepass.html?.*pass' /usr/local/cpanel/logs/access_log
```

Both values are there:

```
127.0.0.1 - user [.../...] "GET /cpsessXXXX/frontend/jupiter/passwd/changepass.html?oldpass=OLD&newpass=NEW HTTP/1.1" 200 0 ...
```

The same request sent as POST doesn't leave the passwords in the log.

## Why the severity is low

An attacker can't just send a link to the victim. The request needs a logged-in session, its `cpsess` token and the correct current password. Whoever has all that doesn't need this bug.

The problem is where the password goes later. Only `root` can read `access_log`, but logs are copied to backups and central log servers, and the URL also stays in the browser history and in the log of any proxy in front of cPanel.

## Meridian already has the fix

The newer Meridian theme accepts only POST on this page and refuses a request with `oldpass` or `newpass` in the URL. Jupiter needs the same check.

## Check your logs

This lists the log files that already contain passwords:

```bash
grep -rEl 'changepass\.html\?[^ ]*(old|new)pass=' /usr/local/cpanel/logs/access_log* 2>/dev/null
```

If it finds something:

1. Change the passwords of those accounts.
2. Treat every copy of those logs, backups included, as sensitive.

There is no cPanel option that makes this page POST only. If you have your own copy of the theme, you can add the check from Meridian: stop when `REQUEST_METHOD` is not `POST`, or when the URL contains the password fields.
