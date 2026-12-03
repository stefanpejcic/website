#!/usr/bin/env python3
"""Assign tags from a controlled vocabulary (data/tag-vocabulary.json) to every post.

usage: python3 build/retag.py [--write]

Scores each vocabulary tag on the post's title (x5), headings (x2) and body text (x1 per
mention, counted once it appears at least twice), keeps the best five, drops tags that
only repeat the primary category, and drops tags with fewer than MIN_POSTS posts overall.
Without --write it prints a report. With --write it rewrites the `tags:` line of every
post and writes data/tags.json and data/tag-redirects.json (old tag slug -> new URL path).
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_POSTS = 3
MAX_TAGS = 5


def read(path):
    with open(path, encoding='utf-8', newline='') as fh:  # keep CRLF / lone CR inside posts as they are
        text = fh.read()
    end = text.index('\n---\n', 4)
    head, body = text[4:end], text[end + 5:]
    meta = {}
    for line in head.splitlines():
        if line.strip():
            k, v = line.split(':', 1)
            meta[k.strip()] = json.loads(v.strip())
    return text, head, body, meta


def main():
    write = '--write' in sys.argv
    vocab = json.loads((ROOT / 'data/tag-vocabulary.json').read_text())
    cats = {c['slug']: c for c in json.loads((ROOT / 'data/categories.json').read_text())}
    pats = {t['slug']: re.compile(t['match'], 0 if t.get('case') else re.I) for t in vocab}
    title_only = {t['slug'] for t in vocab if t.get('title_only')}
    names = {t['slug']: t['name'] for t in vocab}
    same_as_cat = {t['slug']: set(t.get('categories', [])) for t in vocab}

    posts = []
    for f in sorted((ROOT / 'posts').rglob('*.md')):
        text, head, body, meta = read(f)
        title = meta['title']
        heads = ' '.join(re.findall(r'^#{2,4} (.+)$', body, re.M))
        prose = re.sub(r'```.*?```', ' ', body, flags=re.S)
        code = ' '.join(re.findall(r'```(.*?)```', body, flags=re.S))
        scores = {}
        for slug, p in pats.items():
            s = 5 * len(p.findall(title)) + 2 * len(p.findall(heads))
            n = len(p.findall(prose)) + len(p.findall(code))
            if slug in title_only and not s:
                continue  # broad topics only when the title or a heading is about them
            if n >= 2:
                s += min(n, 6)
            if s:
                scores[slug] = s
        primary = meta.get('categories', [''])[0]
        for slug in list(scores):
            if primary in same_as_cat[slug]:
                del scores[slug]
        ranked = sorted(scores, key=lambda k: (-scores[k], k))
        # a tag needs a title/heading hit or a strong body signal
        keep = [k for k in ranked if scores[k] >= 4][:MAX_TAGS]
        posts.append({'file': f, 'text': text, 'head': head, 'meta': meta, 'tags': keep, 'old': meta.get('tags', [])})

    use = collections.Counter(t for p in posts for t in p['tags'])
    for p in posts:
        p['tags'] = [t for t in p['tags'] if use[t] >= MIN_POSTS]
    use = collections.Counter(t for p in posts for t in p['tags'])

    per = collections.Counter(len(p['tags']) for p in posts)
    print('tags per post:', dict(sorted(per.items())))
    print('tags in use:', len(use))
    print(', '.join(f'{names[k]} {v}' for k, v in use.most_common()))
    unused = [names[t['slug']] for t in vocab if not use[t['slug']]]
    print('vocabulary tags with < %d posts (not created): %s' % (MIN_POSTS, ', '.join(unused) or '-'))

    # old tag slug -> where its page goes now
    old_names = {t['slug']: t['name'] for t in json.loads((ROOT / 'data/tags.json').read_text())}
    redirects = {}
    by_old = collections.defaultdict(collections.Counter)
    for p in posts:
        for o in p['old']:
            for t in p['tags']:
                by_old[o.lower()][t] += 1
    name_to_slug = {v.lower(): k for k, v in old_names.items()}
    for oname_l, counter in by_old.items():
        oslug = name_to_slug.get(oname_l)
        if not oslug:
            continue
        target = counter.most_common(1)[0][0] if counter else None
        if oslug in use:
            continue  # same slug still exists
        redirects[oslug] = f'/blog/tag/{target}/' if target else '/blog/'
    for oslug in old_names:
        if oslug not in use and oslug not in redirects:
            redirects[oslug] = '/blog/'

    if '--sample' in sys.argv or not write:
        print('\nsample:')
        for p in posts[::37][:16]:
            print(f"- {p['meta']['title'][:70]}\n    old: {p['old']}\n    new: {[names[t] for t in p['tags']]}")

    if write:
        for p in posts:
            new_line = 'tags: ' + json.dumps([names[t] for t in p['tags']], ensure_ascii=False)
            if re.search(r'^tags: .*$', p['head'], re.M):
                head = re.sub(r'^tags: .*$', lambda m: new_line if p['tags'] else '', p['head'], flags=re.M)
            else:
                head = p['head'] + ('\n' + new_line if p['tags'] else '')
            head = re.sub(r'\n{2,}', '\n', head).strip('\n')
            with open(p['file'], 'w', encoding='utf-8', newline='') as fh:
                fh.write('---\n' + head + '\n---\n' + p['text'].split('\n---\n', 1)[1])
        (ROOT / 'data/tags.json').write_text(json.dumps(
            [{'slug': t['slug'], 'name': t['name']} for t in vocab if use[t['slug']]], ensure_ascii=False, indent=2) + '\n')
        (ROOT / 'data/tag-redirects.json').write_text(json.dumps(dict(sorted(redirects.items())), ensure_ascii=False, indent=2) + '\n')
        print(f'\nwrote tags for {len(posts)} posts, {len(use)} tags, {len(redirects)} old tag redirects')


if __name__ == '__main__':
    main()
