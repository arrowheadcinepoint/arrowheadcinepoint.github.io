# per-item link preview cards: web/photos/og/<slug>.jpg (1200x630)
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
D = os.path.dirname(os.path.abspath(__file__)) + '/'
F = lambda n, s: ImageFont.truetype(D + n, s)
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def wrap(d, txt, font, w):
    out, line = [], ''
    for word in txt.split():
        t = (line + ' ' + word).strip()
        if d.textlength(t, font=font) <= w: line = t
        else: out.append(line); line = word
    out.append(line); return out
logo = Image.open(D + 'logo.png').convert('RGBA')
def card(name, rate, unit, img, path):
    W, H = 1200, 630
    c = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(c)
    if img and os.path.exists(img):
        p = Image.open(img).convert('RGB'); p = ImageOps.contain(p, (560, 480))
        c.paste(p, (40 + (560 - p.width) // 2, (H - 92 - p.height) // 2))
    x, w = 640, 520
    f1 = F('M-Bold.ttf', 54)
    lines = wrap(d, name, f1, w)
    if len(lines) > 3: f1 = F('M-Bold.ttf', 42); lines = wrap(d, name, f1, w)[:4]
    blk = len(lines) * (f1.size + 10) + (112 if rate else 0)
    y = max(40, (H - 92 - blk) // 2)
    for l in lines: d.text((x, y), l, font=f1, fill='#111'); y += f1.size + 10
    if rate:
        y += 14; d.text((x, y), rate, font=F('M-Bold.ttf', 44), fill='#111')
        y += 54; d.text((x, y), unit, font=F('M-Reg.ttf', 28), fill='#666')
    lg = logo.copy(); lg.thumbnail((56, 56))
    bg = Image.new('RGBA', lg.size, (17, 17, 17, 255)); 
    d.rectangle((0, H - 92, W, H), fill='#111')
    c.paste(lg, (40, H - 74), lg)
    d.text((110, H - 66), 'Arrowhead Cinepoint · Camera, lighting and grip rental with crew', font=F('M-Semi.ttf', 26), fill='white')
    c.save(path, 'JPEG', quality=78, optimize=True, progressive=True)
if __name__ == '__main__':
    pass
