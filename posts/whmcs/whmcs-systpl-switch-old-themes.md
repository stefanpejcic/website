---
title: "WHMCS ?systpl= lets any visitor load an old, unpatched theme"
description: "The ?systpl= parameter in WHMCS lets any visitor render your client area with a bundled legacy theme. Here is how it is abused and how to lock it down."
date: "2026-12-09T12:00:00+01:00"
categories: ["whmcs", "php"]
tags: ["Security", "PHP"]
image: "/blog/media/2026/12/whmcs-systpl-six-legacy-theme.png"
---

WHMCS has a documented preview feature: add `?systpl=<theme>` to any client-area URL and the
page renders with that system theme instead of the one you configured. It is meant for staff to
preview a theme before going live. The catch is that it is not gated to staff, it is not gated to
logged-in users, and WHMCS keeps the old default themes on disk after every upgrade. So **any
anonymous visitor can force your client area back to a years-old theme** that still ships
end-of-life JavaScript and CSS, for the whole duration of their session.

I reproduced everything below on our own billing install (WHMCS 9.1.2, behind Caddy) at
`my.openpanel.com`. Nothing here needs a login or an account.

## What ?systpl= actually does

WHMCS stores system themes in `templates/<name>/` and order-form templates in
`templates/orderforms/<name>/`. Two URL parameters override the active one for your browser
session:

- `?systpl=<theme>`: switches the **system theme** (client area, knowledgebase, home).
- `?carttpl=<template>`: switches the **order-form template** on `cart.php`.

