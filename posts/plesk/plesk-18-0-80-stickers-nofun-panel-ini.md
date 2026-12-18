---
title: "Plesk 18.0.80 pixel-art stickers: turn them off with noFun in panel.ini"
description: "Plesk 18.0.80 hid pixel-art stickers around the panel and some users thought their server was hacked. How to switch them off for good with noFun in panel.ini."
date: "2026-08-08T10:00:00+02:00"
categories: ["plesk"]
tags: ["Security"]
---

Plesk Obsidian 18.0.80 hid collectible pixel-art stickers around the panel interface, with a
"Sticker Collection" page to track them. On some servers they showed up without the admin turning
anything on, and users who saw strange images in their control panel assumed the server had been
compromised. One line in `panel.ini` turns the feature off:

```ini
[product]
noFun = true
```

## What Plesk shipped in 18.0.80

Plesk 18.0.80 was released on 4 August 2026 and marked as an anniversary release. The
[change log](https://docs.plesk.com/release-notes/obsidian/change-log/) describes it as:

> we hid a bunch a collectible pixel-art stickers themed around the 1980s around the Plesk
> interface. Gotta find 'em all! You can track your progress and admire your collection on a
> dedicated 'Sticker Collection' page.

As an idea it is fine. A control panel is a boring product, and a small treasure hunt in a
release gets people talking about it, which is exactly what a release wants. The problem was not
the stickers, it was who saw them first.

## Why users thought Plesk was hacked

The [forum thread](https://talk.plesk.com/threads/plesk-18-0-80-panel-ini-nofun-true.394940/)
that started on release day sums it up:

- A hosting partner pointed out that the stickers were **on by default** and predicted that
  customers would think Plesk was compromised and call support. Partners take those calls, not
  Plesk.
- One admin was cleaning up a hacked website at 4 a.m. when the panel started showing stickers.
  Not the moment you want a surprise in the UI.
- Another wrote that they honestly thought the server was hacked and lost time hunting for the
  cause.

That reaction is correct, not paranoid. Unexpected images or text injected into an admin
interface is one of the first visible signs of a compromise, and the people who log in to Plesk
are mostly end customers of a hosting company, not the admin who reads the release notes. Every
one of them who saw a sticker had a reason to open a ticket, and every admin who got that ticket
had to prove that nothing was wrong.

## Plesk switched the default off

Plesk staff first replied that the stickers were purely cosmetic and would go away after the
anniversary period, and admitted that shipping them enabled by default in partner-managed
environments was a miss. On 7 August 2026 Plesk announced that the Product team decided to
disable the feature by default, with the change rolling out so that by Monday, 10 August, the
stickers no longer appear on Plesk servers. After the rollout the feature is opt-in: you
enable it with `noFun = false`.

So from next week a Plesk server should not show stickers unless you ask for them. That is the default that
should have been there on day one: anything that changes what end users see in a control panel
belongs behind an opt-in, and the release notes are the place to advertise it.

## Turn the stickers off explicitly

I still set `noFun = true` on every Plesk server I manage. The default was flipped once already,
and an explicit setting does not depend on what the next anniversary release decides.

`panel.ini` is at:

| OS | Path |
|---|---|
| Linux | `/usr/local/psa/admin/conf/panel.ini` |
| Windows | `%plesk_dir%admin\conf\panel.ini` |

The file does not exist on a fresh server. Copy it from the sample if it is missing:

```bash
cp -n /usr/local/psa/admin/conf/panel.ini.sample /usr/local/psa/admin/conf/panel.ini
```

Then add the option under the `[product]` section. If the file already has a `[product]`
section, put the line there instead of adding a second section header:

```ini
[product]
noFun = true
```

You can also edit the file from the panel with the free
[Panel.ini Editor](https://www.plesk.com/extensions/panel-ini-editor/) extension
(**Extensions** > **Panel.ini Editor**), which is handier on Windows and when you push the same
settings to many servers. If you manage `panel.ini` centrally with Ansible or similar, add the
line to your template so new servers get it too.

To turn the stickers back on (on a test server, for example), set
`noFun = false`.

## Check that the setting is applied

Confirm the line is in the file and sits under `[product]`:

```bash
grep -n -B5 'noFun' /usr/local/psa/admin/conf/panel.ini
```

The output should show `noFun = true` with `[product]` above it and no other section header in
between. Then log out of Plesk, log back in and open a few pages: no stickers should appear.

To see which Plesk version the server runs, use `plesk version`, as in
[Find the Plesk version from the command line](/blog/plesk/find-plesk-version/).
