---
title: "Building a website builder into a hosting panel with GrapesJS: Tailwind on save, SEO and a contact form without sendmail"
description: "How I rebuilt the GrapesJS website builder in OpenPanel: why GrapesJS, building Tailwind CSS on save instead of a CDN, the toolbar, SEO tags, an SMTP contact form and i18n."
date: "2026-12-17T10:00:00+01:00"
categories: ["openpanel"]
tags: ["PHP", "SMTP", "Email"]
image: "/blog/media/2026/12/grapesjs-website-builder-editor.png"
seo_title: "GrapesJS website builder in a hosting panel: Tailwind on save, SEO and SMTP forms"
---

OpenPanel has shipped a drag and drop website builder based on [GrapesJS](https://grapesjs.com/) for a long time, but it was a thin wrapper: load `index.html` into the editor, write it back on save. A user asked for an undo button in [discussion #1473](https://github.com/stefanpejcic/OpenPanel/discussions/1473), I opened the code to add it, and ended up rewriting most of the integration. This post covers what GrapesJS is, why it fits a hosting panel, and the parts that took real work: building Tailwind CSS on save, the toolbar, SEO tags, a contact form that sends mail without `sendmail`, and translations.

Everything here is in OpenPanel 2.0.36, with GrapesJS 0.23.9, the `grapesjs-tailwind` plugin 1.0.13 and Tailwind CSS 3.4.17.

![OpenPanel website builder editing a bakery page, with the device switcher, undo, redo, contact form and SEO buttons in the toolbar and the Styles panel on the right](/blog/media/2026/12/grapesjs-website-builder-editor.png)

## What GrapesJS is

GrapesJS is an open source (BSD-3-Clause) framework for building web page editors, started by Artur Arseniev. It isn't a site builder product, it's the engine: a canvas in an iframe, a component tree, a CSS composer, and managers for blocks, styles, traits (element settings), layers, assets, undo history, keymaps and i18n. Everything is a Backbone model, and almost everything is replaceable through plugins.

The pieces I used:

| Module | What it does in OpenPanel |
|---|---|
| `Panels` | The top toolbar: device buttons, undo/redo, code, SEO, contact form, save. |
| `BlockManager` | The draggable sections, provided by `grapesjs-tailwind`. |
| `UndoManager` | Undo and redo history, plus the disabled state of the buttons. |
| `Commands` and `Keymaps` | Every toolbar action, and `Ctrl+S` for save. |
| `CodeManager` | The CodeMirror viewer behind *View code* and *Edit code*. |
| `I18n` | Translating the editor to the user's panel language. |

## Why GrapesJS for a hosting panel

I looked at the other options again before rewriting anything. Most modern builders (Puck, Craft.js, Builder.io) are React libraries: they edit JSON, and you need a React app to render the result. That's a fine model for a SaaS, but on a hosting server it means a Node build or a runtime for every site.

GrapesJS fits hosting better:

- **The output is plain HTML and CSS.** A website is two or three static files in the docroot, served by whatever web server the user picked (Apache, Nginx, OpenLiteSpeed, Caddy). No database, no PHP needed to view it, nothing to update.
- **No build step.** The editor is one script and one stylesheet. OpenPanel is a single Go binary with embedded assets, and GrapesJS drops in as two files in `static/vendor/`.
- **Self-hosted and BSD licensed.** No account, no API key, no telemetry, which matters for a panel people install on their own servers.
- **Plugins for the boring parts.** `grapesjs-tailwind` gives 60+ ready sections (headers, heroes, pricing, contact, footers) based on Tailblocks.

## How it's wired into OpenPanel

The editor is a standalone page at `/website-builder/edit?domain=...`, served by Go without the panel layout, so the canvas gets the whole window. The handler checks that the domain belongs to the user, then:

- **GET** reads `index.html` from the user's `html_data` volume, keeps only what's inside `<body>` (the editor works with components, not documents), reads the SEO tags back out of `<head>`, and renders the page with the HTML, the CSS and the settings embedded as JSON.
- **POST** receives the body HTML, the editor CSS and the built Tailwind CSS, wraps the body into a full document, and writes the files with `tenantfs` (the panel's file layer that refuses symlinks out of the user's volume). Then it chowns only those files to the user.

The save used to chown the whole docroot recursively on every save, which on a big folder is a lot of disk work for one click. Now it only touches what it writes:

| File | Contents |
|---|---|
| `index.html` | The page, with title, meta and Open Graph tags. |
| `tailwind.css` | The Tailwind classes the page uses, built on save. |
| `style.css` | Styles set in the GrapesJS style panel. |
| `contact.php` | Only when the contact form is on. |

## The bug that started it: two Tailwinds

While testing undo I noticed that some blocks looked different on the live site than in the editor. The plugin injects the Tailwind **Play CDN** (`cdn.tailwindcss.com`, Tailwind 3) into the canvas iframe, but the page we published linked **Tailwind 2.2.19** from jsDelivr. Classes like `bg-slate-*`, `aspect-video` or arbitrary values existed in the editor and not on the site. The live site also depended on a CDN being up and not blocked.

The fix was to stop linking Tailwind on the site and ship exactly the CSS the editor used. The Play CDN is a full Tailwind 3 compiler in the browser: a `MutationObserver` collects every class in the document, runs the JIT and puts the result in a `<style>` element in `<head>`. The plugin already has a command that reads those styles from the canvas and purges them against the HTML:

```js
editor.runCommand('get-tailwindCss', {
    html: editor.getHtml(),
    callback: (tailwind) => {
        // tailwind is the purged css for the classes on this page
        save(editor.getHtml(), editor.getCss(), tailwind);
    },
});
```

The server writes that string to `tailwind.css` and links it from `index.html`. For the bakery page in the screenshots that's 14 KB with the preflight reset included, against about 3 MB for the full Tailwind 2 build the old sites loaded. I also vendored the Play CDN script into the panel (`tailwindPlayCdn` option of the plugin), so the editor itself doesn't need `cdn.tailwindcss.com` either.

The result is what you see in the editor is byte for byte what the visitor's browser applies:

![The published bakery website with the Sunrise Bakery header, a hero image and the headline Fresh bread, baked every morning](/blog/media/2026/12/grapesjs-website-builder-published-site.png)

## The toolbar

GrapesJS comes with a few buttons in the `options` panel (outlines, preview, fullscreen, view code). Adding the rest is `Panels.getPanel(...).get('buttons').add()` plus a command per button:

```js
const um = editor.UndoManager;
editor.Panels.getPanel('options').get('buttons').add([
    { id: 'undo', label: '<i class="ri-arrow-go-back-line"></i>', command: 'op-undo' },
    { id: 'redo', label: '<i class="ri-arrow-go-forward-line"></i>', command: 'op-redo' },
], { at: 0 });
editor.Commands.add('op-undo', { run: () => um.undo() });
editor.Commands.add('op-redo', { run: () => um.redo() });
```

Three things I ran into:

- **The old Save button was invisible.** It used `className: 'fa fa-save'`, but GrapesJS dropped Font Awesome years ago and the page never loaded it. Users were clicking a button with no icon at all. The new buttons use Remix Icon, which the panel already ships.
- **Changing a button's `className` after render doesn't update the DOM.** To grey out undo and redo when there's nothing to undo, set the `disable` attribute instead: the button view listens to `change:disable` and adds the `gjs-disabled` class. Refresh it on `update`, `undo` and `redo`, and call `um.clear()` on `load` so loading the page isn't the first undo step.
- **The default device dropdown sits on top of the `commands` panel.** I wanted icons like the official demo, and removing the `devices-c` panel before render didn't remove its element, so it's hidden with CSS and the icons call `editor.setDevice()`.

Other buttons: *Edit code* opens the same CodeMirror viewer as *View code* but writable and applies it with `setComponents()`, *Change color theme* is the plugin's `open-update-theme` command, *Clear page* is `core:canvas-clear` behind a confirm dialog, and `Ctrl+S` is one `Keymaps.add()` call.

### A loader instead of a flash of huge icons

On every load the blocks showed up unstyled for a moment: the Tailblocks logo is an SVG with `w-10 h-10`, and before Tailwind runs it renders at its full size across the screen. Tailwind only starts after the canvas iframe loads, so the editor's `load` event is too early. The page now has an overlay that waits for the generated style to appear in the canvas, with a 5 second limit:

```js
editor.on('load', () => {
    const started = Date.now();
    const wait = () => {
        const doc = editor.Canvas.getDocument();
        const ready = [...doc.querySelectorAll('style')].some(s => s.textContent.includes('tailwindcss'));
        if (ready || Date.now() - started > 5000) return hideLoader();
        setTimeout(wait, 50);
    };
    wait();
});
```

On the test server the overlay is visible for about one second.

## SEO settings in the page head

GrapesJS edits the body, so there was no way to set a `<title>` or a meta description: every site was titled with its domain. The SEO dialog edits title, description, a social share image, favicon, language and a `noindex` switch, with a search result preview that updates as you type.

![SEO settings dialog with a Google search result preview, the page title and meta description with character counters, and the noindex option](/blog/media/2026/12/grapesjs-website-builder-seo-settings.png)

There's no separate settings file: the values live in the `<head>` of `index.html` that Go writes on save, and the GET handler reads them back with a few regular expressions. That works because the server generates the head itself, so the format is known. Everything is HTML-escaped on the way in, URLs that aren't `http(s)` or relative are dropped (no `javascript:` favicon), and the language must match a BCP 47 shape before it goes into `<html lang="...">`. The title and description also become `og:title` and `og:description`.

## A contact form without sendmail

The contact blocks in the plugin are real `<form>` elements with named inputs, but with no `action`. On a static site, pressing *Send* just reloaded the page with the fields in the URL. Nothing was sent, ever.

The obvious fix is PHP `mail()`, but the PHP-FPM containers in OpenPanel have no `sendmail` binary and `sendmail_path` is empty on purpose. So `contact.php` speaks SMTP itself, about 60 lines with `stream_socket_client()`:

```php
$remote = ($c['secure'] === 'ssl' ? 'ssl://' : 'tcp://') . $c['host'] . ':' . (int)$c['port'];
$fp = stream_socket_client($remote, $errno, $errstr, 15, STREAM_CLIENT_CONNECT, $ctx);
$cmd(null, 220);
$cmd('EHLO ' . $host, 250);
if ($c['secure'] === 'tls') {
    $cmd('STARTTLS', 220);
    stream_socket_enable_crypto($fp, true, STREAM_CRYPTO_METHOD_TLS_CLIENT);
    $cmd('EHLO ' . $host, 250);
}
$cmd('AUTH LOGIN', 334);
$cmd(base64_encode($c['user']), 334);
$cmd(base64_encode($c['pass']), 235);
```

The body is sent base64-encoded, which avoids dot-stuffing and line length limits, the subject and sender name are RFC 2047 encoded, and every header value goes through a function that strips CR and LF, so a visitor can't inject a `Bcc:`.

![Contact form settings: recipient, email subject, thank you message, and the SMTP server, security, port, username and password](/blog/media/2026/12/grapesjs-website-builder-contact-form.png)

The design decisions:

- **The SMTP password never sits in the docroot.** The settings are stored as JSON in `/var/www/html/.websitebuilder/<site>.php`, next to the docroots but outside them, and the file starts with `<?php exit; ?>` so even a misconfigured server that serves it would print nothing. The editor never gets the password back, only a `haspass` flag. An empty password field means "keep the saved one".
- **Forms are wired on save, on the server.** Every `<form>` without its own `action` gets `action="contact.php" method="post"` and a hidden honeypot input. A form with a user-set action (Formspree, a CRM) is left alone. Turning the form off removes both again, and the function is idempotent, which a unit test checks.
- **Basic abuse limits.** A filled honeypot gets a fake "thank you", and each IP can send 5 messages per 10 minutes, tracked in a small file in the PHP temp folder.

To test it I pointed a form at a local mailbox over port 25 and got this in the PHP-FPM log:

```
NOTICE: PHP message: website builder contact form: 550 5.1.1 <support@...>: Recipient address rejected: User unknown in virtual mailbox table
```

That's the mail server refusing an address that only existed in the panel's database, but it shows the whole SMTP conversation up to `RCPT TO` works from inside the PHP container. The visitor sees a "Message not sent" page and the reason goes to the log, never to the browser.

Deleting the site from Site Manager now removes `contact.php` and the stored settings too. While I was there I fixed an older bug: deleting a builder site that lived in a subfolder removed `index.html` and `style.css` from the domain's **root** folder, because the delete handler used the domain's docroot and ignored the folder in the site name.

## Translations

OpenPanel uses gettext catalogs for 17 languages, and the editor was English only. Two sources now cover it:

1. **Our own strings** (toolbar titles, dialogs, block categories, style sectors) go through the panel's translator in the Go template, so they're in the normal `.po` catalogs and follow the user's language.
2. **GrapesJS internals** (style property names, trait labels) come from GrapesJS's own locale files when one exists for the panel language. I convert the CommonJS locale modules to small `window.gjsLocale = {...}` scripts at vendor time and merge our messages on top:

```js
i18n: {
    locale: 'panel',
    localeFallback: 'en',
    detectLocale: false,
    messages: { panel: deepMerge(window.gjsLocale || {}, panelMessages) },
},
```

GrapesJS has no Serbian locale, but its Bosnian one is Latin script and close enough, so `sr` maps to `bs`. Block category labels translate because the block manager looks up `blockManager.categories.<id>` before falling back to the label.

## Cleaning up the blocks

The blocks came from Tailblocks (2020) with its demo content: 74 placeholder images loaded from `dummyimage.com` (an outside request on every published site), hipster ipsum text, a "Tailblocks" logo and the author's Twitter link in every footer, and two contact blocks that embedded Google Maps in an iframe.

I didn't fork the minified plugin. A small script runs right after `grapesjs.init()` and rewrites each block's `content` string before anyone drags it:

- `dummyimage.com/WxH` becomes an inline SVG data URI of the same size (a soft gradient with a picture icon), so the layout doesn't shift and the site makes no outside request.
- The Maps iframe becomes an `<img>` with an SVG street map and a pin, keeping the iframe's classes. Users can replace it with a screenshot of their own map.
- 113 exact strings are mapped to neutral copy of similar length ("Use this space for a longer description..."), nav links become Home, About, Services and Contact, buttons say "Get started", all-caps labels stay all caps.
- The footer credit becomes `© <current year> Your Brand` and the Twitter link is removed.
- `rounded` on buttons, inputs and images becomes `rounded-lg`.

Doing it on the strings instead of on components means the block thumbnails, categories and the plugin's color theme command keep working unchanged, and a plugin update only needs the string map checked.

## How to check it on your server

After updating to OpenPanel 2.0.36, open an existing builder site and click **Save** once (old sites still link the CDN until they're saved again). Then check the published page:

```bash
curl -s https://example.com/ | grep -E 'stylesheet|<title>|description'
```

You should see `tailwind.css?v=...` and `style.css?v=...` as the only stylesheets, your own title and description, and no `cdn.jsdelivr.net` or `cdn.tailwindcss.com` anywhere. Every button is described in the [Website Builder docs](https://openpanel.com/docs/panel/applications/builder/) on openpanel.com.
