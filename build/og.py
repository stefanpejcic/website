"""Open Graph images (1200x630) for pejcic.rs, drawn with Pillow in the site's style."""
import math
import re
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE / 'fonts'
W, H = 1200, 630
BG = (17, 17, 17)
HEAD = (234, 234, 234)
TEXT = (177, 177, 177)
MUTED = (130, 130, 130)
LINE = (58, 58, 58)
ACCENT = (99, 102, 241)
GRADIENT = [(217, 70, 239), (220, 38, 38), (251, 146, 60)]  # the site's top bar
PAD = 72

# emoji and pictographs: the fonts do not have them, drop them from the text
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⃣←-⇿⌀-⏿]')


def clean(text):
    return re.sub(r'\s{2,}', ' ', EMOJI.sub('', text)).strip(' -–—:')


@lru_cache(maxsize=None)
def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


@lru_cache(maxsize=1)
def avatar(src):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    side = int(min(w, h) * 0.62)          # head and shoulders of the portrait photo
    left, top = (w - side) // 2, int(h * 0.04)
    im = im.crop((left, top, left + side, top + side)).resize((88, 88), Image.LANCZOS)
    mask = Image.new('L', (88 * 4, 88 * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 88 * 4 - 1, 88 * 4 - 1), fill=255)
    return im, mask.resize((88, 88), Image.LANCZOS)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if draw.textlength(test, font=fnt) <= width:
            cur = test
            continue
        if cur:
            lines.append(cur)
        # a single word longer than the line (paths, setting names): break it
        while draw.textlength(w, font=fnt) > width:
            cut = len(w)
            while cut > 1 and draw.textlength(w[:cut], font=fnt) > width:
                cut -= 1
            lines.append(w[:cut])
            w = w[cut:]
        cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_title(draw, text, box_w, box_h):
    for size in (68, 62, 56, 50, 46, 42, 38, 34):
        fnt = font('JetBrainsMono-Bold.ttf', size)
        lines = wrap(draw, text, fnt, box_w)
        lh = int(size * 1.22)
        if len(lines) * lh <= box_h:
            return fnt, lines, lh
    fnt = font('JetBrainsMono-Bold.ttf', 34)
    lh = int(34 * 1.22)
    lines = wrap(draw, text, fnt, box_w)[: box_h // lh]
    lines[-1] = lines[-1].rstrip(' .,') + '…'
    return fnt, lines, lh


@lru_cache(maxsize=None)
def _bar(h):
    bar = Image.new('RGB', (W, h))
    px = bar.load()
    for x in range(W):
        t = x / (W - 1) * (len(GRADIENT) - 1)
        i = min(int(t), len(GRADIENT) - 2)
        f = t - i
        c = tuple(int(GRADIENT[i][k] + (GRADIENT[i + 1][k] - GRADIENT[i][k]) * f) for k in range(3))
        for yy in range(h):
            px[x, yy] = c
    return bar


def gradient_bar(img, y, h):
    img.paste(_bar(h), (0, y))


def squiggle(draw, y, x0, x1):
    pts = [(x, y + 4 * math.sin((x - x0) / 9.0)) for x in range(x0, x1 + 1, 2)]
    draw.line(pts, fill=LINE, width=3, joint='curve')


def render(out, title, kicker, avatar_src, name='Stefan Pejčić', motto='SysAdmin by day, fighting crime by night'):
    """kicker: small line above the title, e.g. 'pejcic.rs/blog · cPanel'."""
    img = Image.new('RGB', (W, H), BG)
    gradient_bar(img, 0, 8)
    d = ImageDraw.Draw(img)

    k = font('JetBrainsMono-Regular.ttf', 28)
    d.text((PAD, 66), kicker, font=k, fill=MUTED)

    title = clean(title) or 'pejcic.rs'
    fnt, lines, lh = fit_title(d, title, W - 2 * PAD, 300)
    y = 128 + (300 - len(lines) * lh) // 2
    for i, line in enumerate(lines):
        d.text((PAD, y + i * lh), line, font=fnt, fill=HEAD)
    # the blue dot the site puts after headings
    last_w = d.textlength(lines[-1], font=fnt)
    if not lines[-1].endswith(('.', '…', '?', '!')) and PAD + last_w + fnt.size * 0.6 < W - PAD:
        d.text((PAD + last_w, y + (len(lines) - 1) * lh), '.', font=fnt, fill=ACCENT)

    squiggle(d, 470, PAD, W - PAD)

    av, mask = avatar(str(avatar_src))
    img.paste(av, (PAD, 506), mask)
    d.text((PAD + 112, 512), name, font=font('Inter-SemiBold.ttf', 32), fill=HEAD)
    d.text((PAD + 112, 556), motto, font=font('Inter-Regular.ttf', 24), fill=TEXT)
    site = 'pejcic.rs'
    sf = font('JetBrainsMono-Bold.ttf', 34)
    sw = d.textlength(site, font=sf)
    d.text((W - PAD - sw - sf.size * 0.6, 528), site, font=sf, fill=HEAD)
    d.text((W - PAD - sf.size * 0.6, 528), '.', font=sf, fill=ACCENT)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, 'PNG', compress_level=6)