The [WHMCS theme testing docs](https://developers.whmcs.com/themes/testing) describe it plainly:
the chosen theme "will be stored for the duration of your browser session, allowing you to
exercise all areas of the Client Area with your new system theme." The
[preview tutorial](https://docs.whmcs.com/8-12/customization/client-area-customization-tutorials/preview-a-template/)
frames it as a way to view a theme "without allowing clients to view it yet." There is no setting
in `configuration.php` or the admin area that limits *who* may use it.

The only guard is a dependency check: WHMCS validates that the named theme exists and its
dependencies are met, otherwise it quietly falls back to your active theme. I confirmed that an
unknown value is harmless:

```bash
# bogus theme name -> falls back to the configured theme
curl -s "https://my.openpanel.com/index.php?systpl=doesnotexist123" \
  | grep -oE 'templates/[a-z0-9-]+/' | sort -u
# templates/openpanel/
# templates/openpanel2026/
```

That fallback is the whole reason the fix later in this post works: a theme that is not on disk
cannot be selected.

## Seeing it in action

Our install ships five system themes in `templates/`:

| Theme | What it is | Bundled front-end libraries |
|-------|-----------|------------------------------|
| `openpanel`, `openpanel2026` | our current, maintained theme | current |
| `twenty-one` | WHMCS 2021 default | Bootstrap 4.5.3, jQuery 1.12.4 |
| `six` | **WHMCS 6.0 default (2015)** | Bootstrap 3.4.1, jQuery 1.12.4, Font Awesome 5.10.1 |

The `six` and `twenty-one` folders are not ones we installed. WHMCS bundles them and leaves them
in place through every upgrade. Here is the normal, configured client area:

![OpenPanel WHMCS client area home rendered with the configured openpanel theme](/blog/media/2026/12/whmcs-client-area-default-theme.png)

Now the exact same URL with `?systpl=six` appended, served to an anonymous visitor with no login
and `HTTP 200`:

![The same WHMCS client area forced back to the legacy Six theme with ?systpl=six, showing an old Bootstrap 3 layout and a dead Latest Tweets widget](/blog/media/2026/12/whmcs-systpl-six-legacy-theme.png)

It is a decade-old theme, down to a "Our Latest Tweets" widget pointing at a dead URL. You can
watch the theme swap in the response itself:

```bash
# configured theme
curl -s "https://my.openpanel.com/index.php" \
  | grep -oE 'templates/[a-z0-9-]+/' | sort -u
# templates/openpanel/   templates/openpanel2026/

# forced to the 2015 default theme
curl -s "https://my.openpanel.com/index.php?systpl=six" \
  | grep -oE 'templates/[a-z0-9-]+/' | sort -u
# templates/six/
```

## Why loading an old theme is a problem

A theme in WHMCS is not just CSS. It is Smarty templates and bundled JavaScript, all of which run
in the visitor's browser. Forcing an old one back to life reintroduces whatever was wrong with it
at the time.

**End-of-life front-end code.** The `six` theme ships jQuery 1.12.4 and Bootstrap 3.4.1 — and it
still does in the current WHMCS 9.1.2 package, not just in old installs. I confirmed the version
strings in the theme's own `js/scripts.js`:

```bash
grep -oiE 'jQuery JavaScript Library v[0-9.]+|Bootstrap v[0-9.]+' \
  templates/six/js/scripts.js
# jQuery JavaScript Library v1.12.4
# Bootstrap v3.4.1
```

jQuery 1.12.4 is affected by published cross-site-scripting and prototype-pollution advisories
(CVE-2019-11358, CVE-2020-11022, CVE-2020-11023), all fixed only in jQuery 3.5+. Bootstrap 3
reached end of life in 2019 and receives no security fixes at all. Your WHMCS core can be fully
patched and these libraries are still served, to an anonymous visitor, the moment someone appends
`?systpl=six`.

**Old template logic — with one honest caveat.** It is tempting to assume the old `.tpl` files
also reintroduce *server-side* reflected-XSS holes. On a current WHMCS they mostly do not: WHMCS
autoescapes Smarty output, so a value echoed as `{$variable}` comes out HTML-escaped even inside
the legacy theme. I grepped the bundled `six` and `twenty-one` templates on 9.1.2 and found no raw
`{$smarty.get.*}` sinks, and the modern `openpanel` theme uses the same `{$smarty.server.PHP_SELF}`
pattern the old ones do — so that is handled by the core, not the theme.

The catch is that autoescaping does not save you everywhere. Bootstrap 3 ships **no HTML
sanitizer**, and the `six` theme enables `html: true` on its popovers:

```javascript
// templates/six/js/scripts.js
jQuery('[data-toggle="popover"]').popover({ html: true });
```

Any popover whose content is read from a user-influenced attribute renders that markup as HTML —
decoded straight back from the `&lt;` the escaper produced, because the browser decodes the
attribute before the script reads it. Whether that is reachable depends on whether a given field
flows into such a sink, which is exactly the kind of review a maintained theme gets and an
abandoned one does not. The durable, always-present problem, though, is the end-of-life JavaScript
above: it is served regardless.

**Fingerprinting and enumeration.** Because an unknown theme name falls back silently and a real
one renders, `?systpl=` doubles as an oracle: an attacker can probe `six`, `twenty-one`, `default`,
`five` and learn exactly which legacy themes (and therefore which known bugs) are present, before
spending a single real payload.

### Imagine this in WordPress

To see why this is worse than it looks, picture the same mechanism in WordPress. Imagine any
visitor could append `?theme=twentyfourteen` to your blog and have WordPress render the whole front
end with that theme for their session, reaching past your active, maintained theme into any of the
thousands of themes ever left in `wp-content/themes/`, each with its own catalogue of disclosed
vulnerabilities. It would be a mass-exploitation primitive: pick a target, pick a theme with a
known hole, switch to it, fire the exploit. WordPress does not do this: the active theme is an
admin-only setting. WHMCS's `?systpl=` is effectively that missing feature, turned on by default,
limited only by how many old themes happen to be sitting in `templates/`.

## How to lock it down

You cannot disable the parameter from the WHMCS admin area, so the fix is to remove the targets and
block the parameter at the edge. Do both.

### 1. Delete the themes you do not use

If a legacy theme is not on disk, `?systpl=` cannot select it and WHMCS falls back to your active
theme — exactly the bogus-name behaviour shown above. Keep your active theme (and any you genuinely
preview), delete the rest:

```bash
cd /path/to/whmcs/templates
# keep your active theme(s); remove the bundled legacy ones you don't serve
rm -rf six twenty-one
# order-form templates live separately
cd orderforms
rm -rf legacy_boxes legacy_modern standard_cart
```

Note the trade-off: WHMCS may restore these folders on a future upgrade, so this belongs in your
post-upgrade checklist, not as a one-time task.

### 2. Block the parameter at the web server

Defence in depth, and it also kills the enumeration oracle. Return `403` for any request that
carries `systpl` or `carttpl`.

**Apache / LiteSpeed** (`.htaccess` in the WHMCS root):

```apache
RewriteEngine On
RewriteCond %{QUERY_STRING} (^|&)(systpl|carttpl)= [NC]
RewriteRule ^ - [F,L]
```

**nginx** (inside the `server` block):

```nginx
if ($arg_systpl)  { return 403; }
if ($arg_carttpl) { return 403; }
```

**Caddy** (how our OpenPanel-hosted install is fronted):

```caddy
@systpl  query systpl=*
@carttpl query carttpl=*
respond @systpl  403
respond @carttpl 403
```

If you ever need the preview feature as staff, drop the rule briefly, preview, and put it back —
rather than leaving the door open for everyone the rest of the time.

### 3. Keep WHMCS and your theme current

Blocking the switch does not help if your *active* theme is the stale one. Run a maintained theme,
keep WHMCS on a supported release, and treat the bundled defaults as something to remove, not keep.

## Verify it is blocked

After the change, the switch should no longer stick. With the themes removed, the parameter falls
back to your active theme; with the web-server rule, it is refused outright:

```bash
# with the web-server rule in place -> 403
curl -s -o /dev/null -w '%{http_code}\n' "https://your-whmcs/index.php?systpl=six"
# 403

# without the rule but with the folder deleted -> active theme, never templates/six/
curl -s "https://your-whmcs/index.php?systpl=six" \
  | grep -oE 'templates/[a-z0-9-]+/' | sort -u
```

If the first returns `403` and the second never prints `templates/six/`, no visitor can roll your
client area back to a theme you stopped patching years ago.
