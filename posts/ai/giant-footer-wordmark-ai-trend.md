---
title: "Why every AI-generated site now has a giant wordmark in the footer"
description: "Lately every AI-built landing page ends with a giant brand name across the footer. Here's why the models do it, how it's built, and a skill to repeat it."
date: "2026-12-15T10:00:00+01:00"
categories: ["ai"]
tags: ["AI"]
image: "/blog/media/2026/12/footer-wordmark-demo-openpanel.png"
---

If you have looked at anything built with Claude, v0, Lovable or Bolt in the last few weeks, you
have seen it: the page scrolls down past the usual three or four columns of footer links, and then
the brand name appears one more time, set enormous, stretched edge to edge, clipped by the bottom
of the viewport. It is the clearest tell that a site was generated, not built by someone who looked at it.

**The short answer:** AI site builders add a giant footer wordmark because they were trained on the
2024–2025 landing pages where oversized footer typography was the trend, and a huge brand name is
the safest, cheapest way to fill an otherwise empty footer. It looks "designed", carries no risk
of saying anything wrong, and scales to any screen with one line of CSS.

I build and host a lot of these pages. Below is the exact pattern, why the models default to it,
how it is built, and a skill you can drop in so it comes out right every time instead of slightly
wrong every time.

The short version:

- **What it is:** the brand name, repeated, set at `12rem`–`18rem` and clipped at both edges of the footer.
- **Why AI does it:** it is the mean of its training data and the safest way to fill dead footer space.
- **How to build it:** one element, `clamp()` font size, `overflow: hidden`, `aria-hidden="true"`.
- **When to skip it:** on real products, docs and dashboards it is just noise.

## What the giant footer wordmark is

It is always the same recipe:

- The company or product name, repeated (it is usually already in the footer as small text and in
  the logo up top), set at something like `12rem`–`18rem`.
- One line, no wrapping, letters pulled tight together, line-height squashed close to the baseline.
- The footer has `overflow: hidden`, so the giant text is deliberately clipped left and right. It
  bleeds off both edges and you never see the whole word at once.
- Often low-contrast: a faint grey on dark, or a gradient, or just a lighter tint of the footer
  background, so it reads as texture rather than a heading.

It is decoration. The actual links and copyright sit above it; the big word says nothing new.

## What it looks like on a real site

To show it, I took two sites I run and added the wordmark to their real footers, using the
exact CSS from further down this post. Neither site ships with it; these are demos.

