---
title: "Content Security Policy (CSP): stop XSS in web applications"
description: "Use the Content-Security-Policy header to block inline scripts and untrusted sources, so XSS and data injection attacks fail, plus browser support for CSP."
date: "2021-05-02T14:32:40+00:00"
categories: ["linux", "win"]
image: "/blog/media/2021/05/csp-error.png"
tags: ["Security", "Cloudflare"]
---

[Content Security Policy (CSP)](https://en.wikipedia.org/wiki/Content_Security_Policy)  is a security layer that can help you detect and mitigate [Cross Site Scripting (XSS)](https://wpxss.com) and data injection attacks. If your web application displays and stores custom HTML/CSS from user input, then you most certainly need a good filtering method that will remove any Inline JS (`<script>` tags, `onclick` from**`<a>`** links, etc).

CSP defines the `Content-Security-Policy` HTTP header that allows you to whitelist sources of trusted content, and instructs the browser to execute or render on your website only resources from those sources. So even if an attacker finds a hole through which to inject JS, the script won’t match the whitelist, and therefore won’t be executed.

example:, if we use CDN and trust `cloudflare.net` to deliver valid code, let’s define a CSP that only allows scripts to execute when they come from one of those two sources:

```
Content-Security-Policy: script-src 'self' cloudflare.net
```

Here is a table showing the most commonly used CSP directives:

<table><tbody><tr><th>Directive</th><th>Example</th><th>Description</th></tr><tr><td>default-src</td><td>‘self’ cloudflare.net</td><td>default policy for loading ALL content (JS, Images, CSS, Font’s, AJAX requests, Frames, HTML5..)</td></tr><tr><td>script-src</td><td>‘self’ js.cloudflare.net</td><td>valid sources of JavaScript</td></tr><tr><td>style-src</td><td>‘self’ css.cloudflare.net</td><td>valid sources of stylesheets</td></tr><tr><td>img-src</td><td>‘self’ img.cloudflare.net</td><td>valid sources of images</td></tr><tr><td>connect-src</td><td>‘self’</td><td>Applies to XMLHttpRequest (AJAX), WebSocket or EventSource.</td></tr><tr><td>font-src</td><td>font.google.com</td><td>valid sources of fonts</td></tr><tr><td>object-src</td><td>‘self’</td><td>valid sources of plugins, eg &lt;object&gt;, &lt;embed&gt; or &lt;applet&gt;</td></tr><tr><td>media-src</td><td>media.wpxss.com</td><td>valid sources of audio and video, eg HTML5 &lt;audio&gt;, &lt;video&gt; elements</td></tr><tr><td>child-src (frame-src)</td><td>‘self’</td><td>valid sources for loading frames</td></tr><tr><td>sandbox</td><td>allow-forms allow-scripts</td><td>a sandbox for the requested resource similar to the iframe sandbox attribute.</td></tr><tr><td>report-uri</td><td>/report</td><td>instructs the browser to POST a reports of policy failures to this URI.</td></tr></tbody></table>

Okay but is it a good practise to whitelist 3rd party websites? what if one day Cloudflare get’s compromised?

Well there is also a solution for that! 🙂 -you can use the [Subresource Integrity](http://www.w3.org/TR/SRI/) browser technology.

What this means is that you can include an integrity attribute on all loaded JS and CSS tags where you specify the cryptographic digest of the resource being loaded from the third party. That way, every time the browser renders the page and fetches resources from Cloudflare it computes the file’s digest and compares it with the value from the `integrity` attribute. If the values match, a resource is loaded, and if not, the browser will refuse to load the resource.

Example:

```
script src="https://administrator.pejcic.rs/wp-includes/js/jquery/jquery.min.js" integrity="sha256-db9a9a37da262883343e941c3731bc67="></script>
```

## Browser Support

Browsers that don’t support CSP simply ignore it, defaulting to the standard same-origin policy.

<table><tbody><tr><th>Header</th><th>Chrome</th><th>FireFox</th><th>Safari</th><th>Internet Explorer/Edge</th></tr><tr><td>Content-Security-Policy (1.0)</td><td>25+</td><td>23+</td><td>7+</td><td>–</td></tr><tr><td>Content-Security-Policy (2.0)</td><td>36+</td><td>31+</td><td>10+</td><td>–</td></tr><tr><td>X-Content-Security-Policy</td><td>–</td><td>4.0+</td><td>–</td><td>10+</td></tr><tr><td>X-Webkit-CSP</td><td>14+</td><td>–</td><td>6+</td><td>–</td></tr></tbody></table>

As you can see in this table, CSP have good support for major browsers. More info on [caniuse](https://caniuse.com/?search=CSP).
