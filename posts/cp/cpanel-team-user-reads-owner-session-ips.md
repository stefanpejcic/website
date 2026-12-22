---
title: "cPanel information disclosure: a team user can read the owner account's session IP addresses"
description: "The UAPI ActiveSessions::list_active_sessions has no feature gate, so a low-privilege cPanel team user can read the owner account's session IPs, including the IPs an administrator logged in from. How to reproduce and check."
date: "2026-12-25T11:00:00+01:00"
categories: ["cp", "linux"]
tags: ["Security", "cPanel"]
image: "/blog/media/2026/12/meridian-active-sessions.png"
---

While reviewing cPanel & WHM v138 I found that a low-privilege team user can read the owner account's active sessions, including the IP addresses and times an administrator logged into the account with WHM's "Switch to User". This is an information disclosure, not an account takeover, so I rate it low-to-medium, but a team sub-user should not be able to see an administrator's management IPs. I reproduced it on two independent servers, on Jupiter and on a custom theme, so it is not tied to any one theme.

## The function

cPanel ships a UAPI function `ActiveSessions::list_active_sessions`, backed by the admin module `/usr/local/cpanel/Cpanel/Admin/Modules/Cpanel/meridian_sessions.pm` (it arrives with the Meridian package). It returns, for the account, every active session with its IP address, last-active time, 2FA status, login theme, and an `is_possessed` flag that is set when the session is an administrator who used "Switch to User" / log-in-as into the account.

The admin module scopes the result only by the caller's account name, with no team scoping:

```perl
my $username = $self->get_caller_username();      # the OWNER, even for a team user
my @session_files = grep { m/^\Q$username\E:/ && !m/\.lock$/ } readdir($dh);
...
next unless ( $data->{user} // '' ) eq $username;
```

Two things turn that into a disclosure:

1. **No feature gate.** The UAPI entry has no `needs_feature`, so even a team sub-user with no account-management feature can call it. Compare the Team module: `Team::list_team` correctly refuses a team user with "You do not have the feature team_manager". `ActiveSessions` has no such guard, so it leaks exactly where the Team module stops.
2. **A team user resolves to the owner.** A cPanel team user authenticates under the owner account, so `get_caller_username()` returns the owner, and the module hands the owner's sessions to the team user.

In practice a team user does not see their own or other team users' sessions (those carry a different `user` field). What they see is the owner account's sessions, and the rows that match are the administrator's possessed "Switch to User" logins, with the IP and time of each. That is the most sensitive row of all, visible to the least-privileged user on the account.

## What it looks like in the interface

The Meridian theme surfaces this list in its Security hub, under the Advanced tab. Logged in as a plain team user, every "Recently Active Sessions" row is labelled "Managed" (a possessed session) and shows the administrator's IP:

![Meridian Security hub, Advanced tab, Recently Active Sessions list showing four sessions each labelled Managed, with their IP addresses blurred, as seen by a low-privilege team user](/blog/media/2026/12/meridian-active-sessions.png)

Jupiter has no screen for this, but as the next section shows, the data is still one UAPI call away from any session.

## Reproducing it over UAPI

Log in as a low-privilege team user and call the function:

```bash
# 1) log in as the team user, keep the cookie jar, grab the security token
curl -sk -c /tmp/j "https://SERVER:2083/login/?login_only=1" \
  --data-urlencode 'user=teamuser@ownerdomain.tld' \
  --data-urlencode 'pass=THEPASSWORD'
# -> {"status":1,"security_token":"/cpsessXXXX", ...}

# 2) call the session list as that team user
curl -sk -b /tmp/j \
  "https://SERVER:2083/cpsessXXXX/execute/ActiveSessions/list_active_sessions"
```

The response, with the IP addresses replaced by the documentation range here:

```json
{
  "status": 1,
  "data": [
    { "ip_address": "203.0.113.10", "is_possessed": 1, "last_active": 1797950402,
      "tfa_verified": 0, "login_theme": "cpanel-apf", "is_current": 0 },
    { "ip_address": "203.0.113.10", "is_possessed": 1, "last_active": 1797950280,
      "tfa_verified": 0, "login_theme": "cpanel-apf", "is_current": 0 },
    { "ip_address": "198.51.100.7", "is_possessed": 1, "last_active": 1797872552,
      "tfa_verified": 0, "login_theme": "cpanel-apf", "is_current": 0 }
  ],
  "errors": null
}
```

Every row is `is_possessed: 1` and `is_current: 0`: a team user, who created none of these sessions, is reading the IP and time of each administrator log-in-as into the owner account. On the server above the account used a custom theme (`cpanel-apf`) and the call still returned the data; I also reproduced it with the account on Jupiter. Only the UI surface is Meridian-specific, the backend is not.

## How to check your own server

Confirm the admin module does no team scoping:

```bash
grep -n 'team\|get_caller_username' \
  /usr/local/cpanel/Cpanel/Admin/Modules/Cpanel/meridian_sessions.pm
```

You should see it filter only on `get_caller_username()`, with no team check. Then run the two `curl` calls above as a team user: if the `data` array lists sessions the team user did not create, with `ip_address` populated, the server is affected.

## Severity and the fix

This is a confidentiality issue: a lower-trust team user learns the administrator's management IPs, the 2FA state of those sessions, and when the account was accessed. It is not privilege escalation, and the neighbouring Team module is correctly feature-gated, so the fix is to give `ActiveSessions::list_active_sessions` the same treatment: a `needs_feature` gate, and for team users either hide the owner's sessions or scope the list to the caller's own session.

There is no supported per-account toggle for this, so until cPanel changes it, the only lever you have is how many team users you hand out and how much you trust them. I have reported it to cPanel. Mask real IP addresses in any screenshots or logs before you share them.

To verify a fix once it ships, call `list_active_sessions` as a team user again and confirm it no longer returns the owner's sessions.

## The same gap in other functions

cPanel gates a team user's access per UAPI function, mostly through a feature check inside each function. That works for most of the account: as the same low-privilege team user I was refused by `Mysql/*` ("You do not have the feature mysql"), and likewise by the API-tokens, PGP, backups, File Manager, DNSSEC, WP Toolkit and Sitejet functions. The problem is that `ActiveSessions::list_active_sessions` is not the only function that forgot the check. A few more `list`/`get` functions return the owner account's data to a team user that holds no matching privilege:

| Function | What it returns to an unprivileged team user |
|---|---|
| `Ftp/list_ftp` | the account's FTP accounts (username and home directory), while `Features/has_feature?name=ftp` reports the team user does not have FTP |
| `LastLogin/get_last_or_current_logged_in_ip` | a login IP for the account (this one is core cPanel, not the Meridian package) |
| `Variables/get_user_information` | the owner/reseller name, the account IP, the plan, the home directory, and the contact email if one is set |
| `TwoFactorAuth/get_user_configuration` | whether the account has two-factor authentication enabled |

The FTP one is the clearest: listing FTP accounts should need the `ftp` feature the same way adding or deleting them does, but the list function skips it. The last-login IP is the same class of leak as the session list. The 2FA flag is minor on its own, but together with the session list's `tfa_verified` it tells a team user whether 2FA actually protects the account.

Reproducing the FTP one, as a team user with no FTP feature:

```bash
curl -sk -b /tmp/j \
  "https://SERVER:2083/cpsessXXXX/execute/Ftp/list_ftp"
# -> status 1, a list of the account's FTP users and home directories
```

None of this is privilege escalation, and I did not test any write function (I did not want to change the account), but the write side of the same no-feature set is worth cPanel auditing too. The fix is the same in every case: give these `list`/`get` functions the feature gate their own module's management functions already enforce, so a team user without a feature cannot read that feature's data.
