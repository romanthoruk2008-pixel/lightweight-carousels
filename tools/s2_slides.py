#!/usr/bin/env python3
"""S2 slide builder for Harda carousels (needs only Python 3 + Pillow + NumPy).

The image model draws ONLY the figure. Everything else (background, logo, headline,
marker bars, stars, body text, tier tiles, Harda slide, ending) is set here from
copy.json, so the type always matches the approved LW-CAR-0022 look.

  python3 tools/s2_slides.py prepare LW-CAR-0142            # all slides without a figure
  python3 tools/s2_slides.py place   LW-CAR-0142 3 raw.png  # figure image -> finished slide 3
  python3 tools/s2_slides.py place   LW-CAR-0206 3 raw.png a  # slides with two figures: a, then b
  python3 tools/s2_slides.py mini    quads raw.png           # small body map -> assets/mini/quads.png
  python3 tools/s2_slides.py fail    LW-CAR-0142 3 reason   # after the last failed attempt
  python3 tools/s2_slides.py pack    LW-CAR-0142            # JPGs + caption.txt + phone ZIP

Every command also updates manifest.json.

Logo swap for every future slide: replace the file named in LOGO below.
"""
import json, sys, zipfile, zlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parent.parent
FONTS = REPO / 'tools/fonts'
LOGO = REPO / 'assets/logo/harda-logo-full-v2.png'
W, H = 1080, 1350
BG, DARK, GREY, ACCENT, STAR0 = '#F0F1EB', '#16181A', '#5E5E5E', '#F26445', '#D6D6D2'
WINTER = False      # copy.json "theme": "winter" -> black background with falling snow
SEED = 0
TIER = {'S': '#F26445', 'A': '#FF9A52', 'B': '#FFD95A', 'C': '#3FCF5E', 'F': '#5BDCE3'}


def use_theme(copy, n=0):
    global WINTER, SEED, BG, DARK, GREY, STAR0, LOGO
    WINTER = copy.get('theme') == 'winter'
    SEED = zlib.crc32(f"{copy['carousel_id']}-{n}".encode())
    if WINTER:
        BG, DARK, GREY, STAR0 = '#0D0E12', '#FFFFFF', '#B9BEC6', '#43474F'
        LOGO = REPO / 'assets/logo/harda-logo-full-v2-dark.png'


def snow():
    """Black winter night: soft depth, three layers of falling snow, mist at the bottom."""
    rng = np.random.default_rng(SEED)
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    glow = np.exp(-((x / 0.75) ** 2 + ((y - 0.72) / 0.33) ** 2)) * 20
    mist = np.clip((y - 0.86) / 0.14, 0, 1) ** 1.6 * 46
    base = (glow + mist)[..., None] * np.array([0.86, 0.95, 1.12]) + np.array([13, 14, 18])
    im = Image.fromarray(np.clip(base, 0, 255).astype('uint8'))
    for count, r0, r1, blur, power in ((330, 1.0, 2.2, 0.6, 0.62), (75, 2.6, 4.6, 1.3, 0.60), (16, 9, 20, 6.5, 0.26)):
        m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
        for _ in range(count):
            cx, cy, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(r0, r1)
            quiet = 0.38 if 95 < cy < 560 else 1          # keep the headline area calm
            d.ellipse([cx - r, cy - r * 1.12, cx + r, cy + r * 1.12], fill=int(255 * power * quiet * rng.uniform(0.45, 1)))
        im.paste('#EAF1FA', (0, 0), m.filter(ImageFilter.GaussianBlur(blur)))
    return im


def font(name, size):
    return ImageFont.truetype(str(FONTS / f'{name}.otf'), size)


def head(size):
    return font('InterDisplay-Black', size)


def advances(s, f, track):
    """x offset of every glyph (kerning kept) and the total width."""
    # tracked headlines lose too much space between words, so give a little back
    gap = 0.10 * f.size if track else 0
    xs = [f.getlength(s[:i]) + track * f.size * i + gap * s[:i].count(' ') for i in range(len(s) + 1)]
    return xs, xs[-1] - track * f.size if s else 0


