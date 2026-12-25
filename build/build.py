#!/usr/bin/env python3
"""Build pejcic.rs: the site in site/ plus the blog from posts/ and pages/ (Markdown).

usage: python3 build/build.py [OUT_DIR]        (default: _site)

Front matter is one `key: <JSON value>` per line between `---` lines, e.g.
    title: "Exim log files and exigrep"
    date: "2021-08-29T13:36:11+00:00"
    categories: ["cp", "linux"]
The first category is the primary one; the file path under posts/ is the URL under /blog/.

A post whose `date` is a later day (in the time zone of that date) is scheduled: it is left out, with its images and the
links to it, until the daily GitHub Actions build of that day. FUTURE=1 includes such posts (local preview).
"""
import datetime as dt
import hashlib
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path
from urllib.parse import quote, unquote

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parent))
import og  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / '_site'
SITE = 'https://pejcic.rs'
DST = SITE + '/blog'
REPO_EDIT = 'https://github.com/stefanpejcic/website/edit/main/'
PER_PAGE = 20
TAGLINE = 'Linux, cPanel, OpenPanel and WordPress fixes from a sysadmin with more than a decade in web hosting.'
NAME = 'Stefan Pejčić'

PERSON = {
    '@type': 'Person', '@id': SITE + '/#person', 'name': NAME, 'alternateName': 'Stefan Pejcic',
    'url': SITE + '/', 'image': SITE + '/assets/stefanpejcic_cropped.jpg', 'jobTitle': 'System Administrator',
    'description': 'Sysadmin and co-founder of OpenPanel with more than a decade in web hosting, Linux servers and WordPress.',
    'email': 'mailto:stefan@pejcic.rs',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Belgrade', 'addressCountry': 'RS'},
    'worksFor': [{'@type': 'Organization', 'name': 'OpenPanel, LLC', 'url': 'https://openpanel.com/'},
                 {'@type': 'Organization', 'name': 'NETOPS Group', 'url': 'https://netops.com/'}],
    'knowsAbout': ['Linux server administration', 'Web hosting', 'cPanel & WHM', 'OpenPanel', 'WordPress',
                   'MySQL and MariaDB', 'Exim and Postfix', 'Apache, Nginx and LiteSpeed', 'Docker and Podman',
                   'Virtualization (VMware, Virtualizor, Proxmox)'],
    'sameAs': ['https://github.com/stefanpejcic', 'https://www.linkedin.com/in/stefan-pejcic',
               'https://www.instagram.com/stefanpejcic/', 'https://profiles.wordpress.org/stefanpejcic/'],
}
BLOG_LD = {'@type': 'Blog', '@id': DST + '/#blog', 'url': DST + '/', 'name': NAME + ' · Sysadmin Blog',
           'description': TAGLINE, 'inLanguage': 'en', 'author': {'@id': SITE + '/#person'},
           'publisher': {'@id': SITE + '/#person'}}

EXT_ICON = ('<svg class="ext-icon" xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 1024 1024" '
            'fill="currentColor" aria-hidden="true"><path d="M768 256H353.6a32 32 0 1 1 0-64H800a32 32 0 0 1 32 32v448a32 32 0 0 1-64 0z"/>'
            '<path d="M777.3 201.3a32 32 0 0 1 45.4 45.4l-544 544a32 32 0 0 1-45.4-45.4z"/></svg>')

FOOT_LINKS = ('<a href="/blog/">Blog</a>'
              '<a href="mailto:stefan@pejcic.rs">Email</a>'
              '<a href="/blog/feed.xml">RSS</a>'
              '<a href="/blog/disclaimer/">Disclaimer</a>')


def e(s):
    return html.escape(str(s), quote=True)


# ------------------------------------------------------------------ content

def read_md(path):
    text = path.read_text(encoding='utf-8')
    meta = {}
    if text.startswith('---\n'):
        end = text.index('\n---\n', 4)
        for line in text[4:end].splitlines():
            if not line.strip():
                continue
            k, v = line.split(':', 1)
            meta[k.strip()] = json.loads(v.strip())
        text = text[end + 5:]
    return meta, text


MD = markdown.Markdown(extensions=['fenced_code', 'tables', 'sane_lists'], output_format='html')


def slugify(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).lower()
    s = re.sub(r'[^\w\s-]', '', s, flags=re.U)
    return re.sub(r'[\s_-]+', '-', s).strip('-') or 'section'


def headings(body):
    toc, used = [], set()

    def rep(m):
        lvl, attrs, inner = m.group(1), m.group(2), m.group(3)
        text = html.unescape(re.sub(r'<[^>]+>', '', inner)).strip()
        if not text:
            return m.group(0)
        idm = re.search(r'\bid="([^"]*)"', attrs)
        if idm:
            hid = idm.group(1)
        else:
            base = slugify(text)
            hid, i = base, 2
            while hid in used:
                hid, i = f'{base}-{i}', i + 1
            attrs += f' id="{e(hid)}"'
        used.add(hid)
        toc.append({'level': int(lvl), 'id': hid, 'text': text})
        return f'<h{lvl}{attrs}>{inner}</h{lvl}>'

    body = re.sub(r'<h([23])([^>]*)>(.*?)</h\1>', rep, body, flags=re.S)
    return body, toc


def heading_links(body, toc):
    """Put a # link to itself before every heading that is in "On this page" (shown on hover)."""
    ids = {t['id'] for t in toc}

    def rep(m):
        idm = re.search(r'\bid="([^"]*)"', m.group(2))
        if not idm or html.unescape(idm.group(1)) not in ids:
            return m.group(0)
        return (f'<h{m.group(1)}{m.group(2)}><a class="h-anchor" href="#{idm.group(1)}" aria-label="Link to this section">#</a>'
                f'{m.group(3)}</h{m.group(1)}>')

    return re.sub(r'<h([23])([^>]*)>(.*?)</h\1>', rep, body, flags=re.S)


def code_anchors(body):
    """Give every <pre> an id (code-1, code-2, ...) and return the code text of each, for the snippet search."""
    snips = []

    def rep(m):
        text = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        n = len(snips) + 1
        snips.append({'id': f'code-{n}', 'text': text})
        attrs = m.group(1) if 'id=' in m.group(1) else m.group(1) + f' id="code-{n}"'
        return f'<pre{attrs}>{m.group(2)}</pre>'

    body = re.sub(r'<pre(\b[^>]*)>(.*?)</pre>', rep, body, flags=re.S)
    return body, snips


def fill_alt(body, title):
    """Images without alt text get "<title> – screenshot N"."""
    n = [0]

    def rep(m):
        n[0] += 1
        tag = m.group(0)
        if re.search(r'\balt=(["\'])\s*[^"\'\s]', tag):
            return tag
        alt = e(title + (f' – screenshot {n[0]}' if n[0] > 1 else ''))
        tag = re.sub(r'\salt=(["\'])\s*\1', '', tag)
        return re.sub(r'^<img\b', lambda _: f'<img alt="{alt}"', tag)

    return re.sub(r'<img\b[^>]*>', rep, body)


