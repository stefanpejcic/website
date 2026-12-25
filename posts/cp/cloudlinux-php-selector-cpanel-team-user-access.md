---
title: "🚨 CloudLinux PHP Selector let cPanel team users with no roles change the PHP version"
description: "A cPanel team user with no roles could open CloudLinux PHP Selector by URL and change the PHP version of the whole account. Fixed in lvemanager 7.11.69-1."
date: "2027-01-04T10:00:00+01:00"
categories: ["cp", "linux", "security"]
tags: ["Security", "cPanel", "CloudLinux", "PHP"]
image: "/blog/media/2026/12/cloudlinux-php-selector-team-user.png"
---

A cPanel team user with no roles could open CloudLinux PHP Selector by its URL and change the PHP version and extensions of the whole account. CloudLinux fixed it in `lvemanager` 7.11.69-1, so check your version and update.

I found it while testing what a team user can reach on our cPanel servers. I wrote separately about the [UAPI functions that don't check team users](/blog/cp/cpanel-team-user-uapi-broken-access-control/). 🤦 This one is worse, because the team user doesn't only read data, but changes how every website on the account runs.

## Not only PHP Selector

I reported PHP Selector, but the role check was missing in the CloudLinux plugin itself. According to CloudLinux, the fix makes all of these pages follow cPanel's access rules, also when they are opened directly by URL:

- PHP Selector
- Python Selector
- Node.js Selector
- Ruby Selector
- AccelerateWP
- X-Ray
- Resource Usage

I tested only PHP Selector myself.

## How it worked

I made a team user in Manage Team and gave it no roles. cPanel hides the tools it is not allowed to use, so there is no PHP Selector on its home page:

![cPanel home page of a team user with no roles, without PHP Selector among the tools, account data blurred](/blog/media/2026/12/cloudlinux-php-selector-team-user-home.png)

But hiding the icon was all the protection there was. With the team user's own session, this URL opened the full PHP Selector (the link in our left menu goes to the same page):

```
https://SERVER:2083/cpsessXXXX/frontend/jupiter/lveversion/php_selector.live.pl
```

The version list, the extensions and the "Reset PHP Extensions to default" button all worked. Here the team user is changing PHP from 7.3 to 5.6:

![CloudLinux PHP Selector opened by a cPanel team user with no roles, choosing PHP 5.6 in place of the current 7.3](/blog/media/2026/12/cloudlinux-php-selector-team-user.png)

After that I reloaded the page as the account owner, and the version was 5.6 there too:

![PHP Selector in the owner's cPanel account showing PHP 5.6 as current after the team user's change](/blog/media/2026/12/cloudlinux-php-selector-owner-changed.png)

An old PHP version or one missing extension is enough to break a website. And a team user is often someone outside the company, for example a person who only needs one mailbox.

## Which versions are affected

I reproduced it on cPanel 138 with CloudLinux 9.9 and `lvemanager` 7.11.63-1, and CloudLinux support got the same result on their test server. I don't know which version was the first with the problem.

Check yours:

```bash
rpm -q lvemanager
```

Anything older than 7.11.69-1 should be updated.

## How to fix it

The fixed version is in the CloudLinux beta repository:

```bash
dnf update lvemanager --enablerepo=cloudlinux-updates-testing
```

After the update a team user needs the Administrator role for these pages. Without roles, or with only the Web role, they get "access denied". Nothing changes for the account owner.

If you can't update yet, turn off team users. That is what we did until the fix was ready.

## Timeline

| Date | What happened |
|---|---|
| December 22, 2026 | I reported it with the steps and a video. CloudLinux reproduced and confirmed it the same day |
| December 23, 2026 | `lvemanager` 7.11.69-1 with the fix was in the beta repository |

One day from the report to a fix is really fast.

## Check that it is fixed

Log in as a team user with no roles and open the `php_selector.live.pl` URL from above with the token from that session. You should get "access denied". Then open PHP Selector as the account owner, where it should work as before.