def width(s, f, track):
    return advances(s, f, track)[1]


def text(d, x, base, s, f, fill, track=0.0):
    xs, w = advances(s, f, track)
    if track:
        for ch, dx in zip(s, xs):
            d.text((x + dx, base), ch, font=f, fill=fill, anchor='ls')
    else:
        d.text((x, base), s, font=f, fill=fill, anchor='ls')
    return w


def bar(d, x, base, w, size, left=0.10, right=0.14):
    """Marker: a flat strip behind the LOWER part of the word, never a full box."""
    d.rectangle([x - size * left, base - size * 0.30, x + w + size * right, base + size * 0.19], fill=ACCENT)


def wrap(s, f, track, maxw):
    lines, cur = [], ''
    for word in s.split():
        t = f'{cur} {word}'.strip()
        if cur and width(t, f, track) > maxw:
            lines.append(cur); cur = word
        else:
            cur = t
    return lines + [cur]


def balanced(s, f, track, maxw):
    """Wrap without leaving one lonely word on the last line."""
    lines = wrap(s, f, track, maxw)
    if len(lines) > 1:
        lo = maxw
        while lo > maxw * 0.6 and len(wrap(s, f, track, lo - 20)) == len(lines):
            lo -= 20
        lines = wrap(s, f, track, lo)
    return lines


def canvas():
    im = snow() if WINTER else Image.new('RGB', (W, H), BG)
    logo = Image.open(LOGO).convert('RGBA').resize((218, 71), Image.LANCZOS)
    im.paste(logo, (48, 19), logo)
    return im


