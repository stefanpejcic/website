# Notes for AI assistants

This repo is the source of https://pejcic.rs (the personal site and the sysadmin blog).

- Writing or editing a blog post: follow `.claude/skills/write-blog-post/SKILL.md`.
- The home, About and Websites pages are `site/index.html` (plain HTML, Alpine.js only switches
  between the three sections). Edit the HTML directly.
- `build/build.py` builds everything into `_site/`; GitHub Actions deploys `main` to GitHub Pages.
- Never rename files under `posts/` or `pages/`: the path is the URL.
