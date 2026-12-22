---
title: "🚨 cPanel broken access control: team users read and change owner account data through ungated UAPI functions"
description: "A cPanel team user with no privileges can read and even change the owner account's data through UAPI functions that skip their feature check: active session IPs, FTP accounts, the last-login IP, account info, 2FA status, and an FTP quota write."
date: "2026-12-25T11:00:00+01:00"
categories: ["cp", "linux"]
tags: ["Security", "cPanel"]
image: "/blog/media/2026/12/meridian-active-sessions.png"
---

While reviewing cPanel & WHM v138 I found that a low-privilege team user can read, and in one case change, the owner account's data through UAPI functions that forgot their feature check. This is broken access control: the function runs the work before (or instead of) checking that the caller holds the feature it belongs to. Most of what leaks is read-only, and the worst of that is the list of active sessions, which exposes the IP addresses an administrator logged in from; one function also lets the team user write. None of this is an account takeover, so I rate it low-to-medium, but a team sub-user with no features should be able to do none of it. I reproduced it on two independent servers, on Jupiter and on a custom theme, so it is not tied to any one theme.

## How cPanel gates a team user

A cPanel team user (a sub-account made with Team Manager) is limited per UAPI function, mostly by a feature check inside each function. That works for most of the account: as a team user with no roles I was correctly refused, with "You do not have the feature ...", by `Mysql/*`, `Postgresql/*`, the API-token, PGP, backup, File Manager, DNSSEC, WP Toolkit and Sitejet functions. The issues below are the functions that skip that check and hand the owner account's data to a team user who holds no matching privilege.

Every call below is a plain GET that reuses the team user's own session token. Log in as the team user first and keep the cookie jar and the token:

```bash
curl -sk -c /tmp/j "https://SERVER:2083/login/?login_only=1" \
  --data-urlencode 'user=teamuser@ownerdomain.tld' \
  --data-urlencode 'pass=THEPASSWORD'
# -> {"status":1,"security_token":"/cpsessXXXX", ...}
```

## Active session IPs, including administrator switch-to-user logins

`ActiveSessions::list_active_sessions` (backed by the admin module `Cpanel/Admin/Modules/Cpanel/meridian_sessions.pm`, which arrives with the Meridian package) returns, for the account, every active session with its IP address, last-active time, 2FA status, login theme, and an `is_possessed` flag that is set when the session is an administrator who used WHM's "Switch to User" into the account.

The admin module scopes the result only by the caller's account name, with no team scoping and no feature gate:

```perl
my $username = $self->get_caller_username();      # the OWNER, even for a team user
my @session_files = grep { m/^\Q$username\E:/ && !m/\.lock$/ } readdir($dh);
...
next unless ( $data->{user} // '' ) eq $username;
```

Because a team user authenticates under the owner account, `get_caller_username()` returns the owner, so the module hands the owner's sessions to the team user. In practice a team user does not see their own or other team users' sessions (those carry a different `user` field); what matches are the administrator's possessed "Switch to User" logins, with the IP and time of each. That is the most sensitive row of all, visible to the least-privileged user on the account.

### What it looks like in the interface

The Meridian theme surfaces this list in its Security hub, under the Advanced tab. Logged in as a plain team user, every "Recently Active Sessions" row is labelled "Managed" (a possessed session) and shows the administrator's IP:

![Meridian Security hub, Advanced tab, Recently Active Sessions list showing four sessions each labelled Managed, with their IP addresses blurred, as seen by a low-privilege team user](/blog/media/2026/12/meridian-active-sessions.png)

Jupiter has no screen for this, but the data is still one UAPI call away from any session.

### Reproducing it

```bash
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
    { "ip_address": "198.51.100.7", "is_possessed": 1, "last_active": 1797872552,
      "tfa_verified": 0, "login_theme": "cpanel-apf", "is_current": 0 }
  ],
  "errors": null
}
```

Every row is `is_possessed: 1` and `is_current: 0`: a team user, who created none of these sessions, is reading the IP and time of each administrator log-in-as into the owner account. On the server above the account used a custom theme (`cpanel-apf`) and the call still returned the data; I also reproduced it with the account on Jupiter, so only the UI surface is Meridian-specific, not the leak.

## FTP accounts (`Ftp/list_ftp` and `Ftp/set_quota`)

The `Ftp` module is the clearest example of the inconsistency. Adding, deleting or re-passwording an FTP account each require the `ftpaccts` feature and are correctly refused for a team user who does not have it. But two functions in the same module skip that check:

```bash
# the team user does not have the ftpaccts feature:
curl -sk -b /tmp/j "https://SERVER:2083/cpsessXXXX/execute/Ftp/add_ftp"
# -> "You do not have the feature ftpaccts."

# ...yet this returns the account's FTP users and their home directories:
curl -sk -b /tmp/j "https://SERVER:2083/cpsessXXXX/execute/Ftp/list_ftp"
# -> status 1, the FTP accounts

# ...and this reaches the account lookup instead of the feature wall,
# so a team user with no FTP feature can change an FTP account's quota:
curl -sk -b /tmp/j \
  "https://SERVER:2083/cpsessXXXX/execute/Ftp/set_quota?user=someftpuser&quota=50"
```

So `list_ftp` leaks the account's FTP usernames and home-directory paths, and `set_quota` lets a team user with no FTP privilege change an existing FTP account's disk quota, while the rest of the module is gated as it should be.

## Last login IP (`LastLogin/get_last_or_current_logged_in_ip`)