def star(im, x, y, size, fill):
    k = 4
    pts = []
    for i in range(10):
        r = size / 2 * (1 if i % 2 == 0 else 0.42)
        a = -np.pi / 2 + i * np.pi / 5
        pts.append((size * k / 2 + r * k * np.cos(a), size * k * 0.53 + r * k * np.sin(a)))
    m = Image.new('L', (size * k, size * k), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    m = m.resize((size, size), Image.LANCZOS)
    im.paste(STAR0, (x, y), m)
    if fill > 0:
        mm = np.array(m); mm[:, round(size * fill):] = 0
        im.paste(ACCENT, (x, y), Image.fromarray(mm))


def strings(slide):
    return [t['string'] for t in slide['text']]


def cover(slide):
    im = canvas(); d = ImageDraw.Draw(im)
    l1, l2, sub = strings(slide)
    tr, y = -0.052, 0
    sizes = []
    for s in (l1, l2):
        size = 176
        while width(s, head(size), tr) > 900: size -= 2
        sizes.append(size)
    # keep the two lines visually close
    sizes = [min(s, int(min(sizes) * 1.30)) for s in sizes]
    b1 = 140 + int(sizes[0] * 0.76)
    b2 = b1 + int(sizes[1] * 0.86 + sizes[0] * 0.03)
    for s, size, base, mark in ((l1, sizes[0], b1, 0), (l2, sizes[1], b2, 1)):
        f = head(size); w = width(s, f, tr); x = (W - w) / 2
        if mark: bar(d, x, base, w, size, 0.09, 0.09)
        text(d, x, base, s, f, DARK, tr)
    f = font('Inter-Italic', 44)
    y = b2 + int(sizes[1] * 0.19) + 50
    text(d, (W - width(sub, f, 0)) / 2, y, sub, f, GREY)
    return im, y + 24


def item(slide):
    im = canvas(); d = ImageDraw.Draw(im)
    num, name, body = strings(slide)
    x0, tr, maxw = 90, -0.05, 890
    size = 92
    while True:
        f = head(size); nw = width(num, f, tr) + size * 0.27
        if nw + width(name, f, tr) <= maxw:
            rows = [(num, name)]; break
        if width(name, f, tr) <= maxw:
            rows = [(num, ''), ('', name)]; break
        words = name.split(); rows = None
        for i in range(len(words) - 1, 0, -1):
            a, b = ' '.join(words[:i]), ' '.join(words[i:])
            if nw + width(a, f, tr) <= maxw and width(b, f, tr) <= maxw:
                if i > 1 and len(b) < len(a) * 0.5:      # no lonely word on line two
                    a, b = ' '.join(words[:i - 1]), ' '.join(words[i - 1:])
                    if width(b, f, tr) > maxw: continue
                rows = [(num, a), ('', b)]; break
        if rows: break
        size -= 2
    base = 235
    for i, (n, t) in enumerate(rows):
        x = x0
        if n: x += text(d, x, base, n, f, DARK, tr) + size * 0.27
        if t:
            bar(d, x, base, width(t, f, tr), size)
        if i + 1 < len(rows): base += int(size * 0.90)
    base = 235                            # text after all bars, so no bar covers a descender
    for i, (n, t) in enumerate(rows):
        x = x0 + (width(n, f, tr) + size * 0.27 if n else 0)
        if t: text(d, x, base, t, f, DARK, tr)
        if i + 1 < len(rows): base += int(size * 0.90)
    y = base + 44
    if 'rating_stars' in slide:
        for i in range(5):
            star(im, 91 + i * 75, y, 54, max(0, min(1, slide['rating_stars'] - i)))
        y += 54 + 66
    else:
        y += 38                                            # step lists have no rating
    f = font('Inter-Regular', 40)
    lines = balanced(body, f, 0, 850)
    for ln in lines:
        text(d, 93, y, ln, f, DARK); y += 47
    return im, y - 47 + 22


def divider(slide):
    im = canvas()
    letter, word, sub = strings(slide)
    fw, tr = head(222), -0.05
    ww = width(word, fw, tr); x = int((W - (274 + 34 + ww)) / 2); y = 512
    d = ImageDraw.Draw(im)
    k = 3
    m = Image.new('L', (274 * k, 274 * k), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, 274 * k - 1, 274 * k - 1], 48 * k, fill=255)
    im.paste(TIER[letter], (x, y), m.resize((274, 274), Image.LANCZOS))
    fl = font('Inter-Bold', 214)
    lx, ly = x + (274 - fl.getlength(letter)) / 2, y + 137 + 78
    sh = Image.new('L', im.size, 0)
    ImageDraw.Draw(sh).text((lx + 7, ly + 9), letter, font=fl, fill=110, anchor='ls')
    im.paste('#20302F', (0, 0), sh.filter(ImageFilter.GaussianBlur(7)))
    d.text((lx, ly), letter, font=fl, fill='#FFFFFF', anchor='ls')
    text(d, x + 274 + 34, y + 224, word, fw, DARK, tr)
    f = font('Inter-Italic', 58)
    while width(sub, f, 0) > 900: f = font('Inter-Italic', f.size - 2)
    text(d, (W - width(sub, f, 0)) / 2, y + 274 + 88, sub, f, GREY)
    return im


def phone_slide(rows, body, strip, eyes=False):
    """rows: list of lines, each a list of (string, marked)."""
    im = canvas(); d = ImageDraw.Draw(im)
    size, tr, x0 = 96, -0.035, 71
    if len(rows) > 4: size = 88
    f = head(size); step = int(size * 1.01); base = 262
    space = width('a a', f, tr) - 2 * width('a', f, tr)
    for paint in (0, 1):
        b = base
        for r in rows:
            x = x0
            for i, (s, mark) in enumerate(r):
                w = width(s, f, tr)
                if paint == 0 and mark: bar(d, x, b, w, size, 0.05, 0.12)
                if paint == 1: text(d, x, b, s, f, DARK, tr)
                x += w + space
            b += step
    if eyes:
        e = Image.open(REPO / 'tools/fonts/eyes.png').convert('RGBA').resize((92, 92), Image.LANCZOS)
        im.paste(e, (int(x0 + width(rows[0][0][0], f, tr) + 12), base - 82), e)
    f = font('Inter-Regular', 42); y = base + step * (len(rows) - 1) + 104
    for ln in balanced(body, f, 0, 720):
        text(d, 75, y, ln, f, DARK); y += 48
    if WINTER:
        st = Image.open(REPO / strip.replace('.png', '-cutout.png')).convert('RGBA')
        im.paste(st, (0, max(H - st.height, y - 48 + 14 + 40)), st)
        return im
    st = Image.open(REPO / strip).convert('RGB')
    top = max(H - st.height, y - 48 + 14 + 40)
    im.paste(st, (0, top))
    return im


