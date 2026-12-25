---
name: write-blog-post
description: Write, edit or refresh a post for the pejcic.rs sysadmin blog in this repo (Markdown under posts/), with the front matter, category, tags, headings, images and checks the build expects. Use when asked to write a new blog post, turn notes or a fix into a post, update or extend an existing post, or add a section to one.
---

# Writing a pejcic.rs blog post

The blog at https://pejcic.rs/blog/ is built from this repo by `build/build.py` and deployed to
GitHub Pages on every push to `main` (`.github/workflows/pages.yml`). A post is one Markdown file.

## Where the file goes

`posts/<category path>/<slug>.md` → `https://pejcic.rs/blog/<category path>/<slug>/`

- The folder is the **primary category's path** from `data/categories.json`. Nested categories
  use the parent path: MySQL is `posts/db/mysql/`, PostgreSQL `posts/db/postgresql/`.
- Common folders: `cp` (cPanel), `linux`, `wp` (WordPress), `php`, `apache`, `nginx`, `lsws`
  (LiteSpeed), `openpanel`, `cyberpanel`, `directadmin`, `plesk`, `docker`, `win` (Windows),
  `vmware`, `virtualizor`, `hardware`, `networking`, `db/mysql`, `db/postgresql`, `db/mongodb`.
- The slug is lowercase words joined by `-`, short and keyword first:
  `fix-pm-max-children-warning-php-fpm`. Never rename an existing post's file: the URL would change.
- A new category needs an entry in `data/categories.json` (`slug`, `name`, `parent`, `description`).

## Front matter

One `key: <JSON value>` per line between `---` lines. Values are JSON (strings in double quotes).

```markdown
---
title: "Fix: server reached pm.max_children setting on cPanel"
description: "Why PHP-FPM logs the pm.max_children warning on cPanel servers and how to raise the limit per domain or server-wide without restarting every pool."
date: "2026-12-03T10:00:00+01:00"
categories: ["cp", "php"]
tags: ["PHP-FPM", "cPanel", "PHP"]
image: "/blog/media/2026/12/pm-max-children-error.png"
---
```

- `title`: what someone would type into Google. Put the error message or the task in it.
- `description`: 140–160 characters, a real sentence that says what the post solves. It is the
  search snippet and the share text; do not start it with a command or a list item.
- `date`: ISO 8601 with time zone. A later day schedules the post: the daily build publishes it that
  day, usually between 12:00 and 14:00 because GitHub starts it late (preview it with `FUTURE=1 python3 build/build.py /tmp/site`). The repo is public, so the
  text can be read on GitHub before that. For a refreshed post keep `date` and add
  `updated: "<now>"` (shows "Updated" on the page and resets nothing else).
- `categories`: slugs; the first one is the primary and must match the folder.
  A post about a vulnerability starts its title with 🚨 and also gets `"security"` as the last category.
- `tags`: 1–5 names from `data/tags.json`, spelled exactly as there (`"SSL/TLS"`, `"Let's Encrypt"`).
  Do not invent tags: a tag with fewer than three posts gets a thin, noindexed page. If a new tag is
  really needed, add it to `data/tags.json` and `data/tag-vocabulary.json` and tag at least three
  posts with it. Do **not** run `build/retag.py --write` for a single post: it re-tags every post.
- `image` (optional): an image from the post. It is only used in structured data; the share card
  (`og.png`) is generated from the title automatically.
- `seo_title` (optional): a different `<title>` when the H1 is long.

## Body

- Start with one or two sentences that state the problem and the result, in plain words. The first
  paragraph is what AI tools and search snippets quote.
- Sections are `##`, subsections `###`. Never use `#` (the title is the only H1) and do not skip
  levels. Three or more sections give the post an "On this page" sidebar. If headings come out
  wrong, `python3 build/fix_headings.py --write` normalises them.
- Commands go in fenced code blocks, one task per block, exactly as they are run (as root unless
  said otherwise). Say what the output should look like when it matters.
- Name the versions and the panel the fix was tested on (e.g. "cPanel 118 on AlmaLinux 9").
- Prefer a short table or list over long paragraphs for options and settings.
- Link related posts with root-relative URLs (`/blog/cp/exim-log-files-and-exigrep/`) and the
  official docs of the software with full URLs.
- Tables and embeds may be raw HTML; everything else is Markdown.
- End with how to verify the fix worked, not with a summary of the post.

### Voice and length

Stefan Pejčić, sysadmin and co-founder of OpenPanel, first person, practical, no filler, no marketing.
The model is `posts/linux/visitor-country-cdn-cgi-trace-javascript.md`: read it before writing.

- **Short.** About 350–900 words without code. One post solves one problem. Leave out side stories,
  internal details and anything the reader doesn't need to fix it.
- **Personal.** Say in a sentence or two why I needed it or where I ran into it, with real numbers.
- **Plain.** Short sentences and everyday words, as one sysadmin tells another. No dramatic lines
  ("the whole game", "the honest part"), no clever headings, no closing summary.
- **Still good for SEO and AI answers.** The first paragraph answers the question on its own, headings
  are what people search for, exact error messages, commands and versions stay in the text, and facts
  that compare go in a table.
- When shortening an old post keep the title, URL, date, images and every number that is still true.

**Never use the em-dash (`—`); it is a classic AI-writing tell.** Use a comma,
colon, parentheses or a full stop instead. The en-dash (`–`) is fine only for a numeric range
(`2024–2025`). Everything on the blog was solved on real servers: do not publish a command that was
not checked against the software's documentation or a test server. When OpenPanel can do the same
task, add an OpenPanel section (check the command in the opencli source or docs.openpanel.com).

## Images

- Put files in `media/YYYY/MM/` and reference them as `/blog/media/YYYY/MM/file.png`.
- Every image needs alt text that says what it shows: `![cPanel MultiPHP INI Editor with
  pm.max_children set to 40](/blog/media/2026/12/multiphp-ini.png)`. Without it the build falls
  back to "<title> – screenshot N", which is only a fallback.
- PNG for screenshots, losslessly optimised (`oxipng -o 4 --strip safe`), no photos of text.
- Hide hostnames, IPs, usernames and tokens of real servers in screenshots and output.

## Check before committing

```bash
pip install -r requirements.txt
python3 build/build.py /tmp/site          # must finish without errors
```

Then open `/tmp/site/blog/<path>/<slug>/index.html` (or serve `/tmp/site` with
`python3 -m http.server`) and check: the title, the "On this page" list, code blocks, images and
links. `index.md` next to it is the Markdown copy that AI tools read.

Commit the post and its media together (`git add posts/... media/...`). Pushing to `main` builds
and deploys; the post is live a minute later. Old posts (3+ years) show a "suggest an edit" note
that links to the file on GitHub, so keep the file path stable.

## Refreshing an old post

Keep the URL, `date` and the parts that are still true. Fix commands and versions, add what is new
(for example an OpenPanel section), set `updated`, rewrite `description` if it no longer fits, and
say in the text when something changed ("Since cPanel 110 ...").
