---
title: "cPanel Jupiter logs the account password in access_log when changepass runs over GET"
description: "The Jupiter changepass page accepts the old and new password in the query string, so a GET request writes both in cleartext to cPanel's access_log. How to reproduce and check it."
date: "2026-12-25T10:00:00+01:00"
categories: ["cp", "linux"]
tags: ["Security", "cPanel"]
---

The Jupiter "Change Password" page in cPanel reads the old and new password from the request without checking the HTTP method. If the request arrives as a GET, both passwords sit in the query string, and cPanel writes the whole URL to its `access_log` in cleartext. I confirmed this on cPanel & WHM v138 and the newer Meridian theme already fixes it, so this is a low-severity, worth-reporting note rather than a live hole.

## Where it comes from

The template is `/usr/local/cpanel/base/frontend/jupiter/passwd/changepass.html.tt`. It pulls the two password fields straight out of `RAW_FORM` and calls the password change:

```
SET passwd_change_password = Api2.exec("Passwd", "change_password", {
    "enabledigest" => FORM.item('enabledigest'),
    "oldpass"      => RAW_FORM.item('oldpass'),
    "enablemysql"  => FORM.item('enablemysql'),
    "newpass"      => RAW_FORM.item('newpass')
});
```

In Template Toolkit, `RAW_FORM` (like `FORM`) merges the query string and the request body, so it does not care whether the values came in over POST or GET. There is no check that the method is POST and no check that the credential names are absent from the query string. The normal in-browser form submits over POST, but nothing stops the same page from being driven over GET.

## Reproducing it

Inside a valid cPanel session (so the URL already carries the `cpsessNNNN` security token), this request is accepted and acted on:

```
GET /cpsessXXXX/frontend/jupiter/passwd/changepass.html?oldpass=OLD&newpass=NEW
```

cPanel runs the password change and, with the wrong current password, answers with "The password that you entered is incorrect." Then look at the server log:

```bash
grep 'changepass.html?.*pass' /usr/local/cpanel/logs/access_log
```

The line is there, with both values in the clear:

```
127.0.0.1 - user [.../...] "GET /cpsessXXXX/frontend/jupiter/passwd/changepass.html?oldpass=OLD&newpass=NEW HTTP/1.1" 200 0 ...
```

The same change sent as a POST body does **not** appear in the log. I tested both with throwaway values against a live v138 box; the account's real password was never touched.

## Why this is only low severity

This is not a request an attacker can simply trick a victim into opening. To change the password, the GET needs all three of:

1. a logged-in session,
2. that session's current `cpsessNNNN` token in the URL, which is different per session, and
3. the correct **current** password.

Anyone who already has the current password can just log in (2FA permitting), so the request itself grants nothing new. The real problem is exposure after the fact: `access_log` is `root`-only (`0600`), but those logs routinely leave the box, in backups, in log shipping to a central collector, or through a proxy in front of cpsrvd, and the password sits in the URL in browser history too. A password that reaches a log should be treated as compromised.

So the practical risk is a credential that leaks through log handling, not remote account takeover.

## What Meridian does instead

The newer Meridian theme rewrote this path. Its `passwd/changepass.html.tt` refuses anything but POST and explicitly rejects a request that carries `oldpass` or `newpass` in the query string, with the reasoning spelled out in the template itself: the credentials "would land in the cpsrvd access log, any proxy in front of it, and the browser's history. Refuse rather than sanitise." That is exactly the fix Jupiter needs, so this is already solved on one of the two shipped themes.

## How to check and limit the exposure on your server

Scan your current and rotated logs for any credentials that already leaked over GET:

```bash
grep -rEl 'changepass\.html\?[^ ]*(old|new)pass=' /usr/local/cpanel/logs/access_log* 2>/dev/null
```

If anything turns up, rotate those accounts' passwords and treat the stored/shipped copies of those logs as sensitive. There is no supported toggle to force POST-only on the Jupiter template, so the useful hardening is on the log side: keep `/usr/local/cpanel/logs` locked down, and make sure whatever ships or backs up those logs treats them as secrets. If you maintain your own copy of the theme, you can mirror Meridian and bail out when `REQUEST_METHOD` is not `POST` or when the query string contains the credential names.

To confirm your own box is affected, send a throwaway GET with a wrong `oldpass` through an active session and grep the access log for it: if the line shows up with your query string, the server logs the password.