`LastLogin/get_last_or_current_logged_in_ip` returns a login IP for the account to the unprivileged team user. This one is core cPanel, not the Meridian package, and it is the same class of leak as the session list: who logged in, from where.

```bash
curl -sk -b /tmp/j \
  "https://SERVER:2083/cpsessXXXX/execute/LastLogin/get_last_or_current_logged_in_ip"
# -> status 1, an IP address
```

## Account information (`Variables/get_user_information`)

`Variables/get_user_information` returns about 78 fields with no feature gate. Among them a team user reads the owner/reseller name (`owner`), the account IP (`ip`), the plan (`plan`), the home directory (`home`), and the account's contact email (`contact_email`) if one is set.

```bash
curl -sk -b /tmp/j \
  "https://SERVER:2083/cpsessXXXX/execute/Variables/get_user_information"
# -> status 1, a dict including owner, ip, plan, home, contact_email, ...
```

Some of this is arguably within a team user's scope, but the reseller identity, the account IP and a contact email are account metadata a plain team user has no reason to read.

## Two-factor status (`TwoFactorAuth/get_user_configuration`)

`TwoFactorAuth/get_user_configuration` returns whether the account has two-factor authentication enabled:

```bash
curl -sk -b /tmp/j \
  "https://SERVER:2083/cpsessXXXX/execute/TwoFactorAuth/get_user_configuration"
# -> { "is_enabled": 0 or 1 }
```

On its own this is minor, but together with the session list's `tfa_verified` field it tells a team user whether 2FA actually protects the account.

## How to check your own server

Confirm the session admin module does no team scoping:

```bash
grep -n 'team\|get_caller_username' \
  /usr/local/cpanel/Cpanel/Admin/Modules/Cpanel/meridian_sessions.pm
```

Then, logged in as a team user with no roles, call each of the functions above with that session's token. If they return the account's data instead of "You do not have the feature ...", the server is affected. For contrast, call `Mysql/list_users` the same way and confirm it is correctly refused.

## Severity and the fix

These are mostly confidentiality issues, with one integrity issue on the write side. None of it is privilege escalation, but concretely, a team user who was given no features beyond a password change can do all of the following.

Read, without any matching feature:

- Pull the IP address and timestamp of every administrator "Switch to User" login into the account, and whether that session passed 2FA, for example see that an admin opened the account from `203.0.113.10` a few minutes ago on an unverified session (`ActiveSessions/list_active_sessions`).
- Enumerate the account's FTP accounts: each username and the exact home directory it is pointed at, which maps the account's layout for a later targeted attack (`Ftp/list_ftp`).
- Read the account's last login IP (`LastLogin/get_last_or_current_logged_in_ip`).
- Read the reseller/owner name, the account's main IP, the hosting plan, the home-directory path, and the contact email if one is set (`Variables/get_user_information`).
- Learn whether the account has two-factor authentication enabled at all (`TwoFactorAuth/get_user_configuration`).

Change, without any matching feature:

- Set the disk quota of any existing FTP account (`Ftp/set_quota`): drop it to `0` so that FTP user can no longer upload, or raise it past the plan limit, all without the `ftpaccts` feature. For example, `Ftp/set_quota?user=someftpuser&quota=0` quietly breaks that account's uploads.
- Turn the account-wide CardDAV shared global address book on or off (`DAV/enable_shared_global_addressbook` / `disable_shared_global_addressbook`).
- Reset the account's plugin UUID (`Plugins/reset_uuid`), the identifier cPanel ties to the account for plugin and analytics purposes.
- Write arbitrary keys into the account's personalization store (`NVData/set`, `Personalization/set`) and bump the interface cache-buster (`CacheBuster/update`).

I also tested the write side on a disposable test account, and it holds up well. The team user I used has only five features (`password`, `setlang`, `twofactorauth`, `updatecontact`, `updatenotificationprefs`), so anything else that writes to the account and is not gated is a gap. I probed every account-changing function I could name, by calling it with no arguments: a gated function fails with "You do not have the feature ...", while an ungated one fails on a missing argument, so the map comes back without creating or deleting anything. Adding or deleting domains, subdomains, addon and parked domains, email accounts and forwarders, FTP accounts, databases, cron jobs, redirects, SSL, Passenger apps and sub-users were all correctly gated, as were all the File Manager writes.

Only one account-changing write reached past the feature wall: `Ftp/set_quota`, covered in the FTP section above. The handful of other ungated writes only change the account's own low-value state (its personalization store, a cache-buster token, a CardDAV shared-addressbook toggle, the plugin UUID, a temp-user record), with nothing that discloses a secret or escalates privilege. So the write side is in good shape apart from the FTP module, and the real surface is the read side above.

There is no fix to apply on your side right now: this is simply how the Team feature behaves today, and there is no per-account or per-function toggle to close these gaps. Where the proper fix belongs is in cPanel's code: each of these functions needs the feature gate its own module's management functions already enforce, and `ActiveSessions` additionally needs team scoping so a team user cannot read the owner's sessions. Until that ships, the setting is the whole feature.

Worth keeping in mind that this is still a young part of the product. cPanel introduced Manage Team as an experimental feature in version 108 (2022) and only fully released it in version 112 (2023), and gaps like these suggest it is not yet production-ready for untrusted sub-users. My recommendation is to leave the Team feature disabled until cPanel tightens the access control, and if you do use it, only hand team logins to people you fully trust, because as shown above a team user with zero features can still read and change the things listed here. I have reported this to cPanel. Mask real IP addresses in any screenshots or logs before you share them.