def mark_wrap(headline, marks, size_track=(96, -0.035), maxw=930):
    """Wrap the ending headline; words inside a marked phrase carry the bar."""
    f = head(size_track[0]); tr = size_track[1]
    flags = [False] * len(headline)
    for m in marks:
        i = headline.index(m)
        for j in range(i, i + len(m)): flags[j] = True
    pos, words = 0, []
    for w in headline.split():
        i = headline.index(w, pos); words.append((w, flags[i])); pos = i + len(w)
    lines, cur = [], []
    fits = lambda ws: width(' '.join(a for a, _ in ws), f, tr) <= maxw
    for k, w in enumerate(words):
        if w[1] and cur and not cur[-1][1]:              # keep a marked phrase on one line if possible
            run = [w]
            for v in words[k + 1:]:
                if not v[1]: break
                run.append(v)
            if not fits(cur + run) and fits(run):
                lines.append(cur); cur = [w]; continue
        if cur and width(' '.join(a for a, _ in cur + [w]), f, tr) > maxw:
            lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    out = []
    for ln in lines:                      # merge neighbours with the same flag
        r = []
        for w, m in ln:
            if r and r[-1][1] == m: r[-1] = (r[-1][0] + ' ' + w, m)
            else: r.append((w, m))
        out.append(r)
    return out