Here is [openpanel.com](https://openpanel.com), whose footer already has five columns of links,
with the name added below them and clipped at both edges:

![openpanel.com footer with a giant faint OpenPanel wordmark added below the link columns, clipped at the left and right edges (demo)](/blog/media/2026/12/footer-wordmark-demo-openpanel.png)

And this site. The real pejcic.rs footer is one line, the copyright and four links:

![The real pejcic.rs footer: a single line with the copyright, motto and Blog, Email, RSS and Disclaimer links](/blog/media/2026/12/footer-wordmark-demo-pejcic-before.png)

The same footer with the wordmark added:

![pejcic.rs footer with a giant faint Pejčić wordmark added below the copyright line, cut off at the bottom (demo)](/blog/media/2026/12/footer-wordmark-demo-pejcic.png)

It took one `<div>` and a few lines of CSS on each, and both now look like every other page
that came out of a generator this month. On OpenPanel it pushes a dense, useful footer further
from the content; on a one-line footer it turns the end of the page into the biggest thing on it.

## Why do AI site builders add a giant footer wordmark?

The model is not inventing a style. Oversized footer typography was a real design trend on agency
and SaaS sites through 2024–2025, the kind of page that wins Awwwards and lands in every "modern
landing page" screenshot. That is the training data. Ask for "a clean modern landing page" and you
get the average of everything the model has seen, and that average now includes a statement footer.

It is also the safest possible way to fill space. A footer is mostly dead area, the model has
nothing meaningful left to put there, and a huge wordmark:

- looks intentional and "designed" with zero content risk: it is just the name you already have;
- scales to any screen with a single `clamp()`, so it never breaks the layout;
- costs one element and a few lines of CSS.

There is a kinder reading too, and it is worth saying because it is the reason the pattern works
when a human does reach for it. The giant wordmark is a small easter egg: a reward for the person
who actually scrolled all the way to the bottom. It also does a real job, which is to mark the end
of the page. It fills the screen with the brand name and says, plainly, that this is the floor,
there is nothing below it, stop scrolling. On a page that earned that payoff it is a nice touch.

The catch is that the models apply it by default, to every page, whether it earned the ending or
not. A model reaches for output that looks impressive and cannot be wrong, and a giant brand name
is exactly that. It is the same instinct behind the blue-to-purple hero gradient, the three feature
cards with a check icon, and the "Built with care" line: the [recurring AI-slop template](https://www.sailop.com/blog/ai-slop-2026-state-of-the-ai-generated-web)
people have started cataloguing.

## How is the giant footer wordmark built?

There is nothing to it, which is why it spreads. Plain CSS:

```html
<footer class="site-footer">
  <!-- real footer content: columns, links, copyright -->
  <div class="footer-links"> ... </div>

  <div class="footer-wordmark" aria-hidden="true">Acme</div>
</footer>
```

```css
.site-footer {
  overflow: hidden;      /* clip the wordmark at both edges */
}

.footer-wordmark {
  font-size: clamp(3rem, 18vw, 16rem);  /* scales with the viewport */
  line-height: 0.8;                     /* pull it down tight */
  letter-spacing: -0.03em;              /* tracking in */
  font-weight: 800;
  white-space: nowrap;                  /* never wrap */
  user-select: none;                    /* it is decoration, not text to copy */
  color: color-mix(in oklab, currentColor 12%, transparent); /* faint tint */
}
```

The same thing in Tailwind, which is what most of these generators emit:

```html
<footer class="overflow-hidden">
  <!-- ...links... -->
  <div aria-hidden="true"
       class="select-none whitespace-nowrap font-extrabold leading-[0.8]
              tracking-tighter text-[18vw] text-white/10">
    Acme
  </div>
</footer>
```

Two details the generated version almost always gets wrong, and that are worth fixing by hand:

- **`aria-hidden="true"`.** The name is already in the real footer text and in the logo. Left
  visible to screen readers, the giant copy is just a third announcement of the same word. It is
  decoration, so hide it.
- **Horizontal scroll.** `18vw` on a very long name, or a stray margin, pushes past the viewport
  and gives the whole page a horizontal scrollbar on mobile. The `overflow: hidden` on the footer
  contains the text, but check the page does not scroll sideways at 360px wide.

## A skill to make the footer wordmark repeatable

Rather than re-explaining this in every prompt and getting a slightly different (and slightly
broken) version each time, give the model a skill. Drop this in `.claude/skills/footer-wordmark/SKILL.md`
in the project, or add it to a Claude project's skills:

````markdown
---
name: footer-wordmark
description: >
  Add the oversized, full-bleed brand wordmark to a site or landing-page footer,
  the way current AI site builders do it. Use when building or restyling a
  marketing/landing page footer and a big "statement" footer is wanted.
---

# Footer wordmark

End the footer with the brand or product name set huge and clipped at both edges,
as decoration below the real footer content. Keep the actual links, nav and
copyright above it unchanged.

## Rules
- Set the name on its own element, last in the footer.
- `font-size: clamp(3rem, 18vw, 16rem)` so it scales with the viewport; never a
  fixed pixel size.
- `line-height: 0.8`, `letter-spacing: -0.03em`, `white-space: nowrap`,
  `font-weight: 800`.
- Put `overflow: hidden` on the footer so the wordmark is clipped, not scrolled to.
- `aria-hidden="true"` and `user-select: none`, because it is decorative; the name is
  already present as real text.
- Keep it low-contrast: a faint tint of the footer colour or a subtle gradient,
  not a solid heading.

## Never
- Do not put real links or headings inside the giant text.
- Do not use it on a content-heavy footer (docs, dashboards, long link grids).
- Do not let it create horizontal scroll; verify at 360px width.

## Drop-in (Tailwind)
```html
<footer class="overflow-hidden">
  <!-- existing footer content -->
  <div aria-hidden="true"
       class="select-none whitespace-nowrap font-extrabold leading-[0.8]
              tracking-tighter text-[18vw] text-white/10">
    BRAND
  </div>
</footer>
```
````

Now "add the big footer" is one instruction, and it comes out contained, accessible and consistent
instead of a fresh guess each time.

## When to skip it

On a landing page for something that does not exist yet, it is fine. Honestly it is the least
offensive part of the AI house style. On a real product, a docs site, a dashboard or anything with
a dense footer, it is noise: it pushes the useful links up, adds a screen reader stumble, and tells anyone paying
attention that nobody looked at the page after it was generated. If you
keep it, make it yours: a real custom font, a colour that belongs to the brand, maybe the tagline
instead of the name, so it reads as a choice and not as the default.

## FAQ

**Is a giant footer wordmark bad for SEO?**
Not on its own. The text is decoration and should be `aria-hidden`, so it is not real content a
crawler weighs. It hurts you indirectly if it pushes useful links out of view, duplicates the
brand name for screen readers, or causes horizontal scroll on mobile, all of which are easy to
avoid.

**How do I know a website was generated by AI?**
The footer wordmark is the clearest single tell right now, alongside a blue-to-purple hero
gradient, three feature cards each with a check icon, and a "Built with care" line. None of these
prove it, but together they are the current AI house style.

**Which tools produce this?** It shows up by default from Claude, v0, Lovable, Bolt and most other
"describe a site and get a landing page" generators, because they share the same training
distribution of modern landing pages.

**How do I stop my AI from adding it?** Tell it not to, or give it the opposite rule in a skill.
If you want to keep it but make it yours, swap the name for the tagline, use a real brand font and
a brand colour, so it reads as a deliberate choice rather than the default.

## Check it looks right

- At 360px wide the page does not scroll sideways.
- A screen reader does not read the brand name a third time (the wordmark is `aria-hidden`).
- Selecting text on the page does not highlight the giant word.
- The footer's real links and copyright are above the wordmark and fully visible.