def image_size(path):
    """(width, height) of a PNG, GIF, JPEG or WebP file, without extra libraries."""
    import struct
    try:
        with open(path, 'rb') as fh:
            head = fh.read(32)
            if head[:8] == b'\x89PNG\r\n\x1a\n':
                return struct.unpack('>II', head[16:24])
            if head[:6] in (b'GIF87a', b'GIF89a'):
                return struct.unpack('<HH', head[6:10])
            if head[:4] == b'RIFF' and head[8:12] == b'WEBP':
                fh.seek(12)
                chunk = fh.read(30)
                if chunk[:4] == b'VP8X':
                    return 1 + int.from_bytes(chunk[12:15], 'little'), 1 + int.from_bytes(chunk[15:18], 'little')
                if chunk[:4] == b'VP8 ':
                    w, h = struct.unpack('<HH', chunk[14:18])
                    return w & 0x3fff, h & 0x3fff
                if chunk[:4] == b'VP8L':
                    b = chunk[9:13]
                    return 1 + (((b[1] & 0x3f) << 8) | b[0]), 1 + (((b[3] & 0xf) << 10) | (b[2] << 2) | ((b[1] & 0xc0) >> 6))
                return None
            if head[:2] == b'\xff\xd8':
                fh.seek(2)
                while True:
                    marker = fh.read(2)
                    if len(marker) < 2 or marker[0] != 0xff:
                        return None
                    if marker[1] in (0xc0, 0xc1, 0xc2):
                        fh.read(3)
                        h, w = struct.unpack('>HH', fh.read(4))
                        return w, h
                    seg = struct.unpack('>H', fh.read(2))[0]
                    fh.seek(seg - 2, 1)
    except (OSError, struct.error):
        return None
    return None


def sized_images(body):
    """width/height on local images so the page does not jump while they load."""
    def rep(m):
        tag = m.group(0)
        if re.search(r'\bwidth=', tag):
            return tag
        src = re.search(r'\bsrc="(/blog/media/[^"]+)"', tag)
        if not src:
            return tag
        size = image_size(ROOT / 'media' / unquote(src.group(1)[len('/blog/media/'):]))
        if not size:
            return tag
        return tag.replace('<img', f'<img width="{size[0]}" height="{size[1]}"', 1)
    return re.sub(r'<img\b[^>]*>', rep, body)


def lazy_images(body):
    return re.sub(r'<img\b(?![^>]*\bloading=)', '<img loading="lazy" decoding="async"', body)


def wrap_tables(body):
    body = re.sub(r'<table\b', '<div class="table-wrap"><table', body)
    return body.replace('</table>', '</table></div>')


def external_links(body):
    def rep(m):
        attrs = re.sub(r'\s(target|rel)=(["\']).*?\2', '', ' ' + m.group(1))
        return f'<a{attrs} target="_blank" rel="noopener">{m.group(4)}{EXT_ICON}<span class="sr-only"> (opens in a new tab)</span></a>'
    return re.sub(r'<a\s([^>]*href=(["\'])(https?://(?!(?:www\.)?pejcic\.rs[/"\'])[^"\']+)\2[^>]*)>(.*?)</a>',
                  rep, body, flags=re.S | re.I)