def place_dark(base_im, floor, raw):
    """Winter theme: cut the figure out (alpha, or a flat near-black background) and set it on the snow."""
    src = Image.open(raw); w, h = src.size
    rgba = np.asarray(src.convert('RGBA')).astype(float); a, al = rgba[..., :3], rgba[..., 3]
    if al.min() > 200:                                     # no transparency: remove the flat background
        edge = np.r_[a[0], a[:int(h * .8), 0], a[:int(h * .8), -1]]
        bg = np.median(edge, 0)
        if bg.max() > 70: raise SystemExit('Background must be transparent or flat near-black #0D0E12')
        # close to the edge colour, or any nearly black neutral tone (uneven backgrounds)
        flat = (np.abs(a - bg).max(2) < 13) | ((a.max(2) < max(38, bg.max() + 16)) & (a.max(2) - a.min(2) < 14))
        near = Image.fromarray((flat * 255).astype('uint8')).filter(ImageFilter.MedianFilter(3))
        for x in range(0, w, max(1, w // 40)):
            for y in (0, h - 1):
                if near.getpixel((x, y)) == 255: ImageDraw.floodfill(near, (x, y), 128)
        for y in range(0, h, max(1, h // 40)):
            for x in (0, w - 1):
                if near.getpixel((x, y)) == 255: ImageDraw.floodfill(near, (x, y), 128)
        for y in range(4, h, 9):                           # gaps between arms, legs and equipment
            for x in range(4, w, 9):
                if near.getpixel((x, y)) == 255:
                    ImageDraw.floodfill(near, (x, y), 64)
                    arr = np.asarray(near); size = np.count_nonzero(arr == 64)
                    if size > w * h * 0.0006: near = Image.fromarray(np.where(arr == 64, 128, arr).astype('uint8'))
                    else: near = Image.fromarray(np.where(arr == 64, 0, arr).astype('uint8'))
        m = Image.fromarray(((np.asarray(near) != 128) * 255).astype('uint8')).filter(ImageFilter.MinFilter(3))
        al = np.asarray(m.filter(ImageFilter.GaussianBlur(0.8))).astype(float)
    lum = a.mean(2, keepdims=True)                         # black equipment must stay visible on black
    a = np.clip(a + np.clip((78 - lum) / 78, 0, 1) * 44, 0, 255)
    solid = np.asarray(Image.fromarray(((al > 128) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(5))) > 0
    ys, xs = np.where(solid.any(1))[0], np.where(solid.any(0))[0]
    if not len(ys): raise SystemExit('No figure found in the image')
    y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
    bottom = y1 >= h - max(2, h // 100); low = H if bottom else 1300
    s = min((low - floor - 14) / (y1 - y0), 990 / (x1 - x0))
    fig = Image.fromarray(np.dstack([a, al]).astype('uint8'), 'RGBA').crop((x0, y0, x1, y1))
    fig = fig.resize((round((x1 - x0) * s), round((y1 - y0) * s)), Image.LANCZOS)
    ox, oy = (W - fig.width) // 2, low - fig.height
    out = base_im.copy()
    if not bottom:                                         # soft light on the snow under the figure
        g = Image.new('L', (W, H), 0)
        ImageDraw.Draw(g).ellipse([ox - 20, low - 34, ox + fig.width + 20, low + 30], fill=70)
        out.paste('#DDE8F5', (0, 0), g.filter(ImageFilter.GaussianBlur(24)))
    out.paste(fig, (ox, oy), fig)
    return out


def find_figure(raw):
    """Light theme: match the raw background to BG. Returns the clean image and the figure box."""
    a = np.asarray(Image.open(raw).convert('RGB')).astype(float)
    h, w, _ = a.shape
    b = max(4, w // 100)
    edge = np.zeros((h, w), bool); edge[:b] = edge[:, :b] = edge[:, -b:] = True
    edge[int(h * .8):] = False            # floor shadows and cropped legs live there
    yy, xx = np.mgrid[0:h, 0:w]
    px = a[edge]; med = np.median(px, 0)
    ok = np.abs(px - med).max(1) < 10     # flat background only
    A = np.c_[xx[edge][ok] / w, yy[edge][ok] / h, np.ones(ok.sum())]
    coef, *_ = np.linalg.lstsq(A, px[ok], rcond=None)
    plane = (xx[..., None] / w) * coef[0] + (yy[..., None] / h) * coef[1] + coef[2]
    if np.abs(plane - med).max() > 14: plane = np.broadcast_to(med, a.shape)
    diff = a - plane
    bg = np.array([int(BG[i:i + 2], 16) for i in (1, 3, 5)], float)
    dist = np.abs(diff).max(2)
    keep = np.clip((dist - 3) / 5, 0, 1)  # paper noise -> exact background colour
    keep = np.asarray(Image.fromarray((keep * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) / 255.
    fig = np.clip(bg + diff * keep[..., None], 0, 255)
    solid = np.asarray(Image.fromarray(((dist > 22) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(5))) > 0
    ys, xs = np.where(solid.any(1))[0], np.where(solid.any(0))[0]
    if not len(ys): raise SystemExit('No figure found in the image')
    return Image.fromarray(fig.astype('uint8')), (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)


def place(base_im, floor, raw):
    """Put the figure under the text: find it, match its background, scale, paste."""
    if WINTER: return place_dark(base_im, floor, raw)
    fig, (x0, y0, x1, y1) = find_figure(raw)
    w, h = fig.size
    m = w // 100
    bottom = y1 >= h - m; left = x0 <= m; right = x1 >= w - m
    low = H if bottom else 1300           # legs cropped by the frame run off the slide
    s = min((low - floor - 14) / (y1 - y0), (W if (left or right) else 990) / (x1 - x0))
    nw, nh = round(w * s), round(h * s)
    fim = fig.resize((nw, nh), Image.LANCZOS)
    ox = 0 - round(x0 * s) if left and not right else W - round(x1 * s) if right and not left else round((W - (x0 + x1) * s) / 2)
    oy = low - round(y1 * s) if bottom else max(floor + 14, low - round((y1 - y0) * s)) - round(y0 * s)
    layer = Image.new('RGB', (W, H), BG); layer.paste(fim, (ox, oy))
    layer = np.asarray(layer).astype(float); out = np.asarray(base_im).astype(float)
    cut = floor + 2
    out[cut:] = layer[cut:]               # the figure can never cover text
    return Image.fromarray(out.astype('uint8'))


# ---- formats from December 2026: pick one, swaps, structure list, week plan ----

def put(im, fig, box, fade=0.0):
    """Fit a clean figure (on BG) into a box, standing on its lower edge."""
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / fig.width, (y1 - y0) / fig.height)
    g = fig.resize((max(1, round(fig.width * s)), max(1, round(fig.height * s))), Image.LANCZOS)
    pos = (round((x0 + x1 - g.width) / 2), y1 - g.height)
    bg = np.array([int(BG[i:i + 2], 16) for i in (1, 3, 5)], float)
    under = np.asarray(im.crop((*pos, pos[0] + g.width, pos[1] + g.height))).astype(float)
    im.paste(Image.fromarray(np.clip(under + (np.asarray(g.convert('RGB')).astype(float) - bg) * (1 - fade), 0, 255).astype('uint8')), pos)


def cut_out(raw):
    fig, box = find_figure(raw)
    p = 6
    return fig.crop((max(0, box[0] - p), max(0, box[1] - p), min(fig.width, box[2] + p), min(fig.height, box[3] + p)))


def mini(key):
    p = REPO / 'assets/mini' / f'{key}.png'
    return Image.open(p).convert('RGB') if p.exists() else None


def fit_head(s, size, maxw, tr=-0.05):
    while width(s, head(size), tr) > maxw: size -= 2
    return size


def structure(slide):
    im = canvas(); d = ImageDraw.Draw(im); tr = -0.05
    l1, l2, sub = strings(slide)
    f = head(min(fit_head(l1, 92, 880), fit_head(l2, 92, 880)))
    text(d, 90, 235, l1, f, DARK, tr)
    bar(d, 90, 318, width(l2, f, tr), f.size); text(d, 90, 318, l2, f, DARK, tr)
    y = 408
    for ln in balanced(sub, font('Inter-Regular', 38), 0, 880):
        text(d, 93, y, ln, font('Inter-Regular', 38), DARK); y += 46
    rows = slide['list']; step = min(140, (1290 - y - 60) // len(rows)); y += 92
    for k, (name, hint) in enumerate(rows, 1):
        d.ellipse([90, y - 50, 156, y + 16], fill=ACCENT)
        d.text((123, y + 1), str(k), font=head(40), fill='#FFFFFF', anchor='ms')
        fn = head(fit_head(name, 60, 560, -0.045)); w = text(d, 188, y + 2, name, fn, DARK, -0.045)
        fh = font('Inter-Regular', 35)
        while fh.getlength(hint) > 1000 - 188 - w - 26: fh = font('Inter-Regular', fh.size - 1)
        d.text((188 + w + 26, y), hint, font=fh, fill='#6F7274', anchor='ls')
        y += step
    return im


def badge(d, x, y, kind):
    """A / B in a dark circle, or a drawn cross / check."""
    fill = {'no': '#9A9C9E', 'yes': ACCENT}.get(kind, '#16181A')
    if kind in ('gym', 'home'):
        f = font('Inter-Bold', 32); w = f.getlength(kind)
        d.rounded_rectangle([x, y, x + w + 40, y + 58], 29, fill='#16181A'); d.text((x + 20, y + 41), kind, font=f, fill='#FFFFFF', anchor='ls'); return
    d.ellipse([x, y, x + 68, y + 68], fill=fill)
    if kind == 'no':
        for a, b in (((22, 22), (46, 46)), ((46, 22), (22, 46))): d.line([x + a[0], y + a[1], x + b[0], y + b[1]], fill='#FFFFFF', width=8)
    elif kind == 'yes': d.line([x + 19, y + 36, x + 30, y + 47, x + 50, y + 23], fill='#FFFFFF', width=8, joint='curve')
    else: d.text((x + 34, y + 49), kind, font=head(42), fill='#FFFFFF', anchor='ms')


def pick(slide, figs):
    """Two exercises on one slide: A or B, gym or home, or old -> better."""
    im = canvas(); d = ImageDraw.Draw(im); tr = -0.05
    pill, title, sets = strings(slide)
    f = font('Inter-Bold', 32); w = f.getlength(pill)
    d.rounded_rectangle([90, 124, 90 + w + 44, 178], 27, fill='#16181A' if not WINTER else ACCENT)
    d.text((112, 163), pill, font=f, fill='#FFFFFF', anchor='ls')
    small = mini(slide['mini']) if slide.get('mini') and not WINTER else None
    size = fit_head(title, 104, 720 if small else 880)
    bar(d, 90, 280, width(title, head(size), tr), size); text(d, 90, 280, title, head(size), DARK, tr)
    fs = font('Inter-Regular', 40)
    while fs.getlength(sets) > (740 if small else 890): fs = font('Inter-Regular', fs.size - 1)
    text(d, 93, 350, sets, fs, DARK)
    if small: put(im, small, (850, 122, 1010, 352))
    swap = slide['options'][0]['badge'] == 'no'
    for k, (y0, y1) in enumerate(((400, 815), (895, 1310))):
        o = slide['options'][k]
        if figs.get('ab'[k]): put(im, figs['ab'[k]], (450, y0, 1025, y1), 0.45 if o['badge'] == 'no' else 0)
        badge(d, 90, y0 + 118, o['badge'])
        size = min(fit_head(l, 54, 385, -0.045) for l in o['name'])
        for i, l in enumerate(o['name']):
            text(d, 90, y0 + 262 + i * int(size * 1.04), l, head(size), '#8A8D90' if o['badge'] == 'no' else DARK, -0.045)
    d.line([90, 855, 990, 855], fill='#CFCFC9', width=3)
    d.ellipse([494, 809, 586, 901], fill=ACCENT)
    if swap: d.line([540, 832, 540, 876], fill='#FFFFFF', width=8); d.line([521, 858, 540, 878, 559, 858], fill='#FFFFFF', width=8, joint='curve')
    else: d.text((540, 869), 'or', font=head(42), fill='#FFFFFF', anchor='ms')
    return im


def week(slide):
    im, floor = item(slide); d = ImageDraw.Draw(im)
    top = max(600, floor + 60); h = min(600, 1290 - top)
    for i, (day, (key, label)) in enumerate(zip(('mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'), slide['days'])):
        x = 60 + i * 138
        d.rounded_rectangle([x, top, x + 130, top + h], 20, fill='#FAFAF7' if key else '#E4E5DE')
        d.text((x + 65, top + 54), day, font=font('Inter-Bold', 34), fill=DARK, anchor='ms')
        if key:
            put(im, mini(key), (x + 5, top + 90, x + 125, top + h - 110))
            f = font('Inter-Bold', 34)
            while f.getlength(label) > 122: f = font('Inter-Bold', f.size - 1)
            d.text((x + 65, top + h - 42), label, font=f, fill=ACCENT, anchor='ms')
        else: d.text((x + 65, top + h // 2 + 10), 'rest', font=font('Inter-Italic', 34), fill='#85888A', anchor='ms')
    return im


def log(root, copy, n, **kw):
    """Keep manifest.json up to date, so nobody has to write it by hand."""
    p = root / 'manifest.json'
    m = json.loads(p.read_text(encoding='utf-8')) if p.exists() else {
        'carousel_id': copy['carousel_id'], 'content_version': copy['content_version'], 'design_style': 'S2',
        'status': 'in_progress', 'built_with': 'tools/s2_slides.py', 'agent_visual_review': 'not_performed',
        'user_review': 'pending', 'slides': []}
    if n:
        old = next((x for x in m['slides'] if x['slide'] == n), None)
        rec = {'slide': n, 'file': f'outputs/slide-{n:02d}.png', 'attempts': (old or {}).get('attempts', 0) + 1, **kw,
               'agent_visual_review': 'not_performed', 'user_review': 'pending'}
        m['slides'] = sorted([x for x in m['slides'] if x['slide'] != n] + [rec], key=lambda x: x['slide'])
        done = {x['slide'] for x in m['slides'] if x.get('status') == 'saved'}
        m['missing_slides'] = [x['n'] for x in copy['slides'] if x['n'] not in done]
        m['status'] = 'in_progress' if m['missing_slides'] else 'complete_pending_owner_review'
    p.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    act, cid = sys.argv[1:3]
    if act == 'mini':                                      # small body maps shared by all carousels
        p = REPO / 'assets/mini'; p.mkdir(exist_ok=True)
        g = cut_out(sys.argv[3]); g = g.resize((round(g.width * 700 / g.height), 700), Image.LANCZOS)
        g.save(p / f'{cid}.png', optimize=True); print('mini saved', cid); return
    root = REPO / 'carousels' / cid
    copy = json.loads((root / 'copy.json').read_text(encoding='utf-8')); out = root / 'outputs'; out.mkdir(exist_ok=True)
    byn = {s['n']: s for s in copy['slides']}
    if act == 'prepare':
        for n, s in byn.items():
            r = s['role']; use_theme(copy, n)
            if r.startswith('tier divider'): im = divider(s)
            elif r == 'structure': im = structure(s)
            elif r.startswith('week'):
                need = [k for k, _ in s['days'] if k and mini(k) is None]
                if need: print('slide', n, 'waits for assets/mini:', ', '.join(need)); continue
                im = week(s)
            elif r == 'harda mid slide':
                a, b, c, body = strings(s)
                im = phone_slide([[(a, 0)], [(b, 0)], [(c, 1)]], body, s['phone_strip'], eyes=True)
            elif r == 'product ending':
                h, body = strings(s); im = phone_slide(mark_wrap(h, s['marks']), body, s['phone_strip'])
            else: continue
            im.save(out / f'slide-{n:02d}.png', optimize=True); print('ready', n)
            log(root, copy, n, source='script', status='saved')
    elif act == 'place':
        n = int(sys.argv[3]); s = byn[n]
        if s['role'] == 'pick':                            # place ID N raw.png a|b
            part = sys.argv[5]; parts = root / 'parts'; parts.mkdir(exist_ok=True)
            use_theme(copy, n)
            cut_out(sys.argv[4]).save(parts / f'slide-{n:02d}-{part}.png', optimize=True)
            have = {k: Image.open(parts / f'slide-{n:02d}-{k}.png') for k in 'ab' if (parts / f'slide-{n:02d}-{k}.png').exists()}
            if len(have) < 2: print('part', part, 'saved, slide', n, 'needs both a and b'); return
            pick(s, have).save(out / f'slide-{n:02d}.png', optimize=True); print('saved', n)
            log(root, copy, n, source='image_gen', prompt_file=[f'prompts/slide-{n:02d}-{k}.txt' for k in 'ab'], status='saved')
            return
        if s['role'] != 'hook' and not s['role'].startswith('item'):
            raise SystemExit(f'Slide {n} has no figure; "prepare" builds it')
        use_theme(copy, n)
        im, floor = cover(s) if s['role'] == 'hook' else item(s)
        im = place(im, floor, sys.argv[4])
        im.save(out / f'slide-{n:02d}.png', optimize=True); print('saved', n, im.size, im.mode)
        log(root, copy, n, source='image_gen', prompt_file=f'prompts/slide-{n:02d}.txt', raw_result_file=sys.argv[4], status='saved')
    elif act == 'fail':
        n = int(sys.argv[3]); log(root, copy, n, source='image_gen', status='failed_after_retries', error=' '.join(sys.argv[4:])); print('failed', n)
    elif act == 'pack':
        missing = [n for n in byn if not (out / f'slide-{n:02d}.png').exists()]
        if missing: print('MISSING slides:', missing)
        (root / 'caption.txt').write_text(copy['caption']['text'] + '\n', encoding='utf-8')
        j = root / 'outputs-jpg'; j.mkdir(exist_ok=True)
        with zipfile.ZipFile(root / f'{cid}-phone.zip', 'w', zipfile.ZIP_STORED) as z:
            for n in sorted(byn):
                p = out / f'slide-{n:02d}.png'
                if p.exists():
                    q = j / f'slide-{n:02d}.jpg'; Image.open(p).convert('RGB').save(q, quality=95); z.write(q, q.name); q.unlink()
            z.write(root / 'caption.txt', 'caption.txt')
        j.rmdir(); print('packed', len(byn) - len(missing), 'of', len(byn))
    else: raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
