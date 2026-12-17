---
title: "Minimal: building an OpenPanel theme with an icon rail, two templates and one CSS file"
description: "How I built Minimal, a dark OpenPanel theme with an icon-only menu, from two templates and one stylesheet, plus an AI skill that builds your own theme."
date: "2026-12-17T15:30:00+01:00"
categories: ["openpanel"]
tags: ["AI"]
image: "/blog/media/2026/12/openpanel-minimal-theme-dashboard.png"
seo_title: "Minimal, an OpenPanel theme with an icon rail menu: how it's built"
---

Minimal is a new theme for the OpenPanel user panel: an icon-only menu on the left, no header bar, one column, thin lines instead of shadows, and dark by default. It replaces two of the panel's 220 template files and adds one 29 KB stylesheet. Every other page still comes from the panel, so it keeps getting updates.

If you want a different look, [the skill below](#a-skill-that-builds-your-own-theme) lets an AI assistant build a theme from your description.

The idea came from our own website. The illustrations on [openpanel.com](https://openpanel.com) show a simplified version of the panel, and I wanted a theme where the real one looks like that.

This is the dashboard with the default theme:

![OpenPanel dashboard with the default theme: a wide sidebar with labels, a header bar, a websites table and an account information column on the right](/blog/media/2026/12/openpanel-default-theme-dashboard.png)

And the same account with Minimal:

![OpenPanel dashboard with the Minimal theme: an icon rail on the left, Overview and Tools tabs on top, plan limits with thin green meters, then websites, usage and account in one column](/blog/media/2026/12/openpanel-minimal-theme-dashboard.png)

## Colors alone don't make a theme

My first version was CSS only: the gray palette from the website, pill buttons, no shadows, the Inter font. It took one look to see that it was the default theme in different colors. The sidebar, the header and the two-column dashboard were all still there, and that layout is what you recognize, not the shade of gray.

The second version changed the structure:

| Part | Default theme | Minimal |
|---|---|---|
| Menu | Wide sidebar with labels | 4rem rail with icons, the name shows as a tooltip |
| Header bar | Page title, search, AI, favorites | Gone, the tools moved to the right end of the tabs row |
| Dashboard | Table plus a side column | One column: limits, websites, usage, account, quick actions |
| Tools | Boxes with icon tiles | One row per section, small icon and label |
| Notifications | On top of the page | Bottom right, with a bar that counts down |
| Color mode | Follows your system until you pick one | Dark until you pick another |

## How an OpenPanel theme works

A theme is a folder in `/etc/openpanel/openpanel/templates/` with a `readme.txt`. Any template it doesn't include is taken from the panel, and if a theme's page fails to render, the panel shows its own version and logs the reason. That makes small themes practical. This is all of Minimal:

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

`Menu Style: modern` in `readme.txt` tells the panel to send a flat menu with one icon per page and to show the sub pages as tabs. The rail is then a short loop in `base.html`:

```html
{{range .NavItems}}
<a href="{{.Href}}" class="mn-item" data-active="{{if .Active}}true{{else}}false{{end}}"
   aria-label="{{$.T.Get .Label}}" data-tip="{{$.T.Get .Label}}">{{.Icon}}</a>
{{end}}
```

The `aria-label` matters here. Without visible text it's the only thing a screen reader has to read.

## Overriding Tailwind without a build step

The panel's CSS is compiled with Tailwind 4, which puts everything inside `@layer`. Normal rules outside any layer win over layered ones regardless of specificity, so a plain stylesheet loaded by the theme can override utilities without compiling anything.

Tailwind 4 also exposes its palette as CSS variables, so most of the recoloring is this:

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

Pages the theme has no template for pick up the new colors this way.

## The Tools page

Tools lists everything the panel can do, and the default is a grid of boxes. In Minimal each section is a row with its name on the left:

![Tools view in the Minimal theme: one row per section such as Websites, Domains, Email and Files, with small gray icons and labels](/blog/media/2026/12/openpanel-minimal-theme-tools.png)

I also removed the button that collapses a section. It made sense for tall boxes, but not for a row that is one or two lines high. Dragging sections into a different order still works.

## What broke

**Dropdown menus became transparent.** To turn cards into thin frames I matched what they have in common, `.rounded-md.border`, and removed the background. Dropdown menus have the same two classes, so the menu on the Domains page showed the table through it. The rule now skips anything that's positioned, has a z-index or a shadow, or is placed by a script.

**Sticky bars left a gap.** Pages with a sticky toolbar, like the file manager, offset it by the height of the header with `top-16`. With no header, that was 4rem of empty space above the toolbar.

**Tabs slid under the service status.** On the MySQL pages the top right corner also shows whether the service is running, so that group is wider than elsewhere and a fixed padding isn't enough. A `ResizeObserver` now measures it:

```js
var fit = function () {
    tabs.style.setProperty('--mn-tools-w', (tools.offsetWidth + 32) + 'px');
};
fit();
new ResizeObserver(fit).observe(tools);
```

**The file manager scrolled down by itself.** This one wasn't the theme's fault. The folder tree called `scrollIntoView()` on the list item of the current folder. That item contains all of its subfolders, so it can be taller than the screen, and `scrollIntoView()` scrolls every scrollable parent, including the page. The right way is to scroll only the tree's own box, and to measure the folder's row instead of the whole item. It's a bug in the panel, so the fix belongs there and not in the theme.

**Light mode was too pale.** I picked the grays in dark mode, and the same light touch on white was hard to read. Light mode now has darker labels, near-black values and a more visible track behind the meters.

## Notifications that wait for you

By default, messages like "Settings saved" appear at the top of the page, which is where search and favorites now are. In Minimal they're at the bottom right and close after 5 seconds, with a thin bar that shows how much time is left. Moving the mouse over a message or focusing it pauses the countdown, because a message that disappears while you're reading it is worse than none.

The bar isn't a CSS animation with a separate timer. One `requestAnimationFrame` loop both draws the bar and decides when to close, so the two can't drift apart:

```js
function tick(t) {
    if (last !== null && !paused) left -= t - last;
    last = t;
    bar.style.width = Math.max(0, left / LIFE * 100) + '%';
    if (left <= 0) return close();
    requestAnimationFrame(tick);
}
```

## Install it

Minimal needs OpenPanel 2.0.36 or newer, because it loads scripts that older versions don't have. In **OpenAdmin > Settings > OpenPanel > Theme & layout**, click **Install** on Minimal, select it and save. Or from the terminal, as root:

```bash
git clone https://github.com/stefanpejcic/minimal-openpanel-theme /etc/openpanel/openpanel/templates/minimal
opencli config update template minimal
```

The second command restarts the panel. Check that the theme was loaded:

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

## A skill that builds your own theme

This skill gives an AI assistant the rules of an OpenPanel theme, the mistakes from this post, and the steps to submit the result. In Claude Code, save it as `.claude/skills/openpanel-theme/SKILL.md` in an empty folder. In any other assistant that can edit files and run commands, paste it as the first message. Then describe what you want, for example:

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

The pull request goes to [openpanel-configuration](https://github.com/stefanpejcic/openpanel-configuration), in `openpanel/templates/themes.yml`. Once it's merged, the theme shows up under available themes in every OpenAdmin. You don't have to publish anything to use your theme: a folder on your own server is enough.

The skill covers the same steps as the [themes documentation](https://openpanel.com/docs/articles/dev-experience/openpanel-themes/), so start there if you'd rather write it by hand. Either way, open the pages yourself before you give the theme to your users. Most of the bugs above only showed up when someone clicked through the panel.
