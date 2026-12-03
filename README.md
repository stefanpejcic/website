# pejcic.rs

Source of [pejcic.rs](https://pejcic.rs/): the personal site and the sysadmin blog at
[pejcic.rs/blog](https://pejcic.rs/blog/).

```
site/      home, about and websites page (one Alpine.js page) and its assets
posts/     blog posts in Markdown; the path is the URL: posts/cp/foo.md -> /blog/cp/foo/
pages/     other blog pages (cheat sheets, legal pages)
media/     images used by posts, served from /blog/media/
data/      categories, tags and the most-read list used in llms.txt
build/     build.py and the blog CSS/JS
```

## Build

```bash
pip install -r requirements.txt
python3 build/build.py          # writes _site/
```

The output is plain static files: the site, every post, category and tag page, `feed.xml`,
sitemaps, `llms.txt`, a search index and `404.html`.

## Writing a post

With an AI assistant: the skill in `.claude/skills/write-blog-post/SKILL.md` has every rule below
and more (Claude Code picks it up automatically, see also `AGENTS.md`).


Create `posts/<category>/<slug>.md`. Front matter is one `key: <JSON value>` per line:

```markdown
---
title: "How to do the thing"
description: "One or two sentences for search results (about 155 characters)."
date: "2026-12-03T10:00:00+01:00"
categories: ["linux"]
tags: ["nginx", "ssl"]
image: "/blog/media/2026/12/cover.png"
---

Text in Markdown. Fenced code blocks, tables and plain HTML work.
```

- The first category is the primary one and should match the folder.
- Categories are listed in `data/categories.json`; add new ones there.
- Put images in `media/YYYY/MM/` and link them as `/blog/media/YYYY/MM/file.png`.
- Give images alt text. Images without it get "<post title> – screenshot N".
- `updated` (optional) shows an "Updated" date when the post is refreshed.

Posts older than three years show a note in the browser asking readers to suggest an edit,
which opens the post's file here on GitHub.

## Suggesting a fix

Found something outdated in a post? Use **Suggest an edit on GitHub** on the post, or open
the file under `posts/` and send a pull request.
