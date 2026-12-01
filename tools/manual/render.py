import re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import os
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
INK = (38, 38, 38)
CODE_COLORS = {'o': (255, 123, 7), 'r': (224, 67, 56), 'k': (38, 38, 38)}
CODE_SCALE = 0.74
WORD_COLORS = {'m': (206, 81, 208), 'b': (3, 3, 255), 'g': (31, 146, 53), 'p': (208, 81, 93), 'o': (255, 123, 7), 'r': (252, 85, 73), 'c': (27, 51, 236)}

_cache = {}
def font(size, italic=False, wght=400, code=False):
    key = (round(size, 1), italic, wght, code)
    if key not in _cache:
        if code:
            f = ImageFont.truetype(FD + '\\PIX.ttf', size * CODE_SCALE)
            try: f.set_variation_by_axes([400])
            except Exception: pass
        else:
            f = ImageFont.truetype(FD + ('\\EBGI.ttf' if italic else '\\EBG.ttf'), size)
            try: f.set_variation_by_axes([wght])
            except Exception: pass
        _cache[key] = f
    return _cache[key]

MARK = re.compile(r'(\{[a-zA-Z]:.+?\}|\[\[[a-z]:.+?\]\]|\*\*.+?\*\*|\^\^.+?\^\^|\*.+?\*)')

def tokens(text, base_italic, base_wght):
    out = []
    for p in MARK.split(text):
        if not p:
            continue
        code = None
        if p.startswith('{'):
            ch, s = p[1], p[3:-1]
            code = 'W' + ch.lower()
            it, w = (ch.islower()), (520 if ch.islower() else 700)
        elif p.startswith('[['):
            code, s = p[2], p[4:-2]; it, w = False, 400
        elif p.startswith('**'):
            it, w, s = True, 700, p[2:-2]
        elif p.startswith('^^'):
            it, w, s = False, 700, p[2:-2]
        elif p.startswith('*'):
            it, w, s = (not base_italic), base_wght, p[1:-1]
        else:
            it, w, s = base_italic, base_wght, p
        for m in re.finditer(r'\S+|\s+', s):
            wd = m.group()
            if not wd.isspace(): wd = wd.replace('~', ' ')
            out.append((wd, it, w, code))
    return out

def layout(text, size, width, italic, wght):
    toks = tokens(text, italic, wght)
    lines, cur, curw = [], [], 0.0
    for tok, it, w, code in toks:
        if tok.isspace():
            if cur:
                sp = font(size, it, w).getlength(' ')
                cur.append((' ', it, w, None)); curw += sp
            continue
        tw = font(size, it, w, bool(code) and code[0] != 'W').getlength(tok)
        if cur and curw + tw > width:
            while cur and cur[-1][0] == ' ':
                cur.pop()
            lines.append(cur); cur, curw = [], 0.0
        cur.append((tok, it, w, code)); curw += tw
    while cur and cur[-1][0] == ' ':
        cur.pop()
    if cur:
        lines.append(cur)
    return lines

def draw_block(d, b):
    x0, y0, x1, y1 = b['x0'], b['y0'], b['x1'], b['y1']
    italic = b.get('italic', False)
    wght = b.get('wght', 400)
    base = b.get('size', 31)
    size = base
    pitch0 = b.get('pitch', 34)
    color = b.get('color', INK)
    minsize = base * b.get('minscale', 0.78)
    h = y1 - y0
    width = x1 - x0
    while True:
        lines = layout(b['text'], size, width, italic, wght)
        p = pitch0 * size / base
        if len(lines) * p <= h + 6 or size <= minsize:
            break
        size -= 0.5
    p = pitch0 * size / base
    y = y0 + b.get('dy', 0)
    for ln in lines:
        x = x0
        for tok, it, w, code in ln:
            if code and code[0] == 'W':
                f = font(size, it, w)
                d.text((x, y), tok, font=f, fill=WORD_COLORS[code[1]])
            elif code:
                f = font(size, False, 400, True)
                d.text((x, y + size * 0.16), tok, font=f, fill=CODE_COLORS[code])
            else:
                f = font(size, it, w)
                d.text((x, y), tok, font=f, fill=color)
            x += f.getlength(tok)
        y += p
    return len(lines), size

def render(src, dst, blocks):
    im = Image.open(src).convert('RGB')
    arr = np.array(im)
    d = ImageDraw.Draw(im)
    for b in blocks:
        er = b.get('erase', (b['x0'] - 6, b['y0'] - 6, b['x1'] + 6, b['y1'] + 6))
        ex0, ey0, ex1, ey1 = [int(v) for v in er]
        fa = b.get('fill_at')
        for y in range(max(ey0, 0), min(ey1, arr.shape[0])):
            c = tuple(int(v) for v in arr[fa[1], fa[0]]) if fa else tuple(int(v) for v in arr[y, 12])
            d.line([(ex0, y), (ex1, y)], fill=c)
    for b in blocks:
        n, s = draw_block(d, b)
        print(b['text'][:28].replace('\n', ' ').encode('ascii', 'replace').decode(), '| lines', n, 'size', s)
    im.save(dst)
