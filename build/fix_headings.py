#!/usr/bin/env python3
"""Normalise heading levels in posts/ and pages/: the highest level a file uses becomes ##
(h2), the next one ###, and so on, with skipped levels closed up. The page title is the only
h1. Headings inside fenced code blocks are left alone. usage: python3 build/fix_headings.py [--write]"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r'^(`{3,}|~{3,})')


def parts(text):
    """Split into (is_code, chunk) keeping fenced blocks intact."""
    out, buf, fence = [], [], None
    for line in text.splitlines(keepends=True):
        m = FENCE.match(line)
        if fence is None and m:
            if buf:
                out.append((False, ''.join(buf)))
            buf, fence = [line], m.group(1)
        elif fence is not None:
            buf.append(line)
            if line.strip().startswith(fence):
                out.append((True, ''.join(buf)))
                buf, fence = [], None
        else:
            buf.append(line)
    if buf:
        out.append((fence is not None, ''.join(buf)))
    return out


MD_H = re.compile(r'^(#{1,6})(?= )', re.M)
HTML_H = re.compile(r'<(/?)h([1-6])\b', re.I)

changed = 0
for f in sorted(list((ROOT / 'posts').rglob('*.md')) + list((ROOT / 'pages').rglob('*.md'))):
    with open(f, encoding='utf-8', newline='') as fh:
        text = fh.read()
    end = text.index('\n---\n', 4) + 5
    head, body = text[:end], text[end:]
    chunks = parts(body)
    levels = set()
    for code, c in chunks:
        if not code:
            levels |= {len(m.group(1)) for m in MD_H.finditer(c)}
            levels |= {int(m.group(2)) for m in HTML_H.finditer(c)}
    if not levels:
        continue
    # an h1 in the text is a section heading like h2 (the page title is the only h1)
    norm = sorted({2 if lv == 1 else lv for lv in levels})
    mapping = {lv: min(6, i + 2) for i, lv in enumerate(norm)}
    if 1 in levels:
        mapping[1] = mapping[2]
    if all(k == v for k, v in mapping.items()):
        continue
    new = ''.join(c if code else HTML_H.sub(lambda m: f'<{m.group(1)}h{mapping[int(m.group(2))]}', MD_H.sub(lambda m: '#' * mapping[len(m.group(1))], c))
                  for code, c in chunks)
    changed += 1
    print(f'{f.relative_to(ROOT)}: ' + ', '.join(f'h{k}->h{v}' for k, v in sorted(mapping.items()) if k != v))
    if '--write' in sys.argv:
        with open(f, 'w', encoding='utf-8', newline='') as fh:
            fh.write(head + new)
print(f'{changed} files {"changed" if "--write" in sys.argv else "would change"}')
