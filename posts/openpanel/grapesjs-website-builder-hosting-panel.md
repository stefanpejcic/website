---
title: "Building a website builder into a hosting panel with GrapesJS: Tailwind on save, SEO and a contact form without sendmail"
description: "How I rebuilt the GrapesJS website builder in OpenPanel: Tailwind CSS built on save, SEO tags, and a contact form that sends over SMTP without sendmail."
date: "2026-12-17T10:00:00+01:00"
categories: ["openpanel"]
tags: ["PHP", "SMTP", "Email"]
image: "/blog/media/2026/12/grapesjs-website-builder-editor.png"
seo_title: "GrapesJS website builder in a hosting panel: Tailwind on save, SEO and SMTP forms"
---

[GrapesJS](https://grapesjs.com/) is a good base for a website builder in a hosting panel: it is open source, runs on your own server, and the result is plain HTML and CSS that any web server can serve. What you have to add yourself is the Tailwind CSS for the published site, the SEO tags and a contact form that really sends mail.

OpenPanel has had a simple GrapesJS builder for a long time. A user [asked for an undo button](https://github.com/stefanpejcic/OpenPanel/discussions/1473), I opened the code to add it, and ended up rewriting most of it. This is what I learned, with GrapesJS 0.23.9, `grapesjs-tailwind` 1.0.13 and Tailwind CSS 3.4.17. All of it is in OpenPanel 2.0.36.

![OpenPanel website builder editing a bakery page, with the device switcher, undo, redo, contact form and SEO buttons in the toolbar and the Styles panel on the right](/blog/media/2026/12/grapesjs-website-builder-editor.png)

## Why GrapesJS

Builders like Puck and Craft.js are made for React, so you need a React app to show the result. On a hosting server that means Node.js for every website. With GrapesJS:

- **The website is a few static files.** No database, and PHP only if you want the contact form.
- **The editor is one script and one stylesheet.** There is nothing to build.
- **No account, API key or telemetry.** The license is BSD.
- **The blocks are ready.** `grapesjs-tailwind` has 60+ sections: headers, pricing, contact, footers.

On save, the panel writes only these files:

| File | Contents |
|---|---|
| `index.html` | The page, with title, meta and Open Graph tags |
| `tailwind.css` | Only the Tailwind classes that the page uses |
| `style.css` | Styles from the GrapesJS style panel |
| `contact.php` | Only when the contact form is on |

## Build Tailwind CSS on save

Some blocks looked different on the website than in the editor. The editor used Tailwind 3 from a CDN, and the published page Tailwind 2, so newer classes didn't work there.

Now the website gets the same CSS that the editor made. The plugin has a command that returns only the classes used on the page:

```js
editor.runCommand('get-tailwindCss', {
    html: editor.getHtml(),
    callback: (tailwind) => {
        // tailwind is the purged css for the classes on this page
        save(editor.getHtml(), editor.getCss(), tailwind);
    },
});
```

For the bakery page from the screenshots that is 14 KB. The full Tailwind 2 file, which the old sites loaded, is about 3 MB. The published site also doesn't need a CDN anymore.

![The published bakery website with the Sunrise Bakery header, a hero image and the headline Fresh bread, baked every morning](/blog/media/2026/12/grapesjs-website-builder-published-site.png)

## Add undo and redo buttons

GrapesJS already keeps the history, you only add the buttons:

```js
const um = editor.UndoManager;
editor.Panels.getPanel('options').get('buttons').add([
    { id: 'undo', label: '<i class="ri-arrow-go-back-line"></i>', command: 'op-undo' },
    { id: 'redo', label: '<i class="ri-arrow-go-forward-line"></i>', command: 'op-redo' },
], { at: 0 });
editor.Commands.add('op-undo', { run: () => um.undo() });
editor.Commands.add('op-redo', { run: () => um.redo() });
```

- To gray out a button, set its `disable` attribute. Changing `className` after the page is rendered does nothing.
- Call `um.clear()` on `load`, otherwise loading the page is the first undo step.
- GrapesJS doesn't come with Font Awesome anymore. Our old Save button used it, so it had no icon at all.

## Hide the page until Tailwind is ready

For a moment after loading, the blocks had no styles and the icons were huge. The `load` event of the editor is too early, so wait until the Tailwind styles are in the canvas, with a 5 second limit:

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

## SEO title and description

GrapesJS edits only the body, so every website had its domain as the title. I added a dialog for the title, description, share image, favicon, language and `noindex`, with a preview of the Google result.

![SEO settings dialog with a Google search result preview, the page title and meta description with character counters, and the noindex option](/blog/media/2026/12/grapesjs-website-builder-seo-settings.png)

The values are saved in the `<head>` of `index.html` and read from there the next time, so there is no separate settings file. Escape everything and accept only `http(s)` and relative URLs.

## A contact form without sendmail

The contact blocks have a `<form>` without an `action`, so on a static website the message was never sent. PHP `mail()` doesn't help, because our PHP containers have no `sendmail`. So `contact.php` talks to the SMTP server directly:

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

![Contact form settings: recipient, email subject, thank you message, and the SMTP server, security, port, username and password](/blog/media/2026/12/grapesjs-website-builder-contact-form.png)

What to watch for:

- **Keep the SMTP password out of the website folder.** Ours is in a file outside of it, and the editor never gets the password back.
- **Remove new lines from every header value**, otherwise a visitor can add a `Bcc:` and send spam.
- **Limit the abuse.** We use a hidden honeypot field and a limit of 5 messages per IP in 10 minutes.
- **Don't change forms that already have an `action`**, like Formspree or a CRM.
- **Write SMTP errors to the log**, not on the page.

## Translate the editor

Our own texts use the translations of the panel. For the rest GrapesJS has its own locale files, and you can merge the two:

```js
i18n: {
    locale: 'panel',
    localeFallback: 'en',
    detectLocale: false,
    messages: { panel: deepMerge(window.gjsLocale || {}, panelMessages) },
},
```

There is no Serbian locale in GrapesJS, so we use the Bosnian one.

## Clean up the demo blocks

The blocks come with 74 images from `dummyimage.com`, filler text, Google Maps iframes and the author's Twitter link in the footers. A small script replaces all that when the editor starts: images become inline SVG and the text neutral. I didn't change the plugin itself, so it is easier to update.

## Check that it works

Old websites use the CDN until you save them again. After the update to OpenPanel 2.0.36 open the website in the builder, click **Save** and run:

```bash
curl -s https://example.com/ | grep -E 'stylesheet|<title>|description'
```

You should see your title, your description and only two stylesheets, `tailwind.css` and `style.css`. All the buttons are described in the [Website Builder docs](https://openpanel.com/docs/panel/applications/builder/).