def plain(body):
    t = re.sub(r'<(pre|script|style|table)\b.*?</\1>', ' ', body, flags=re.S | re.I)
    t = re.sub(r'<br\s*/?>|</(li|p|h[1-6]|div|td|th|tr|blockquote|figcaption)>', lambda m: m.group(0) + ' ', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    t = re.sub(r'[-–—─━=_*#~]{3,}', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def trim(t, n=155):
    t = t.strip()
    if len(t) <= n:
        return t
    cut = t[:n]
    sp = cut.rfind(' ')
    if sp > n * 0.6:
        cut = cut[:sp]
    return cut.rstrip(' ,;:-–—') + '…'


def parse_date(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def url_path(rel):
    """posts/db/mysql/x.md -> db/mysql/x ; percent-encoded for URLs."""
    # lowercase hex like WordPress made them (that is what search engines indexed)
    return '/'.join(re.sub(r'%[0-9A-F]{2}', lambda m: m.group(0).lower(), quote(p)) for p in rel.split('/'))


# ------------------------------------------------------------------ load

def scheduled_posts():
    """Paths (relative to posts/, no suffix) of the posts dated after today."""
    if os.environ.get('FUTURE') == '1':
        return set()
    out = set()
    for f in (ROOT / 'posts').rglob('*.md'):
        pub = parse_date(read_md(f)[0]['date'])
        if pub.date() > dt.datetime.now(pub.tzinfo).date():
            out.add(f.relative_to(ROOT / 'posts').with_suffix('').as_posix())
    return out


def remove_scheduled_media(scheduled):
    """Delete from OUT the images that only scheduled posts use."""
    def used(files):
        return {unquote(m) for f in files for m in re.findall(r'/blog/media/([^\s"\')>]+)', f.read_text(encoding='utf-8'))}
    hidden = {ROOT / 'posts' / f'{rel}.md' for rel in scheduled}
    public = [f for d in ('posts', 'pages') for f in (ROOT / d).rglob('*.md') if f not in hidden]
    public += (ROOT / 'site').rglob('*.html')
    for name in used(hidden) - used(public):
        (OUT / 'blog' / 'media' / name).unlink(missing_ok=True)


def load(scheduled=frozenset()):
    cats = json.loads((ROOT / 'data/categories.json').read_text())
    cat_by = {c['slug']: c for c in cats}

    def cat_path(slug):
        parts, c = [], cat_by.get(slug)
        while c:
            parts.insert(0, c['slug'])
            c = cat_by.get(c['parent'])
        return '/'.join(parts)

    for c in cats:
        c['path'] = cat_path(c['slug'])
        c['url'] = f"{DST}/category/{url_path(c['path'])}/"
    tag_names = {t['slug']: t['name'] for t in json.loads((ROOT / 'data/tags.json').read_text())}
    tag_slug = {v.lower(): k for k, v in tag_names.items()}

    items = []
    for folder, kind in (('posts', 'post'), ('pages', 'page')):
        for f in sorted((ROOT / folder).rglob('*.md')):
            meta, text = read_md(f)
            rel = f.relative_to(ROOT / folder).with_suffix('').as_posix()
            if kind == 'post' and rel in scheduled:
                continue
            for s in scheduled:  # a link to a post that is not out yet becomes plain text
                text = re.sub(r'(?<!!)\[([^\]]+)\]\((?:https://pejcic\.rs)?/blog/' + re.escape(s) + r'/?(?:#[^)]*)?\)', r'\1', text)
            MD.reset()
            body = MD.convert(text)
            title = meta['title']
            body, toc = headings(body)
            body, snips = code_anchors(body)
            body = wrap_tables(sized_images(lazy_images(fill_alt(body, title))))
            pub = parse_date(meta['date'])
            upd = parse_date(meta['updated']) if meta.get('updated') else pub
            cslugs = [s for s in meta.get('categories', []) if s in cat_by]
            tags = []
            for name in meta.get('tags', []):
                slug = tag_slug.get(name.lower()) or slugify(name)
                tags.append({'name': name, 'slug': slug, 'url': f'{DST}/tag/{quote(slug)}/'})
            txt = plain(body)
            items.append({
                'kind': kind, 'rel': rel, 'src': f'{folder}/{rel}.md',
                'url': f'{DST}/{url_path(rel)}/', 'title': title,
                'seo': (meta.get('seo_title') or title) + ' · ' + NAME,
                'desc': meta.get('description') or trim(txt) or title,
                'body': body, 'toc': toc, 'words': len(txt.split()),
                'pub': pub, 'upd': upd, 'cats': [cat_by[s] for s in cslugs],
                'cat': cat_by[cslugs[0]] if cslugs else None, 'tags': tags,
                'image': meta.get('image', ''), 'md': text, 'snips': snips,
            })
    items.sort(key=lambda i: i['pub'], reverse=True)
    return items, cats, cat_by


# ------------------------------------------------------------------ templates

def rel_url(u):
    return u[len(SITE):] if u.startswith(SITE) else u


def jsonld(graph):
    s = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))
    return '<script type="application/ld+json">' + s.replace('</', '<\\/') + '</script>'


def layout(a, v):
    robots = a.get('robots') or 'index,follow,max-image-preview:large,max-snippet:-1'
    img = a.get('image') or SITE + '/assets/og.jpg'
    if img.startswith('/'):
        img = SITE + img
    nav = ''.join(
        f'<a href="{h}" class="cursor-pointer hover:bg-action_back font-theme_bold px-3 py-1 pb-2 rounded-md transition-all sm:px-6 sm:py-2 lg:text-base'
        f'{" router-link-active" if h == "/blog/" else ""}">{l}</a>'
        for h, l in (('/', 'Home'), ('/about/', 'About'), ('/projects/', 'Websites'),
                     ('/blog/', 'Blog' if a.get('glitch_head') else '<span class="glitch" data-text="Blog">Blog</span>')))
    links = ''
    if a.get('prev'):
        links += f'<link rel="prev" href="{e(a["prev"])}" />\n'
    if a.get('next'):
        links += f'<link rel="next" href="{e(a["next"])}" />\n'
    og_title = a.get('og_title') or a['title']
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{e(a["title"])}</title>
<meta name="description" content="{e(a["desc"])}" />
<meta name="robots" content="{robots}" />
<meta name="author" content="{NAME}" />
<link rel="canonical" href="{e(a["url"])}" />
{links}<link rel="alternate" type="application/rss+xml" title="{NAME} · Blog" href="{DST}/feed.xml" />
<link rel="icon" href="/assets/favicon.ico" type="image/x-icon" />
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png" />
<meta name="theme-color" content="#111111" />
<meta property="og:site_name" content="{NAME}" />
<meta property="og:locale" content="en_US" />
<meta property="og:type" content="{a.get("og_type", "website")}" />
<meta property="og:url" content="{e(a["url"])}" />
<meta property="og:title" content="{e(og_title)}" />
<meta property="og:description" content="{e(a["desc"])}" />
<meta property="og:image" content="{e(img)}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="{e(og_title)}" />
{a.get("head", "")}<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{e(og_title)}" />
<meta name="twitter:description" content="{e(a["desc"])}" />
<meta name="twitter:image" content="{e(img)}" />
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BTSSVRMPWT"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-BTSSVRMPWT');</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-3867553448267837" crossorigin="anonymous"></script>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" />
<link rel="stylesheet" href="/assets/index.css" />
<link rel="stylesheet" href="/assets/refresh.css?v={v["refresh"]}" />
<link rel="stylesheet" href="/blog/assets/blog.css?v={v["blog"]}" />
{a.get("jsonld", "")}
</head>
<body>
<nav class="bottom-0 px-3 py-3 flex justify-between items-center border-b-[1px] border-border_sm fixed w-full bg-navbar_back backdrop-blur-sm sm:top-0 sm:bottom-auto sm:px-6 lg:py-4 z-nav">
  <div class="h-[1px] top-0 absolute left-0 w-full bg-topbar lg:h-1"></div>
  <a href="/" class="font-logo text-3xl font-normal select-none slg:font-semibold lg:text-4xl">Pejcic</a>
  <div class="flex text-sm items-center gap-1 sm:gap-4">{nav}</div>
</nav>
<main class="blog-main">
{a["body"]}
</main>
<footer class="site-footer">
  <hr class="bg-squgily bg-repeat border-0 h-[6px] opacity-25" />
  <div class="site-footer-row">
    <p>© {dt.date.today().year} {NAME} · <span class="motto">SysAdmin by day, fighting crime by night</span></p>
    <nav aria-label="Footer">{FOOT_LINKS}</nav>
  </div>
</footer>
<script src="/blog/assets/blog.js?v={v["blog"]}" defer></script>
<script src="/blog/assets/palette.js?v={v["blog"]}" defer></script>
</body>
</html>
'''


def fmt_date(d):
    return d.strftime('%b ') + str(d.day) + d.strftime(', %Y')


def card(p):
    cat = f' · <a href="{e(rel_url(p["cat"]["url"]))}">{e(p["cat"]["name"])}</a>' if p['cat'] else ''
    return (f'<article class="post-card"><h2><a href="{e(rel_url(p["url"]))}">{e(p["title"])}</a></h2>'
            f'<div class="meta"><time datetime="{p["pub"].isoformat()}">{fmt_date(p["pub"])}</time>{cat}</div>'
            f'<p>{e(p["desc"])}</p></article>')


def category_icon(slug):
    """Inline one-colour logo for a category chip: data/category-icons/<slug>.svg (Simple Icons, CC0), or nothing."""
    f = ROOT / 'data/category-icons' / f'{slug}.svg'
    return f.read_text(encoding='utf-8').strip().replace('<svg ', '<svg class="cat-icon" aria-hidden="true" ', 1) if f.exists() else ''


def date_row(p):
    """The Security category: the date in a white block and the title without its 🚨 (every post here has it)."""
    return (f'<article class="date-row"><time datetime="{p["pub"].isoformat()}">{fmt_date(p["pub"])}</time>'
            f'<h2><a href="{e(rel_url(p["url"]))}">{e(re.sub("^🚨 *", "", p["title"]))}</a></h2></article>')


def crumbs_html(items):
    out = []
    for i, (name, url) in enumerate(items):
        out.append(f'<span>{e(name)}</span>' if i == len(items) - 1 else f'<a href="{e(rel_url(url))}">{e(name)}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span class="sep">/</span> '.join(out) + '</nav>'


def crumbs_ld(items):
    return {'@type': 'BreadcrumbList', '@id': items[-1][1] + '#breadcrumb',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u}
                                for i, (n, u) in enumerate(items)]}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding='utf-8')


def out_file(url):
    from urllib.parse import unquote
    p = unquote(url[len(SITE):]).strip('/')
    return OUT / p / 'index.html'


def cat_ancestors(c, cat_by):
    chain, p = [], cat_by.get(c['parent'])
    while p:
        chain.insert(0, p)
        p = cat_by.get(p['parent'])
    return chain


def build_post(it, posts, cat_by, v):
    is_post = it['kind'] == 'post'
    # pages (Disclaimer) are site pages like About: no Blog crumb, byline or author box
    cr = [('Home', SITE + '/')] + ([('Blog', DST + '/')] if is_post else [])
    if it['cat']:
        cr += [(c['name'], c['url']) for c in cat_ancestors(it['cat'], cat_by)] + [(it['cat']['name'], it['cat']['url'])]
    cr.append((it['title'], it['url']))
    updated = (it['upd'] - it['pub']).total_seconds() > 86400
    chips = ''.join(f'<a class="tag tag-muted" href="{e(rel_url(t["url"]))}">#{e(t["name"])}</a>' for t in it['tags'])
    meta = ''
    if is_post:
        meta = ('<div class="meta">By <a href="/about/" rel="author">' + NAME + '</a>'
                f' · <time datetime="{it["pub"].isoformat()}">{fmt_date(it["pub"])}</time>'
                + (f' · Updated <time datetime="{it["upd"].isoformat()}">{fmt_date(it["upd"])}</time>' if updated else '')
                + f' · {max(1, round(it["words"] / 200))} min read'
                + (f'<span class="tags">{chips}</span>' if chips else '') + '</div>')

    toc = ''
    entries = it['toc']
    if entries and not any(t['level'] == 2 for t in entries):
        # older posts use ### for their sections: treat those as the top level
        entries = [dict(t, level=t['level'] - 1) for t in entries]
    if sum(1 for t in entries if t['level'] in (2, 3)) >= 3:
        lis, prev = '', 2
        for t in entries:
            cls = f'l{t["level"]}'
            if t['level'] == 3 and prev == 2:
                cls += ' step-in'
            if t['level'] == 2 and prev == 3:
                cls += ' step-out'
            prev = t['level']
            lis += f'<li class="{cls}"><a href="#{e(t["id"])}">{e(t["text"])}</a></li>'
        toc = f'<details class="toc" open><summary>On this page</summary><ol>{lis}</ol></details>'
    # desktop sidebar: "Written by" card (posts) above "On this page"; the card shrinks once the reader scrolls
    side_author = '' if not is_post else (
        '<div class="side-author"><p class="label">Written by</p><div class="card">'
        '<a class="who" href="/about/" rel="author"><img src="/assets/stefanpejcic_cropped.jpg" alt="" width="44" height="44" loading="lazy" />'
        '<span><span class="name">' + NAME + '</span><span class="role">Linux System Administrator</span><span class="exp">10+ years of experience</span></span></a>'
        '<div class="more"><p class="bio">Web hosting, Linux servers and WordPress. Everything here was solved on real production servers.</p>'
        '<div class="follow"><p>Never miss a new post</p>'
        f'<a class="g-pref" href="https://www.google.com/preferences/source?q={quote(SITE.split("//")[1])}" rel="noopener" target="_blank">'
        '<img src="/assets/img/google-preferred-source-dark.webp" alt="Add as a preferred source on Google" width="676" height="213" loading="lazy" /></a></div>'
        '</div></div></div>')
    if toc or side_author:
        toc = f'<div class="toc-wrap"><div class="side">{side_author}{toc}</div></div>'

    related, nxt = '', ''
    if is_post:
        # security posts continue with other security posts, whatever their primary category is
        sec = next((c for c in it['cats'] if c['slug'] == 'security'), None)
        group = sec or it['cat']
        in_group = (lambda p: sec in p['cats']) if sec else (lambda p: it['cat'] and p['cat'] is it['cat'])
        same = [p for p in posts if p is not it and in_group(p)]
        if same:
            related = (f'<section class="related"><h2>More {e(group["name"])} {"posts" if sec else "fixes"}</h2><ul>'
                       + ''.join(f'<li><a href="{e(rel_url(p["url"]))}">{e(p["title"])}</a></li>' for p in same[:6])
                       + f'</ul><p><a class="more" href="{e(rel_url(group["url"]))}">All {e(group["name"])} posts →</a></p></section>')
        # next post for infinite loading: the next older one in the same category, else the next older overall
        # (after the oldest security post: the newest one; blog.js stops when a post was already shown)
        idx = posts.index(it)
        older_same = [p for p in posts[idx + 1:] if in_group(p)] or (same if sec else [])
        n = older_same[0] if older_same else (posts[idx + 1] if idx + 1 < len(posts) else None)
        nxt = rel_url(n['url']) if n else ''

    author = '' if not is_post else ('<aside class="author-box"><img src="/assets/stefanpejcic_cropped.jpg" alt="' + NAME + '" width="72" height="72" loading="lazy" />'
              '<div><p class="name"><a href="/about/" rel="author">' + NAME + '</a></p>'
              '<p>Sysadmin and co-founder of <a href="https://openpanel.com/?utm_source=pejcic.rs" rel="noopener">OpenPanel</a>, with more than a decade in web hosting, Linux servers and WordPress. Everything here was solved on real production servers.</p>'
              '<p class="links"><a href="/about/">About</a> · <a href="https://github.com/stefanpejcic" rel="me noopener">GitHub</a> · <a href="https://www.linkedin.com/in/stefan-pejcic" rel="me noopener">LinkedIn</a> · <a href="mailto:stefan@pejcic.rs">Email</a></p></div></aside>')

    attrs = f' data-url="{e(rel_url(it["url"]))}" data-title="{e(it["seo"])}"'
    if is_post:
        attrs += f' data-published="{it["pub"].isoformat()}" data-updated="{it["upd"].isoformat()}" data-edit="{e(REPO_EDIT + quote(it["src"]))}"'
        if nxt:
            attrs += f' data-next="{e(nxt)}"'
    body = (crumbs_html(cr) + f'<article class="post"{attrs}><header><h1>{e(it["title"])}</h1>{meta}'
            + (f'<div class="tags">{chips}</div>' if chips and not is_post else '') + '</header>'
            + f'<div class="post-body">{toc}<div class="prose">{heading_links(it["body"], it["toc"])}</div></div>{author}</article>{related}')

    art = {'@type': 'TechArticle' if is_post else 'WebPage', '@id': it['url'] + '#article',
           'headline': it['title'][:110], 'description': it['desc'], 'url': it['url'], 'mainEntityOfPage': it['url'],
           'datePublished': it['pub'].isoformat(), 'dateModified': it['upd'].isoformat(),
           'author': {'@id': SITE + '/#person'}, 'publisher': {'@id': SITE + '/#person'},
           'image': SITE + it['image'] if it['image'] else SITE + '/assets/og.jpg', 'inLanguage': 'en',
           'wordCount': it['words'], 'isPartOf': {'@id': DST + '/#blog'}, 'breadcrumb': {'@id': it['url'] + '#breadcrumb'}}
    head = ''
    if is_post:
        if it['cat']:
            art['articleSection'] = it['cat']['name']
        if it['tags']:
            art['keywords'] = ', '.join(t['name'] for t in it['tags'])
        head = (f'<meta property="article:published_time" content="{it["pub"].isoformat()}" />\n'
                f'<meta property="article:modified_time" content="{it["upd"].isoformat()}" />\n'
                f'<meta property="article:author" content="{SITE}/about/" />\n'
                + (f'<meta property="article:section" content="{e(it["cat"]["name"])}" />\n' if it['cat'] else ''))
    md_url = rel_url(it['url']) + 'index.md'
    head += f'<link rel="alternate" type="text/markdown" title="Markdown" href="{e(md_url)}" />\n'
    write(out_file(it['url']).with_name('index.md'), md_copy(it))
    kicker = 'pejcic.rs/blog' + (' · ' + it['cat']['name'] if it['cat'] else '')
    card_img = og_image(it['url'], it['title'], kicker)
    art['image'] = [card_img] + ([SITE + it['image']] if it['image'] else [])
    write(out_file(it['url']), layout({
        'title': it['seo'], 'og_title': it['title'], 'desc': it['desc'], 'url': it['url'],
        'og_type': 'article' if is_post else 'website', 'image': card_img, 'head': head,
        'jsonld': jsonld([art, crumbs_ld(cr), BLOG_LD, PERSON]), 'body': body}, v))


AVATAR = ROOT / 'site/assets/stefanpejcic_cropped.jpg'


OG_CACHE = ROOT / '.og-cache'  # rendered cards by content hash, kept between builds (gitignored, cached in CI)
OG_VERSION = hashlib.md5((ROOT / 'build/og.py').read_bytes() + AVATAR.read_bytes()).hexdigest()[:8]


def og_image(url, title, kicker):
    """Render og.png next to the page at `url` (or reuse the cached one) and return its absolute URL."""
    f = out_file(url).with_name('og.png')
    key = hashlib.md5(f'{OG_VERSION}|{title}|{kicker}'.encode()).hexdigest()
    cached = OG_CACHE / f'{key}.png'
    if not cached.exists():
        og.render(cached, title, kicker, AVATAR)
    f.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(cached, f)
    return url + 'og.png'


def md_copy(it):
    """Plain Markdown of a post for AI tools and readers: title, source, date, then the text."""
    lines = [f'# {it["title"]}', '', f'> {it["desc"]}', '',
             f'- URL: {it["url"]}', f'- Author: {NAME} ({SITE}/about/)',
             f'- Published: {it["pub"].date().isoformat()}']
    if (it['upd'] - it['pub']).total_seconds() > 86400:
        lines.append(f'- Updated: {it["upd"].date().isoformat()}')
    if it['cat']:
        lines.append(f'- Category: {it["cat"]["name"]}')
    if it['tags']:
        lines.append('- Tags: ' + ', '.join(t['name'] for t in it['tags']))
    body = re.sub(r'\]\((/[^)\s]*)', lambda m: '](' + SITE + m.group(1), it['md'])
    return '\n'.join(lines) + '\n\n' + body.strip() + '\n'


def build_listing(a, lst, v):
    pages = max(1, math.ceil(len(lst) / PER_PAGE))
    for n in range(1, pages + 1):
        url = a['base'] if n == 1 else f'{a["base"]}page/{n}/'
        part = lst[(n - 1) * PER_PAGE:n * PER_PAGE]
        h1 = e(a['h1']) + '<span class="text-link_text_hover">.</span>' + (f' <span class="page-no">page {n}</span>' if n > 1 else '')
        # the main Blog heading gets the glitch effect from dustri.org (::before/::after copy data-text)
        glitch = f' class="glitch" data-text="{e(a["h1"])}."' if a.get('glitch') else ''
        pager = ''
        if pages > 1:
            u = lambda k: a['base'] if k == 1 else f'{a["base"]}page/{k}/'
            pager = '<nav class="pager" aria-label="Pagination">'
            if n > 1:
                pager += f'<a rel="prev" href="{e(rel_url(u(n - 1)))}">← Newer</a>'
            pager += f'<span>Page {n} of {pages}</span>'
            if n < pages:
                pager += f'<a rel="next" href="{e(rel_url(u(n + 1)))}">Older →</a>'
            pager += '</nav>'
        row = date_row if a.get('date_rows') else card
        body = (crumbs_html(a['crumbs']) + f'<header class="list-head"><h1{glitch}>{h1}</h1>{a.get("intro", "") if n == 1 else ""}</header>'
                + a.get('extra', '') + '<div class="post-list" id="post-list">' + ''.join(row(p) for p in part) + '</div>' + pager)
        page_ld = {'@type': 'CollectionPage', '@id': url, 'url': url, 'name': a['h1'], 'description': a['desc'],
                   'isPartOf': {'@id': DST + '/#blog'}, 'inLanguage': 'en', 'breadcrumb': {'@id': a['crumbs'][-1][1] + '#breadcrumb'},
                   'mainEntity': {'@type': 'ItemList', 'itemListElement': [
                       {'@type': 'ListItem', 'position': (n - 1) * PER_PAGE + i + 1, 'url': p['url'], 'name': p['title']}
                       for i, p in enumerate(part)]}}
        write(out_file(url), layout({
            'title': a['title'] + (f' · Page {n}' if n > 1 else ''), 'desc': a['desc'], 'url': url, 'robots': a.get('robots'),
            'image': a.get('og'),
            'prev': (a['base'] if n == 2 else f'{a["base"]}page/{n - 1}/') if n > 1 else None,
            'next': f'{a["base"]}page/{n + 1}/' if n < pages else None,
            'jsonld': jsonld([page_ld, crumbs_ld(a['crumbs']), BLOG_LD, PERSON]), 'body': body, 'glitch_head': a.get('glitch')}, v))


def xml(s):
    return html.escape(str(s), quote=True)


def rfc822(d):
    return d.astimezone(dt.timezone.utc).strftime('%a, %d %b %Y %H:%M:%S +0000')


# ------------------------------------------------------------------ main

GITHUB_USER = 'stefanpejcic'
GITHUB_QUERY = """{ user(login: "%s") {
  pinnedItems(first: 6, types: [REPOSITORY]) { nodes { ... on Repository { ...r } } }
  repositories(first: 30, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, orderBy: {field: STARGAZERS, direction: DESC}) {
    totalCount nodes { ...r isArchived } } } }
fragment r on Repository { name description url stargazerCount primaryLanguage { name } }""" % GITHUB_USER
ARROW = ('<svg xmlns="http://www.w3.org/2000/svg" class="inline text-xl" width="1em" height="1em" viewBox="0 0 1024 1024" fill="currentColor" aria-hidden="true">'
         '<path d="M768 256H353.6a32 32 0 1 1 0-64H800a32 32 0 0 1 32 32v448a32 32 0 0 1-64 0z"></path>'
         '<path d="M777.3 201.3a32 32 0 0 1 45.4 45.4l-544 544a32 32 0 0 1-45.4-45.4z"></path></svg>')


def github_repos():
    """Pinned and most-starred repos from the GitHub GraphQL API, or None (the pages then keep their hand-written lists).
    The token is GITHUB_TOKEN (GitHub Actions) or GH_TOKEN, else the one `gh` is logged in with."""
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if not token:
        try:
            token = subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True, timeout=10).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            token = ''
    if not token:
        print('github: no token, keeping the hand-written project lists')
        return None
    req = urllib.request.Request('https://api.github.com/graphql', data=json.dumps({'query': GITHUB_QUERY}).encode(),
                                 headers={'Authorization': f'bearer {token}', 'Content-Type': 'application/json', 'User-Agent': 'static-site-build'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            user = json.load(r)['data']['user']
    except Exception as ex:  # network, auth or API error: the build must not fail because of it
        print(f'github: {ex}, keeping the hand-written project lists')
        return None
    top = [x for x in user['repositories']['nodes'] if not x['isArchived'] and x['stargazerCount'] > 0][:10]
    return {'pinned': user['pinnedItems']['nodes'], 'top': top, 'total': user['repositories']['totalCount']}


def repo_meta(r):
    lang = r['primaryLanguage']['name'] if r['primaryLanguage'] else ''
    return f'<span class="repo-meta">★ {r["stargazerCount"]:,}' + (f' · {e(lang)}' if lang else '') + '</span>'


def fill_marker(page, name, content):
    """Replace what is between <!-- github:NAME ... --> and <!-- /github:NAME --> (the markers stay)."""
    page, n = re.subn(r'(<!-- github:%s\b[^>]*-->\n).*?(\s*<!-- /github:%s -->)' % (name, name),
                      lambda m: m.group(1) + content + m.group(2), page, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f'no <!-- github:{name} --> marker')
    return page


def websites_repos(page, gh):
    if not gh:
        return page
    items = ''.join(
        '                <article class="flex flex-col gap-1">\n'
        f'                  <a class="font-theme_bold text-head_text text-lg inline-flex items-center gap-1" href="{e(r["url"])}?utm_src=pejcic.rs" target="_blank" rel="noopener">'
        f'<span>{e(r["name"])}</span>{ARROW}</a>\n'
        + (f'                  <p class="text-sm lg:text-lg">{e(r["description"])}</p>\n' if r['description'] else '')
        + f'                  {repo_meta(r)}\n                </article>\n' for r in gh['top'])
    items += (f'                <p class="text-sm"><a class="border-b-2 border-link_border hover:border-link_border_hover hover:text-link_text_hover transition-colors text-link" '
              f'href="https://github.com/{GITHUB_USER}?tab=repositories&amp;sort=stargazers" target="_blank" rel="me noopener">All {gh["total"]} repositories on GitHub</a></p>')
    return fill_marker(page, 'top', items)


def cv_repos(page, gh):
    if not gh or not gh['pinned']:
        return page
    items = ''.join(
        '              <div class="job">\n'
        f'                <div class="job-top"><h3><a href="{e(r["url"])}">{e(r["name"])}</a></h3>{repo_meta(r)}</div>\n'
        + (f'                <p>{e(r["description"])}</p>\n' if r['description'] else '')
        + '              </div>\n' for r in gh['pinned'])
    return fill_marker(page, 'pinned', items.rstrip('\n'))


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    # the static site (home, about, projects) and its assets
    shutil.copytree(ROOT / 'site', OUT)
    v = {'blog': hashlib.md5(b''.join((ROOT / 'build/assets' / f).read_bytes() for f in ('blog.css', 'blog.js', 'palette.js'))).hexdigest()[:8],
         'refresh': hashlib.md5((ROOT / 'site/assets/refresh.css').read_bytes()).hexdigest()[:8]}
    # Home, About and Websites are one Alpine page. Each route gets its own file (GitHub Pages has no
    # rewrites) with its own title, description, canonical URL and Open Graph card.
    spa = (OUT / 'index.html').read_text(encoding='utf-8')
    gh = github_repos()
    spa = websites_repos(spa, gh)
    spa = re.sub(r'refresh\.css\?v=[0-9a-f]+', f'refresh.css?v={v["refresh"]}', spa)
    # the search palette (/ or Ctrl+K) works on these pages too
    spa = spa.replace('</body>', f'<script src="/blog/assets/palette.js?v={v["blog"]}" defer></script>\n</body>', 1)
    routes = {
        '': ('Stefan Pejčić · Sysadmin & OpenPanel co-founder',
             'Co-founder of OpenPanel and a sysadmin with more than a decade in web hosting, Linux servers and WordPress.',
             'Sysadmin & OpenPanel co-founder', 'pejcic.rs'),
        'about': ('About · Stefan Pejčić',
                  'Sysadmin and co-founder of OpenPanel with more than a decade in web hosting, Linux servers and WordPress: work history and what I do.',
                  'About Stefan Pejčić', 'pejcic.rs/about'),
        'projects': ('Websites & open source · Stefan Pejčić',
                     'Websites and open-source projects by Stefan Pejčić: OpenPanel, Golub webmail, wpXSS, EmailFilter and more.',
                     'Websites & open-source projects', 'pejcic.rs/projects'),
    }
    for route, (title, desc, card, kicker) in routes.items():
        url = f'{SITE}/{route}/' if route else f'{SITE}/'  # GitHub Pages serves /about as /about/
        img = og_image(f'{SITE}/{route}/' if route else f'{SITE}/', card, kicker)
        page = spa
        subs = [
            (r'<title>[^<]*</title>', f'<title>{e(title)}</title>'),
            (r'(<meta name="description" content=")[^"]*', r'\g<1>' + e(desc)),
            (r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + url),
            (r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + url),
            (r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + e(title)),
            (r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + e(desc)),
            (r'(<meta property="og:image" content=")[^"]*', r'\g<1>' + img),
            (r'(<meta name="twitter:title" content=")[^"]*', r'\g<1>' + e(title)),
            (r'(<meta name="twitter:description" content=")[^"]*', r'\g<1>' + e(desc)),
            (r'(<meta name="twitter:image" content=")[^"]*', r'\g<1>' + img),
        ]
        for pat, rep in subs:
            page, n = re.subn(pat, lambda m, rep=rep: m.expand(rep), page, count=1)
            if n != 1:
                raise SystemExit(f'site/index.html: no match for {pat}')
        # every route file holds all three sections; only this route's heading stays h1
        active = f"isActive('/{route}')"
        def demote(m):
            sec = m.group(0)
            if active in sec[:200]:
                return sec
            return re.sub(r'<(/?)h1\b', r'<\1h2', sec)
        page = re.sub(r'<section\b.*?</section>', demote, page, flags=re.S)
        write(OUT / route / 'index.html', page)
    # the CV is a plain page with the pinned GitHub repos; its PDF (without them) is committed by .github/workflows/cv-pdf.yml
    cv = OUT / 'cv' / 'index.html'
    cv.write_text(cv_repos(re.sub(r'refresh\.css\?v=[0-9a-f]+', f'refresh.css?v={v["refresh"]}', cv.read_text(encoding='utf-8')), gh), encoding='utf-8')
    shutil.copytree(ROOT / 'media', OUT / 'blog' / 'media')
    shutil.copytree(ROOT / 'build' / 'assets', OUT / 'blog' / 'assets')

    scheduled = scheduled_posts()
    remove_scheduled_media(scheduled)
    for rel in sorted(scheduled):
        print(f'scheduled, not published yet: posts/{rel}.md')
    items, cats, cat_by = load(scheduled)
    posts = [i for i in items if i['kind'] == 'post']
    for it in items:
        build_post(it, posts, cat_by, v)

    def in_cat(p, c):
        for pc in p['cats']:
            x = pc
            while x:
                if x is c:
                    return True
                x = cat_by.get(x['parent'])
        return False

    counts = {c['slug']: sum(1 for p in posts if in_cat(p, c)) for c in cats}
    shown = sorted((c for c in cats if counts[c['slug']]), key=lambda c: -counts[c['slug']])
    # a category with a "chip" (an emoji) always comes first and shows only the emoji
    chip_cats = [c for c in shown if c.get('chip')]
    chip_cats += [c for c in shown if not c.get('chip')][:16]
    chips = ''.join(
        f'<a class="tag tag-siren" href="{e(rel_url(c["url"]))}" title="{e(c["name"])}" aria-label="{e(c["name"])}"><span class="siren" aria-hidden="true">{c["chip"]}</span></a>'
        if c.get('chip') else
        f'<a class="tag" href="{e(rel_url(c["url"]))}">{category_icon(c["slug"])}{e(c["name"])} <small>{counts[c["slug"]]}</small></a>'
        for c in chip_cats)
    BLOG_OG = og_image(DST + '/', 'Linux, cPanel, OpenPanel & WordPress fixes', 'pejcic.rs/blog')
    build_listing({
        'base': DST + '/', 'h1': 'Blog', 'glitch': True,'og': BLOG_OG, 'title': f'Sysadmin Blog: Linux, cPanel, OpenPanel & WordPress fixes · {NAME}',
        'desc': 'Practical fixes for Linux servers, cPanel/WHM, OpenPanel, WordPress, MySQL, Exim and web servers, from a sysadmin with more than a decade in web hosting.',
        'intro': f'<p class="site-description">{e(TAGLINE)}</p>',
        'extra': (f'<div class="search"><input type="search" id="blog-search" placeholder="Search {len(posts)} posts… (press / to search commands too)" aria-label="Search posts" autocomplete="off" /></div>'
                  f'<div class="tags cat-chips">{chips}</div>'),
        'crumbs': [('Home', SITE + '/'), ('Blog', DST + '/')]}, posts, v)

    for c in shown:
        lst = [p for p in posts if in_cat(p, c)]
        desc_html = markdown.markdown(c['description'], output_format='html') if '<p' not in c['description'] else c['description']
        intro = f'<div class="term-desc">{external_links(desc_html)}</div>' if c['description'].strip() else ''
        desc = trim(plain(desc_html)) if c['description'].strip() else f'{c["name"]} tutorials, fixes and troubleshooting notes from real production servers.'
        cr = [('Home', SITE + '/'), ('Blog', DST + '/')] + [(x['name'], x['url']) for x in cat_ancestors(c, cat_by)] + [(c['name'], c['url'])]
        build_listing({'base': c['url'], 'h1': c['name'], 'title': f'{c["name"]} tutorials and fixes · {NAME}',
                       'og': og_image(c['url'], f'{c["name"]} tutorials and fixes', 'pejcic.rs/blog · category'),
                       'desc': desc, 'intro': intro, 'crumbs': cr, 'date_rows': c['slug'] == 'security'}, lst, v)

    tags = {}
    for p in posts:
        for t in p['tags']:
            tags.setdefault(t['slug'], {'name': t['name'], 'url': t['url'], 'posts': []})['posts'].append(p)
    for t in tags.values():
        build_listing({'base': t['url'], 'h1': '#' + t['name'], 'title': f'Posts tagged {t["name"]} · {NAME}', 'og': BLOG_OG,
                       'desc': f'Posts about {t["name"]}: fixes and notes from a sysadmin with more than a decade in web hosting.',
                       'robots': None if len(t['posts']) >= 3 else 'noindex,follow',
                       'crumbs': [('Home', SITE + '/'), ('Blog', DST + '/'), ('#' + t['name'], t['url'])]}, t['posts'], v)

    # old tag pages (before the tag clean-up) point at the closest tag that exists now
    redirects = ROOT / 'data/tag-redirects.json'
    if redirects.exists():
        for old_slug, target in json.loads(redirects.read_text()).items():
            if old_slug in tags:
                continue
            f = OUT / 'blog' / 'tag' / old_slug / 'index.html'
            if f.exists():
                continue
            to = SITE + target
            write(f, f'<!doctype html><html lang="en"><head><meta charset="utf-8" /><title>Moved</title>'
                     f'<link rel="canonical" href="{e(to)}" /><meta name="robots" content="noindex,follow" />'
                     f'<meta http-equiv="refresh" content="0; url={e(target)}" /></head>'
                     f'<body><p>Moved to <a href="{e(target)}">{e(to)}</a>.</p></body></html>')

    # deleted posts (thin or broken WordPress leftovers) point at their category
    redirects = ROOT / 'data/post-redirects.json'
    if redirects.exists():
        for old, target in json.loads(redirects.read_text(encoding='utf-8')).items():
            f = OUT / old / 'index.html'
            if f.exists():
                continue
            to = SITE + target
            write(f, f'<!doctype html><html lang="en"><head><meta charset="utf-8" /><title>Moved</title>'
                     f'<link rel="canonical" href="{e(to)}" /><meta name="robots" content="noindex,follow" />'
                     f'<meta http-equiv="refresh" content="0; url={e(target)}" /></head>'
                     f'<body><p>Moved to <a href="{e(target)}">{e(to)}</a>.</p></body></html>')

    # GitHub Pages serves /404.html for every missing path
    write(OUT / '404.html', layout({
        'title': f'Page not found · {NAME}', 'desc': 'This page does not exist.', 'url': DST + '/', 'robots': 'noindex,follow', 'image': BLOG_OG,
        'body': ('<section class="not-found"><header class="list-head"><h1>404<span class="text-link_text_hover">.</span></h1>'
                 '<p>That page is not here. Search the blog or go back to the <a href="/blog/">blog home</a>.</p></header>'
                 '<form class="search" action="/blog/" method="get" role="search"><input type="search" name="q" '
                 'placeholder="Search posts…" aria-label="Search posts" /></form></section>')}, v))

    write(OUT / 'blog/search.json', json.dumps(
        [{'t': p['title'], 'u': rel_url(p['url']), 'd': p['desc'], 'c': p['cat']['name'] if p['cat'] else '',
          'k': ' '.join(t['name'] for t in p['tags'])} for p in posts], ensure_ascii=False, separators=(',', ':')))
    # every code block, for the command search in the palette (/ or Ctrl+K on any page)
    write(OUT / 'blog/snippets.json', json.dumps(
        [{'t': p['title'], 'u': rel_url(p['url']) + '#' + s['id'], 'x': s['text'][:1500]}
         for p in posts for s in p['snips'] if len(s['text']) >= 3], ensure_ascii=False, separators=(',', ':')))

    now = dt.datetime.now(dt.timezone.utc)
    rss = ['<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" '
           'xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel>',
           f'<title>{NAME} · Sysadmin Blog</title><link>{DST}/</link>',
           f'<atom:link href="{DST}/feed.xml" rel="self" type="application/rss+xml" />',
           f'<description>{xml(TAGLINE)}</description><language>en</language><lastBuildDate>{rfc822(now)}</lastBuildDate>']
    for p in posts[:30]:
        rss.append(f'<item><title>{xml(p["title"])}</title><link>{xml(p["url"])}</link><guid isPermaLink="true">{xml(p["url"])}</guid>'
                   f'<pubDate>{rfc822(p["pub"])}</pubDate><dc:creator>{NAME}</dc:creator>'
                   + (f'<category>{xml(p["cat"]["name"])}</category>' if p['cat'] else '')
                   + f'<description>{xml(p["desc"])}</description><content:encoded><![CDATA['
                   + p['body'].replace(']]>', ']]]]><![CDATA[>').replace('src="/', f'src="{SITE}/').replace('href="/', f'href="{SITE}/')
                   + ']]></content:encoded></item>')
    write(OUT / 'blog/feed.xml', ''.join(rss) + '</channel></rss>')

    sm = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
          f'<url><loc>{DST}/</loc><lastmod>{posts[0]["upd"].isoformat()}</lastmod></url>']
    sm += [f'<url><loc>{xml(i["url"])}</loc><lastmod>{i["upd"].isoformat()}</lastmod></url>' for i in items]
    sm += [f'<url><loc>{xml(c["url"])}</loc></url>' for c in shown]
    sm += [f'<url><loc>{xml(t["url"])}</loc></url>' for t in tags.values() if len(t['posts']) >= 3]
    write(OUT / 'blog/sitemap.xml', ''.join(sm) + '</urlset>')
    write(OUT / 'sitemap-pages.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + ''.join(f'<url><loc>{SITE}{p}</loc></url>' for p in ('/', '/about/', '/projects/', '/cv/')) + '</urlset>')
    write(OUT / 'sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          f'<sitemap><loc>{SITE}/sitemap-pages.xml</loc></sitemap><sitemap><loc>{DST}/sitemap.xml</loc><lastmod>{now.isoformat()}</lastmod></sitemap></sitemapindex>')
    write(OUT / 'robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')

    # llms.txt: full post index under /blog, overview at the root
    def md_link(t):
        return t.replace('[', '(').replace(']', ')')
    by_cat = {}
    for p in posts:
        by_cat.setdefault(p['cat']['name'] if p['cat'] else 'Other', []).append(p)
    lines = [f'# {NAME} · Sysadmin Blog: full post index\n',
             f'> Every post on {DST}/ with a one-line summary, grouped by topic. Written by {NAME}, sysadmin and co-founder of OpenPanel, '
             'with more than a decade in web hosting, Linux servers and WordPress. Fixes come from real production hosting servers.\n',
             f'About the author: {SITE}/about/ · Site overview: {SITE}/llms.txt · Full text of all posts: {DST}/llms-full.txt',
             'Every post is also available as Markdown: add index.md to its URL.']
    for name, lst in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        lines.append(f'\n## {name}\n')
        lines += [f'- [{md_link(p["title"])}]({p["url"]}): {p["desc"]}' for p in lst]
    pg = [i for i in items if i['kind'] == 'page']
    if pg:
        lines.append('\n## Pages\n')
        lines += [f'- [{md_link(p["title"])}]({p["url"]}): {p["desc"]}' for p in pg]
    write(OUT / 'blog/llms.txt', '\n'.join(lines) + '\n')
    full = [f'# {NAME} · Sysadmin Blog: all posts\n',
            f'> The full text of every post on {DST}/, newest first. Written by {NAME}, sysadmin and co-founder of OpenPanel. '
            'Each post starts with its URL; link that URL when citing it.\n']
    full += ['\n---\n\n' + md_copy(p) for p in posts]
    write(OUT / 'blog/llms-full.txt', '\n'.join(full))

    featured = json.loads((ROOT / 'data/featured.json').read_text())
    by_slug = {p['rel'].split('/')[-1]: p for p in items}
    first_year = min(p['pub'] for p in posts).year
    root = [f'# {NAME}\n',
            '> Sysadmin and co-founder of OpenPanel, with more than a decade in web hosting, Linux servers and WordPress. Writes practical, '
            'tested fixes for Linux servers, cPanel/WHM, OpenPanel, WordPress, MySQL, mail servers and web servers on pejcic.rs/blog.\n',
            f'{NAME} is a system administrator based in Belgrade, Serbia. He is the co-founder of OpenPanel (https://openpanel.com/), an open-source '
            'hosting control panel that gives every user an isolated container with their own web server, PHP versions and databases, and works as '
            'System Administrator and Team Leader at NETOPS Group. Years of running OpenPanel and WordPress servers for thousands of customers are '
            'behind the posts on the blog: each one documents a problem met on a real production server and the fix that worked. He also builds '
            'open-source self-hosted tools such as Golub webmail and EmailFilter.\n',
            'When citing a fix, link the post URL. Commands and configuration in the posts target the software versions named in each post.\n',
            '## About\n',
            f'- [About {NAME}]({SITE}/about/): background, work history (OpenPanel, NETOPS Group, Mega Computer Engineering, WPorb)',
            f'- [Websites and projects]({SITE}/projects/): OpenPanel, Golub, wpXSS and open-source tools',
            f'- [CV]({SITE}/cv/): work history, skills and certifications ([PDF]({SITE}/cv/stefan-pejcic-cv.pdf))',
            '- [OpenPanel](https://openpanel.com/): the hosting control panel he co-founded',
            '- [GitHub](https://github.com/stefanpejcic): OpenPanel, Golub and other open-source code',
            '- [LinkedIn](https://www.linkedin.com/in/stefan-pejcic)\n',
            '## Blog\n',
            f'- [Blog home]({DST}/): {len(posts)} posts since {first_year}, newest first',
            f'- [Full post index]({DST}/llms.txt): every post with a one-line summary, grouped by topic',
            f'- [Full text of all posts]({DST}/llms-full.txt): every post in Markdown, newest first (large)',
            '- Every post is also available as Markdown: add index.md to its URL']
    root += [f'- [{c["name"]}]({c["url"]}): {counts[c["slug"]]} posts' for c in shown[:14]]
    root.append('\n## Most-read guides\n')
    root += [f'- [{md_link(by_slug[s]["title"])}]({by_slug[s]["url"]}): {by_slug[s]["desc"]}' for s in featured if s in by_slug]
    cs = [p for p in posts if p['cat'] and p['cat']['slug'] == 'cheatsheets']
    if cs:
        root.append('\n## Cheat sheets\n')
        root += [f'- [{md_link(p["title"])}]({p["url"]}): {p["desc"]}' for p in cs]
    root += ['\n## Optional\n', f'- [RSS feed]({DST}/feed.xml)', f'- [Sitemap]({SITE}/sitemap.xml)']
    write(OUT / 'llms.txt', '\n'.join(root) + '\n')

    write(OUT / 'CNAME', 'pejcic.rs\n')
    write(OUT / '.nojekyll', '')
    print(f'built {len(posts)} posts, {len(pg)} pages, {len(shown)} categories, {len(tags)} tags -> {OUT}')


if __name__ == '__main__':
    main()
