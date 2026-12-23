---
title: "Minimal: building an OpenPanel theme with an icon rail, two templates and one CSS file"
description: "How I built Minimal, a dark OpenPanel theme with an icon-only menu, from two templates and one stylesheet, plus an AI skill that builds your own theme."
date: "2026-12-17T15:30:00+01:00"
categories: ["openpanel"]
tags: ["AI"]
image: "/blog/media/2026/12/openpanel-minimal-theme-dashboard.png"
seo_title: "Minimal, an OpenPanel theme with an icon rail menu: how it's built"
---

Minimal is a new theme for the OpenPanel user panel: a menu with icons only, no header bar, one column, and dark by default. It changes only two of the panel's 220 templates and adds one 29 KB stylesheet. All other pages still come from the panel and keep getting updates.

I made it because the illustrations on [openpanel.com](https://openpanel.com) show a simplified panel, and I wanted the real one to look like that. If you want a different look, [the skill below](#a-skill-that-builds-your-own-theme) lets an AI assistant build a theme from your description.

The default theme:

![OpenPanel dashboard with the default theme: a wide sidebar with labels, a header bar, a websites table and an account information column on the right](/blog/media/2026/12/openpanel-default-theme-dashboard.png)

The same account with Minimal:

![OpenPanel dashboard with the Minimal theme: an icon rail on the left, Overview and Tools tabs on top, plan limits with thin green meters, then websites, usage and account in one column](/blog/media/2026/12/openpanel-minimal-theme-dashboard.png)

## Install Minimal

You need OpenPanel 2.0.36 or newer. In **OpenAdmin > Settings > OpenPanel > Theme & layout** click **Install** on Minimal, select it and save. Or from the terminal, as root:

```bash
git clone https://github.com/stefanpejcic/minimal-openpanel-theme /etc/openpanel/openpanel/templates/minimal
opencli config update template minimal
```

The second command restarts the panel. Check that the theme is loaded:

```bash
podman logs openpanel 2>&1 | grep "using theme" | tail -1
```

```
BOOTSTRAP - using theme minimal from /etc/openpanel/openpanel/templates/minimal, missing files fall back to the built-in ones
```

To go back to the default theme:

```bash
opencli config update template ""
```

The code is [on GitHub](https://github.com/stefanpejcic/minimal-openpanel-theme).

## What is different

My first version changed only the colors, and it still looked like the default theme. You recognize a panel by its layout, so I changed that:

| Part | Default theme | Minimal |
|---|---|---|
| Menu | Wide sidebar with labels | Icons only, the name shows as a tooltip |
| Header bar | Page title, search, AI, favorites | None, the tools are next to the tabs |
| Dashboard | Table plus a side column | One column |
| Tools | Boxes with icon tiles | One row per section |
| Notifications | On top of the page | Bottom right, close after 5 seconds |
| Color mode | Follows your system | Dark until you pick another |

![Tools view in the Minimal theme: one row per section such as Websites, Domains, Email and Files, with small gray icons and labels](/blog/media/2026/12/openpanel-minimal-theme-tools.png)

## How an OpenPanel theme works

A theme is a folder in `/etc/openpanel/openpanel/templates/` with a `readme.txt`. If a template is not in the folder, or it fails to render, the panel uses its own. This is all of Minimal:

```
minimal/
├── readme.txt                  # name, version, Menu Style: modern
├── screenshot.png
├── base.html                   # the rail, no header, notifications
├── dashboard/dashboard.html    # Overview and Tools
└── static/
    ├── css/minimal.css
    └── fonts/inter/
```

`Menu Style: modern` gives the theme a flat menu with one icon per page, so the menu is a short loop in `base.html`:

```html
{{range .NavItems}}
<a href="{{.Href}}" class="mn-item" data-active="{{if .Active}}true{{else}}false{{end}}"
   aria-label="{{$.T.Get .Label}}" data-tip="{{$.T.Get .Label}}">{{.Icon}}</a>
{{end}}
```

Keep the `aria-label`. Without visible text, it is what a screen reader reads.

The panel uses Tailwind 4, which has its colors in CSS variables. Change them in your stylesheet and every page gets the new colors, with no build step:

```css
:root {
    --color-gray-200: #e8e8e8;
    --color-blue-600: #1f7ae0;
    --color-emerald-500: #1a9f50;
}
html.dark {
    --color-blue-600: #4aa8ff;
    --color-emerald-500: #3ecf72;
}
```

## Problems I ran into

- **Transparent dropdown menus.** Cards and dropdowns share the classes `.rounded-md.border`, so when I removed the background from cards, the menus lost it too.
- **Empty space above sticky toolbars.** The file manager leaves room for a header with `top-16`. Without a header, that has to be reset.
- **Tabs under the service status.** On the MySQL pages the top right corner is wider, so a `ResizeObserver` now measures it.
- **Light mode was too pale.** I picked the grays in dark mode. Light mode needed darker text.

## A skill that builds your own theme

The skill has the rules for OpenPanel themes, the mistakes from this post and the steps to publish the result. In Claude Code, save it as `.claude/skills/openpanel-theme/SKILL.md` in an empty folder. In any other assistant that can edit files and run commands, paste it as the first message. Then describe what you want:

> Make an OpenPanel theme called Forest: dark green sidebar with labels, cream background, rounded cards, a serif font for headings.

````markdown
---
name: openpanel-theme
description: >
  Create, change or submit a theme for the OpenPanel user panel. Use when the user
  wants a custom look for OpenPanel, describes colors, a layout or a brand for it,
  or wants to publish their theme in the OpenPanel theme list.
---

# Build an OpenPanel theme

Read these first, they win over this file if they differ:
- How themes work: https://openpanel.com/docs/articles/dev-experience/openpanel-themes/
- A small theme to learn from: https://github.com/stefanpejcic/minimal-openpanel-theme

## 1. Agree on the look

Use what the user already said. Ask only for what is missing: theme name, colors or
a reference (website, screenshot, logo), menu with labels or icons only, light, dark
or both, and whether the layout changes or only the styling. If they want something
clearly different, plan layout changes: new colors alone still look like the default.

## 2. Get the built-in templates

Set `V` to the OpenPanel version the theme is for (`opencli version` on the server):

    V=2.0.36
    mkdir openpanel-src
    curl -fsSL https://github.com/stefanpejcic/OpenPanel/archive/refs/tags/$V.tar.gz | tar xz --strip-components=1 \
      -C openpanel-src OpenPanel-$V/openpanel/internal/web/templates OpenPanel-$V/openpanel/static

Templates are in `openpanel-src/openpanel/internal/web/templates/`, CSS and JS in
`openpanel-src/openpanel/static/`. This is reference only, never edit it.

## 3. Create the theme

The folder name uses lowercase letters, digits, `-` and `_`. Include only files you change,
everything else comes from the panel and keeps getting updates.

    mytheme/
      readme.txt               required
      screenshot.png           1200x900, the dashboard
      base.html                copied from the panel, then edited
      static/css/mytheme.css   all styling
      README.md                screenshot, install steps, what it changes

`readme.txt`, one header per line:

    Theme Name: My Theme
    Theme URI: https://github.com/<user>/<repo>
    Author: <name>
    Author URI: https://...
    Version: 1.0.0
    License: <license the user picks>
    License URI: https://...
    Description: One line.
    Menu Style: modern

`Menu Style` is optional: `classic` is a grouped sidebar, `modern` is one link per area
with sub pages as tabs. Without it, the user's own setting is used.

In `base.html`, load the stylesheet after `dist/output.css`:

    <link rel="stylesheet" href="{{static "vendor/bootstrap-icons/bootstrap-icons.css"}}">
    <link rel="stylesheet" href="{{static "css/mytheme.css"}}">

Dashboard tools use Bootstrap Icons when a theme is active, without the first line
they have no icons.

## Rules

- Start with CSS variables: `--color-gray-*`, `--color-blue-*`, `--color-emerald-*` and so on,
  in `:root` for light and `html.dark` for dark. Every page picks them up.
- The panel's CSS is Tailwind 4 inside `@layer`, so plain rules in your file win.
- Only Tailwind classes the panel already uses exist in `output.css`. For anything else
  write your own CSS class with a prefix, don't add new utilities.
- Templates are Go `html/template`. Keep every `{{define}}` name, only use data the
  built-in file uses, and keep `csrf_token` inputs, form actions, element ids and Alpine attributes.
- Visible text goes through `{{.T.Get "Text"}}`, so it is translated.
- Icon-only links need an `aria-label`. Text needs a contrast of at least 4.5:1.
- No CDN, no remote fonts, no tracking. Put fonts in `static/` with their license.

## Mistakes to avoid

- Dropdown menus share `.rounded-md.border` with cards. If you make cards transparent, leave out
  anything positioned, with a z-index or with a shadow.
- If you remove or resize the header, fix `main .sticky.top-16`, the `100vh - 4rem` heights
  and the height of `main`.
- `#service-status` makes the top right corner wider on database pages.
- Split mode puts `.dark` only on `#sidebar`, so style `#sidebar.dark` too.

## 4. Test it

Use a test server, and ask the user before changing a server or restarting the panel.
Copy the folder to `/etc/openpanel/openpanel/templates/<folder>/` and run as root:

    opencli config update template <folder>
    podman logs openpanel 2>&1 | grep "theme" | tail

The log must say `using theme <folder>`. A `failed to render, using the built-in page` line
means a template uses a field that page doesn't have: fix it. Then look at these
pages in light, dark and split, on desktop and phone: dashboard (Overview and Tools),
Domains with a row menu open, Files while scrolling, MySQL, Emails, the account menu.
Go back to the default with `opencli config update template ""`.

Say plainly what you could not test. Never claim a page works if you didn't open it.

## 5. Submit it

Only when the user wants it public. Show them the files and get a clear yes before
you create a repository, push or open a pull request.

1. Check that the screenshot and files have no real IP addresses, domains, emails or passwords.
2. Push the theme to a public GitHub repository, with the files at its root.
3. Fork https://github.com/stefanpejcic/openpanel-configuration and add the theme at the
   end of `openpanel/templates/themes.yml`. Don't change other entries:

       - folder: mytheme
         name: My Theme
         description: One line about the theme.
         author: <name>
         author_uri: https://github.com/<user>
         version: 1.0.0
         license: <license>
         license_uri: https://...
         uri: https://github.com/<user>/<repo>
         screenshot: https://raw.githubusercontent.com/<user>/<repo>/main/screenshot.png
         download: https://github.com/<user>/<repo>/archive/refs/heads/main.tar.gz

4. Check that the file is valid YAML, that `folder` isn't taken and that both links open.
5. Open a pull request to `main` titled `Add <name> theme`, with the screenshot, what the theme
   changes and the OpenPanel version it was tested on.

For an update, raise `Version` in `readme.txt` and `version` in `themes.yml` the same way.
````

You don't have to publish the theme, a folder on your own server is enough. If you do, open a pull request to [openpanel-configuration](https://github.com/stefanpejcic/openpanel-configuration), and once it is merged the theme shows up in every OpenAdmin.

If you'd rather write it by hand, start with the [themes documentation](https://openpanel.com/docs/articles/dev-experience/openpanel-themes/).

## Check it before you use it

Open the dashboard, Domains, Files, MySQL and Emails in light and dark mode, on desktop and on a phone. I found most of the problems above only by clicking through the panel.
