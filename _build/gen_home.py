"""Builds the promotional pages on top of gen_web.py:
   web/index.html (home), web/gear/<slug>.html (one page per item), web/sitemap.xml, web/robots.txt
   Run after gen_web.py."""
import json, re, html, runpy, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_og import card as og_card
from datetime import date

G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_web.py'))
D, SITE, CONTACT, PH, ROWS, LOGO, HEAD, fill = G['D'], G['SITE'], G['CONTACT'], G['PH'], G['ROWS'], G['LOGO'], G['HEAD'], G['fill']
esc = lambda s: html.escape(str(s or ''), quote=True)
slug = lambda t: re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower())).strip('-')
nice = lambda t: re.sub(r'\b\w', lambda m: m.group(0).upper(), t.lower()).replace(' And ', ' and ')

def hc(n):  # same short code the website uses for #add= links
    h = 5381
    for ch in n: h = ((h << 5) + h + ord(ch)) & 0xFFFFFFFF
    s = ''; v = h
    digs = '0123456789abcdefghijklmnopqrstuvwxyz'
    while True:
        s = digs[v % 36] + s; v //= 36
        if not v: break
    return s[-5:]

# ---------- parse the rate card rows (mirrors the site's parser) ----------
def parse(rows):
    rows = [[str(c or '').strip() for c in (r + [''] * 8)[:8]] for r in rows]
    only_a = lambda r: r[0] and not any(r[1:7])
    caps = lambda s: bool(re.search('[A-Z]', s)) and s == s.upper()
    is_hdr = lambda r: r[0] in ('Item', 'Role') or r[2] == '1 camera' or r[4] == 'Per unit'
    start = next((i + 1 for i, r in enumerate(rows) if r[0].upper().startswith('CONTENTS')), 0)
    secs, cur, hdr, kind = [], None, None, 'std'
    for r in rows[start:]:
        if not any(r): continue
        if only_a(r) and caps(r[0]):
            cur = {'title': r[0], 'items': []}; secs.append(cur); hdr = None; continue
        if not cur: continue
        if is_hdr(r):
            hdr = r; kind = 'matrix' if r[2] == '1 camera' else 'exp' if r[4] == 'Per unit' else 'crew' if r[0] == 'Role' else 'std'; continue
        if only_a(r): continue
        if hdr is None: hdr = ['Item', "What's included", 'Mount / Type', 'Available', 'Day rate', '', 'Operator', '']
        it = {'name': r[0], 'inc': r[1], 'kind': kind, 'sec': cur['title'], 'spec': r[7], 'op': r[6]}
        if kind == 'matrix':
            it['rates'] = [(hdr[j], r[j]) for j in (2, 3, 4, 5) if r[j]]
        else:
            it['rate'] = r[4]; it['mount'] = r[2] if kind == 'std' else ''; it['qty'] = r[3] if kind == 'std' else ''
        cur['items'].append(it)
    return secs

PJ = json.load(open(D + 'photos.json'))
SECS = [s for s in parse(ROWS) if s['items']]
ITEMS = [it for s in SECS for it in s['items']]
peso = lambda v: v if str(v).startswith('₱') else ('₱' + f"{int(float(v)):,}" if re.fullmatch(r'\d+(\.\d+)?', str(v)) else str(v))
def rate_text(it):
    if it['kind'] == 'matrix': return ' · '.join(f'{l}: {peso(p)}' for l, p in it['rates'])
    u = 'per unit' if it['kind'] == 'exp' else 'per person per day' if it['kind'] == 'crew' else 'per day'
    return f"{peso(it['rate'])} {u}" if it['rate'] else 'Rate on request'
def low_price(it):
    v = it['rates'][0][1] if it['kind'] == 'matrix' else it.get('rate', '')
    m = re.search(r'\d[\d,]*', str(v)); return int(m.group(0).replace(',', '')) if m else 0

def head(title, desc, path, depth=0, extra=''):
    h = fill(HEAD, title, desc, path)
    if depth:  # pages in /gear/ need ../ for site files
        h = h.replace('href="favicon.png"', 'href="../favicon.png"').replace('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"')
    return h + extra

NAV = lambda p: (f'<nav class="links" aria-label="Main"><a class="pri" href="{p}gear.html">Gear &amp; rates</a>'
                 f'<a href="{esc(CONTACT["messenger"])}">Message us</a><a href="{p}terms.html">Terms &amp; student rates</a><a href="{p}faq.html">FAQ</a></nav>')

COMMON_CSS = '''<style>
.sec2{margin:46px 0 0}.sec2 h2{font-size:clamp(20px,2.8vw,28px);font-weight:600;margin:0 0 6px;letter-spacing:-.01em}.sec2 .sub{color:var(--mute);margin:0 0 18px;max-width:640px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.card{display:flex;flex-direction:column;gap:8px;border:1px solid var(--line);border-radius:12px;padding:12px;text-decoration:none;color:inherit;background:var(--bg)}
@media(hover:hover) and (pointer:fine){.card:hover{border-color:var(--ink)}}@media(hover:hover) and (pointer:fine){.card,.cat2{transition:transform .2s,box-shadow .2s,border-color .15s}.card:hover,.cat2:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(0,0,0,.09)}}.card .ph{aspect-ratio:4/3;background:#fff;border-radius:8px;display:flex;align-items:center;justify-content:center;overflow:hidden}.card .ph img{width:86%;height:86%;object-fit:contain}
.card b{font-size:14.5px;line-height:1.3}.card small{color:var(--mute);font-size:12.5px}.card .pr{font-weight:600;font-size:13.5px;margin-top:auto}
@media(max-width:520px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.card{padding:8px}.card b{font-size:13px}.card small{display:none}.top .links a{font-size:12px;padding:5px 10px;min-height:32px}}
.catg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}@media(max-width:900px) and (min-width:521px){.catg{grid-template-columns:repeat(3,minmax(0,1fr))}}
.cat2{display:grid;grid-template-columns:44px minmax(0,1fr);grid-template-rows:auto auto;column-gap:10px;align-items:center;padding:6px 10px 6px 6px;border:1px solid var(--line);border-radius:10px;text-decoration:none;color:inherit;min-height:56px}@media(hover:hover) and (pointer:fine){.cat2:hover{border-color:var(--ink)}}
.cat2 .ci{grid-row:1/3;width:44px;height:44px;background:#fff;border-radius:6px;display:flex;align-items:center;justify-content:center;overflow:hidden}.cat2 .ci img{width:92%;height:92%;object-fit:contain}
.cat2 b{font-size:13px;line-height:1.2;align-self:end}.cat2 small{color:var(--mute);font-size:11.5px;align-self:start}
@media(max-width:520px){.catg{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.cat2 b{font-size:12.5px}}
.foot2{margin-top:56px;padding:26px max(4vw,14px) 110px;border-top:1px solid var(--line);color:var(--mute);font-size:13px;display:flex;flex-wrap:wrap;gap:8px 22px}.foot2 a{color:var(--mute);padding:6px 0}.dev2{flex-basis:100%;font-size:11.5px;color:var(--mute)}
.hide{display:none!important}
</style>'''

# ---------- home page ----------
ROOT_DIR = os.path.dirname(D.rstrip('/'))
def thumb(src, w):
    """Smaller copy of a local photo for places that show it small (made once, kept in photos/t<w>/). Falls back to the original."""
    base, _, q = src.partition('?')
    if not base.startswith('photos/') or not base.lower().endswith(('.jpg', '.jpeg')): return src
    out = os.path.join(ROOT_DIR, 'photos', 't%d' % w, os.path.basename(base)); orig = os.path.join(ROOT_DIR, base)
    try:
        if not os.path.exists(orig): return src
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(orig):
            os.makedirs(os.path.dirname(out), exist_ok=True)
            im = Image.open(orig).convert('RGB'); im.thumbnail((w, w * 3)); im.save(out, 'JPEG', quality=78, optimize=True, progressive=True)
    except Exception: return src
    return 'photos/t%d/%s' % (w, os.path.basename(base)) + ('?' + q if q else '')


byname = {i['name']: i for i in ITEMS}
def tr90(t,n=84):
    t=t or ''
    if len(t)<=n: return t
    c=t[:n].rsplit(' ',1)[0].rstrip(' ,;:-')
    return c+'…'

# ---------- home page (Home A) ----------
n_items = len([i for i in ITEMS if i['kind'] != 'crew'])
n_crew = len([i for i in ITEMS if i['kind'] == 'crew'])
LD = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Arrowhead Cinepoint Audio Visual Rental",
      "description": "Camera, lens, lighting, grip, car rig and crew rental for film, TV commercials and music videos in Metro Manila.",
      "url": SITE, "image": SITE + "og-pick-gear-online.png", "priceRange": "₱₱",
      "address": {"@type": "PostalAddress", "streetAddress": "B7 L30, Topaz Street, Soldier Hills III", "addressLocality": "Caloocan City", "addressRegion": "Metro Manila", "addressCountry": "PH"},
      "telephone": "+639166876334", "email": "adam@arrowheadcinepoint.com", "areaServed": ["Metro Manila", "Philippines"], "sameAs": [CONTACT['facebook'], "https://www.instagram.com/arrowhead.cinepoint/"]}
CL = json.load(open(D + 'clients.json'))
CL_ORDER = ['Pizzabox Productions', 'Arcade', 'FR:GM:NT', 'Ilaya Ilaya', 'This Side Up', 'Pocket Media Productions', 'TBA Studios', 'Tatler Philippines', 'Eccholine', 'Equinox Manila']
MSG = CONTACT['messenger']
sec_slug = lambda t: slug(nice(t))
peso_n = lambda s: int(re.sub(r'[^\d]', '', str(s)) or 0)

PJ_IMG = json.load(open(D + 'photos.json')); webp_pair = G['webp_pair']
def tile(n, lazy=True, cls='', sizes='(max-width:760px) 28vw, 15vw'):
    img = thumb(PH[n]['t'], 560) if n in PH else ''
    # each screen picks the size it needs, so photos stay sharp
    ss = ''
    if n in PH and PH[n].get('t2'):
        big = webp_pair(PJ_IMG[n]['img'], big=True)
        ss = f' srcset="{esc(PH[n]["t"])} 256w, {esc(PH[n]["t2"])} 512w' + (f', {big[0]} {big[1]}w' if big and big[1] > 512 else '') + f'" sizes="{sizes}"'
    return f'<span class="tile {cls}">' + (f'<img src="{esc(img)}"{ss} alt="{esc(n)}" width="560" height="560"{" loading=lazy" if lazy else ""} decoding="async">' if img else '') + '</span>'
def per_of(it):
    t = rate_text(it).split(' · ')[0]
    m = re.match(r'(from )?(₱[\d,]+)\s*(.*)', t)
    return (m.group(2), m.group(3)) if m else (t, '')

# categories: six groups over the rate card's sections (any section not listed falls into Grip and rigs)
GROUPS = [('Cameras', ['cameras'], 'Blackmagic PYXIS 6K Full Kit'),
          ('Lenses and filters', ['lenses', 'lens-adapters', 'focus-matteboxes-and-filters'], 'DZOFilm Arcana Anamorphic Set'),
          ('Lighting', ['lighting', 'light-shaping'], 'Nanlite 720C'),
          ('Grip and rigs', ['stands-and-grip', 'camera-support', 'set-utilities', 'expendables', 'gimbals-and-stabilizers', 'vehicle-rigs'], 'C-stand'),
          ('Monitors, power and sound', ['video-village', 'power', 'sound-and-communication'], 'SWIT FM215 HDR Quad Monitor'),
          ('Crew', ['crew'], '')]
secs_by = {sec_slug(s['title']): s for s in SECS}
placed = {x for g in GROUPS for x in g[1]}
GROUPS = [(t, [x for x in ss if x in secs_by] + ([y for y in secs_by if y not in placed] if t == 'Grip and rigs' else []), pn) for t, ss, pn in GROUPS]
GROUPS = [g for g in GROUPS if g[1]]
cats_h = ''
for t, ss, pn in GROUPS:
    cnt = sum(len(secs_by[x]['items']) for x in ss)
    if t == 'Crew':
        names = [i['name'] for i in secs_by['crew']['items']]
        want = [x for x in ['Head Crew', 'Camera Technician', 'Grip / Lighting Technician', 'DIT / Data Wrangler'] if x in names] or names[:4]
        tl = '<span class="tile txt"><span class="t5 rl">Roles</span>' + ''.join(f'<span class="t4 rn">{esc(x)}</span>' for x in want) + '</span>'
        lab = f'{cnt} roles'
    else:
        if pn not in PH: pn = next((i['name'] for x in ss for i in secs_by[x]['items'] if i['name'] in PH), '')
        tl = tile(pn) if pn else '<span class="tile txt"><span class="t5 rl">Categories</span></span>'
        lab = f'{cnt} items'
    _pr = []
    for x in ss:
        for i in secs_by[x]['items']:
            m = re.match(r'₱([\d,]+)', per_of(i)[0])
            if m and int(m.group(1).replace(',', '')) > 0: _pr.append(int(m.group(1).replace(',', '')))
    frm = f'<span class="t4 cfr">from ₱{min(_pr):,} / day</span>' if _pr else ''
    cats_h += f'<a class="cat" href="gear.html#c={",".join(ss)}">{tl}<span class="nm"><span class="t3">{esc(t)}</span><span class="t5 mut">{lab}</span></span>{frm}</a>'

# work: published credits supplied by the owner. Kit links go to the item page when the item is still on the rate card.
IGN = 'Ian Guevarra, LPS & Choice Israel, LPS'
FX6, PYX = 'Sony FX6 Full Kit', 'Blackmagic PYXIS 6K Full Kit'
SHORT = lambda n: n.replace(' Full Kit', '').replace(' Prime Set', ' primes')
WORK2 = {
 1: ('Na Para Bang', 'Mariah Deborah', 'Cesca Lee, LPS', [FX6, 'Canon FD SSC Legacy Prime Set'], '50% 35%', 1),
 2: ('San Ka Na', 'Moira ft. Parokya Ni Edgar', 'Theo Lozada, LPS', [FX6, 'NISI Athena Prime Set', 'Canon New FD Prime Set'], '50% 4%', 1),
 3: ('Project Play', 'Penshoppe Active Wear', IGN, [PYX, 'DZOFilm Arles Prime Set'], '50% 50%', 1),
 5: ('Personal', 'Nadine Lustre', 'Ian Alexander Guevara, LPS', [], '50% 40%', 1),
 6: ('Sinigang', 'ALAMAT', 'Renz Gonzales', [FX6, 'Canon New FD Prime Set', 'Canon New FD Zoom Set'], '50% 70%', 1),
 7: ('New Moon', 'New Moon PH, Beauty is More', 'John Lexter Laguinday', [PYX, 'DZOFilm Arles Prime Set'], '50% 50%', 1),
 8: ("Dr. Wong's", 'Dr. S. Wong (IPI), Dapat Expert', 'Adam Dumaguin', [FX6, 'NISI Athena Prime Set'], '50% 50%', 1),
 9: ('Home Credit', 'Home Credit', 'Ardan Arcega', [PYX, 'DZOFilm Arles Prime Set'], '50% 50%', 1),
 10: ('Inspector Lutong', 'Knorr Professional, Unilever Food Solutions', 'Marco Limjap', [PYX], '50% 50%', 1),
}
# published credits: (director, production company); a blank stays off the card
CREDITS = {1: ('Samantha Lee', ''), 2: ('ER Alviz', 'Equinox Manila'), 3: ('Judd Figuerres', 'FRAGMENT'),
 5: ('Nadine Lustre', ''), 6: ('Kiko Magundayao & Tristan Ortega', '79th Film Production'),
 7: ('Daniel Roxas', 'Pizza Box Productions'), 8: ('Daniel Roxas', 'Pizza Box Productions'),
 9: ('Jai Reyes', 'This Side Up Manila'), 10: ('Gio Puyat', 'Unitel Straight Shooters Media Inc.')}
# where each project was posted, as supplied by the owner; a project with no entry gets no link
YT, IG = 'https://www.youtube.com/watch?v=', 'https://www.instagram.com/reel/'
LINKS = {1: (YT + 'ZUW1PjzE5vE', 'YouTube'), 2: (YT + 'fgDlEuuU9nY', 'YouTube'), 5: (YT + 'QRA6G5gYZDc', 'YouTube'),
 3: (YT + 'M31ROEQTp84', 'YouTube'), 9: (YT + 'GVrvR1djqXI', 'YouTube'),
 6: (YT + 'TqHyF8ER6sU', 'YouTube'), 7: (IG + 'DUXUSZqk112/', 'Instagram'), 8: (IG + 'DdVhdnpJBBa/', 'Instagram'),
 10: (YT + 'Lq-B_A8bmKw', 'YouTube')}
# every still sits in one 16:9 frame; the 4:3 stills are trimmed from the top or bottom by the crop set for each one in WORK2
def _wl(n, t):
    if n not in LINKS: return ''
    u, w = LINKS[n]
    return f'<a class="wl" href="{u}" target="_blank" rel="noopener" aria-label="Watch {esc(t)} on {w} (opens in a new tab)">Watch on {w}</a>'
def _wk(n):
    t, sub, cin, kits, pos, clip = WORK2[n]
    _alt = f'Still from {esc(t)}, shot by {esc(cin)}'
    img = (f'<img src="work/work-{n}-s.webp" srcset="work/work-{n}-s.webp 800w, work/work-{n}.webp 1920w" sizes="(max-width:760px) 66vw, 30vw" alt="{_alt}" loading="lazy" decoding="async" style="object-position:{pos}">')
    kh = ', '.join((f'<a class="kl" href="gear/{slug(k)}.html">{esc(SHORT(k))}</a>' if k in byname else esc(SHORT(k))) for k in kits)
    if clip and os.path.exists(os.path.join(ROOT_DIR, f'work/work-{n}.mp4')):
        med = img + f'<video muted loop playsinline preload="none" data-src="work/work-{n}.mp4" aria-label="Clip from {esc(t)}, shot by {esc(cin)}" style="object-position:{pos}"></video>'
    else:
        med = img
    # a name and its LPS stay together; "& Second Name, LPS" may drop to its own line
    by = ' '.join(f'<span class="wn">{"&amp; " if i else ""}{esc(x)}</span>' for i, x in enumerate(cin.split(' & ')))
    cw = ''.join(f'<p class="wcr">{lab} {esc(v)}</p>' for lab, v in (('Directed by', CREDITS[n][0]), ('Production:', CREDITS[n][1])) if v)
    return (f'<article class="wk"><div class="shot">{med}</div><div class="meta"><h3>{esc(t)}</h3><p class="wsb">{esc(sub)}</p>'
            f'<p class="wby">Shot by {by}</p><p class="wfu">Full unit by Arrowhead</p><div class="wcw">{cw}</div>{_wl(n, t)}</div></article>')
WFIRST_N, WMORE_N = (2, 1, 3), (6, 5, 7, 10, 9, 8)
assert sorted(WFIRST_N + WMORE_N) == sorted(WORK2)
_rows = lambda ns: ''.join('<div class="wrow">' + ''.join(_wk(n) for n in ns[i:i + 3]) + '</div>' for i in range(0, len(ns), 3))   # a row shares one height; widths follow each video's shape
WFIRST = '<div class="wgrid">' + _rows(WFIRST_N) + '</div>'
WMORE = '<div class="wgrid">' + _rows(WMORE_N) + '</div>'
WCOUNT = len(WORK2)

PROD_URL = {'This Side Up': ('https://thissideupmanila.com/', 'website'), 'TBA Studios': ('https://www.tba.ph/', 'website'), 'Pizzabox Productions': ('https://www.pizzaboxproductions.com/', 'website'),
            'Arcade': ('https://arcadefilmfactory.com/', 'website'), 'FR:GM:NT': ('https://www.instagram.com/frgmnt.mnl/', 'Instagram'), 'Ilaya Ilaya': ('https://www.ilayailaya.com/', 'website'),
            'Pocket Media Productions': ('https://www.facebook.com/pmproductionsinc/', 'Facebook'), 'Tatler Philippines': ('https://www.instagram.com/tatlerphilippines/', 'Instagram'),
            'Eccholine': ('https://eccholine.com/', 'website')}
import math
def lg(n):
    w, h = CL[n]['w'], CL[n]['h']; a = w / h; hh = min(math.sqrt(11000 / a), 76); ww = hh * a
    if ww > 210: ww = 210; hh = ww / a
    return f'<img src="{CL[n]["f"]}" alt="" loading="lazy" width="{ww:.0f}" height="{hh:.0f}">'
prods_h = ''
for n in CL_ORDER:
    if n not in CL: continue
    u, kind = PROD_URL.get(n, (None, ''))
    lab = {'website': f'{n} website', 'Instagram': f'{n} on Instagram', 'Facebook': f'{n} on Facebook'}.get(kind, n)
    if u: prods_h += f'<a class="prod" href="{esc(u)}" target="_blank" rel="noopener" aria-label="{esc(lab)}, opens in a new tab">{lg(n)}</a>'
    else: prods_h += '<div class="prod">' + lg(n).replace('alt=""', f'alt="{esc(n)}"') + '</div>'

# tech req sample: the lines are fixed, the names, rates and total come from the current rate card
def _rate_n(it):
    v = it['rates'][0][1] if it['kind'] == 'matrix' else it.get('rate', '')
    return peso_n(v)
SAMPLE = json.load(open(D + 'home_sample.json'))
srows = []
for r in SAMPLE['rows']:
    if r['kind'] == 'ask': srows.append(dict(r, rate=0))
    elif r['name'] in byname: srows.append(dict(r, rate=_rate_n(byname[r['name']])))
sample_ok = len(srows) >= 3
sample_h = ''
if sample_ok:
    rows = ''
    for ri, r in enumerate(srows):
        k = r['kind']; lab = {'exact': 'Exact match', 'close': 'Closest we have', 'ask': 'Needs your answer'}[k]
        if k == 'ask': nm = 'Arrowhead will check this line'; rt = ''; why = r.get('why') or 'Not on our list'
        else: nm = (f"{r['q']} x " if r['q'] > 1 else '') + r['name']; rt = peso(r['rate'] * r['q']); why = ''
        rows += (f'<li class="sr{" xs" if 1 < ri < len(srows) - 1 else ""}" data-k="{k}"><span class="raw">{esc(r["raw"])}</span><span class="m nm">{esc(nm)}</span><span class="m rt">{rt}</span>'
                 f'<span class="m tg"><i></i><span>{lab}{(" · " + esc(why)) if why else ""}</span></span></li>')
    tot = sum(r['rate'] * r['q'] for r in srows if r['kind'] != 'ask')
    cnt = ', '.join([f"{sum(1 for r in srows if r['kind'] == 'exact')} exact", f"{sum(1 for r in srows if r['kind'] == 'close')} close", f"{sum(1 for r in srows if r['kind'] == 'ask')} needs an answer"])
    sample_h = (f'<div class="tqsam" id="tqsam" role="group" aria-labelledby="tqsl"><div class="sh"><b class="t5" id="tqsl">Sample result</b><span class="t5 mut">{len(srows)} lines read</span></div>'
                f'<ol class="sl" id="tqsl2">{rows}</ol><button type="button" class="lnk more" id="tqmore" aria-expanded="false" aria-controls="tqsl2">See full sample</button>'
                f'<div class="sum"><span class="t4"><span class="sl-lg">All {len(srows)} lines: {cnt}</span><span class="sl-sm">All {len(srows)} lines</span></span><b>{peso(tot)}</b></div><p class="t5 mut fine">List rate per day. Your quote is usually lower.</p></div>')
sample_text = '\n'.join(r['raw'] for r in srows)
tq_h = ('<section class="tqs dk" id="tech-req" aria-labelledby="tqh"><div class="wrap"><h2 class="t1" id="tqh"><span>Paste your tech req.</span> <span>See your kit.</span></h2>'
        f'<div class="tqg{"" if sample_ok else " solo"}"><form class="tqbox" id="tqf" novalidate><label class="t4" for="tqt">Your tech req</label>'
        '<p class="t5 mut" id="tqhelp">Paste your list, cells from Excel or Google Sheets, or a Google Sheets link.</p>'
        '<textarea id="tqt" autocomplete="off" spellcheck="false" aria-describedby="tqhelp tqs" placeholder="2 x Sony FX6&#10;Nanlite 1200C&#10;C-stands x4"></textarea>'
        '<div class="tqact"><button class="btn" type="submit" id="tqb">Match my tech req</button>' + ('<button type="button" class="lnk" id="tqu">Use the sample list</button>' if sample_ok else '') + '</div>'
        '<p class="t5 mut" id="tqai">We may use our matching service to read lines we don\'t recognize. Please leave out personal details.</p><p class="pst" id="tqs" role="status"></p></form>' + '<div class="tqsam open tqlive" id="tqlive" role="group" aria-labelledby="tqll" hidden><div class="sh"><b class="t5" id="tqll">Your result</b><span class="t5 mut" id="tqlc"></span></div><p class="tqsn t5" id="tqsn" hidden><b>Just an example.</b> These lines are made up. Paste your own tech req in the box to see your kit.</p><ol class="sl" id="tql"></ol><div id="tqsk"></div><div class="sum"><span class="t4" id="tqls"></span><b id="tqlt"></b></div><p class="t5 mut fine">List rate per day. Arrowhead will confirm availability and your final quote.</p><div class="tqsend"><button type="button" class="btn" id="tqown" hidden>Paste your own tech req</button><button type="button" class="btn" id="tqgo">Continue</button><span class="t5 mut" id="tqhint">Next: your dates and contact details. Your request is not sent yet.</span></div></div></div></div></section>')


# the matching engine for the home page loads only when someone taps the box: one file, built from the same sources as the gear page
import hashlib
def _live_chunk():
    idx = G['INDEX']; a = idx.index("const $=s=>document.querySelector(s);"); b = idx.index("const ITEMS={};")
    pw = open(D + 'paste_web.js').read()
    blocks = ''.join(re.findall(r'/\*@live:\w\*/\n(.*?)/\*@/live:\w\*/\n', pw, flags=re.S))
    store = "const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};\n"
    return ("(function(){\nconst ROWS=" + json.dumps(G['ROWS'], ensure_ascii=False) + ";\n" + idx[a:b] + "const ITEMS={};\n" + store
            + open(D + 'matcher_web.js').read() + "\n" + blocks + "\n" + open(D + 'tq_live_rt.js').read() + "\n})();\n")
LIVE_JS = _live_chunk()
LIVE_V = hashlib.md5(LIVE_JS.encode()).hexdigest()[:8]
open(D + 'web/tq-live.js', 'w').write(LIVE_JS)
HOME_CSS = open(D + 'home.css').read()
HOME_JS = open(D + 'home.js').read().replace('__SAMPLE__', json.dumps(sample_text, ensure_ascii=False).replace('</', '<\\/')).replace('__LIVEV__', LIVE_V)

GUIDES = [('Camera rental', 'camera-rental-manila.html'), ('Lens rental', 'cinema-lens-rental-philippines.html'), ('Lighting rental', 'lighting-equipment-rental-manila.html'), ('Grip rental', 'grip-equipment-rental-philippines.html'),
          ('Gimbal rental', 'gimbal-rental-manila.html'), ('Video village rental', 'video-village-rental-manila.html'), ('Camera crew rental', 'camera-crew-rental-philippines.html')]
guides_h = '<nav class="gd" aria-label="Rental guides by category"><span class="gl mut">Rental guides</span>' + ''.join(f'<a class="lnk" href="{u}">{t}</a>' for t, u in GUIDES) + '</nav>'
# item pages: one guide link under "More in ..." for these categories
ITEM_GUIDE = {'CAMERAS': 0, 'LENSES': 1, 'LENS ADAPTERS': 1, 'FOCUS, MATTEBOXES AND FILTERS': 1, 'LIGHTING': 2, 'LIGHT SHAPING': 2, 'STANDS AND GRIP': 3, 'GIMBALS AND STABILIZERS': 4, 'VIDEO VILLAGE': 5}
ITEM_GUIDE_TXT = {'camera-rental-manila.html': 'Camera rental in Metro Manila', 'cinema-lens-rental-philippines.html': 'Cinema lens rental in the Philippines', 'lighting-equipment-rental-manila.html': 'Lighting rental in Metro Manila',
                  'grip-equipment-rental-philippines.html': 'Grip rental in the Philippines', 'gimbal-rental-manila.html': 'Gimbal rental in Metro Manila', 'video-village-rental-manila.html': 'Video village rental in Metro Manila'}
def guide_link(sec):
    k = ITEM_GUIDE.get(sec)
    if k is None: return ''
    u = GUIDES[k][1]
    return f'<div class="gl3"><a class="chip" href="../{u}">{ITEM_GUIDE_TXT[u]}</a></div>'

HOME_TITLE = 'Film equipment rental Philippines · Arrowhead Cinepoint'
HOME_DESC = 'Rent cameras, cinema lenses, lighting, grip and generators in Metro Manila, with crew. See day rates, build your list and get a quote. Pick-up in North Caloocan.'
RET_JS = """<script>(function(){try{var g=function(k){try{return JSON.parse(localStorage.getItem(k)||'[]')}catch(e){return[]}},E=function(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')};
var rv=g('ah_rv').filter(function(x){return x.t});if(rv.length){document.getElementById('rvhg').innerHTML=rv.slice(0,4).map(function(x){return '<a class="kitn" href="gear/'+E(x.s)+'.html"><span class="tile">'+(x.t?'<img src="'+E(x.t)+'" alt="'+E(x.n)+'" loading="lazy" width="560" height="560">':'')+'</span><span><span class="t4" style="font-weight:600;display:block">'+E(x.n)+'</span><span class="t4" style="display:block;margin-top:4px">'+E(x.p)+'</span></span></a>'}).join('');document.getElementById('rvh').classList.remove('hide')}
var h=g('ah_hist');if(h.length){var r=h[0],n=r.c.reduce(function(a,x){return a+(x[2]||1)},0),d=new Date(r.d).toLocaleDateString('en-PH',{month:'short',day:'numeric'});var fm=g('ah_form'),nm=String((fm&&fm.f_name)||'').trim().split(/\\s+/)[0].slice(0,20);if(nm)document.getElementById('againh').textContent='Kumusta, '+nm;document.getElementById('againt').textContent='Welcome back. '+(r.p?r.p+' · ':'')+'Your last list: '+n+(n===1?' item':' items')+', sent '+d+'.';document.getElementById('again').classList.remove('hide')}}catch(e){}})()</script>
<script>{const h=location.hash;if(/^#(l|list|add|c|q)=/.test(h))location.replace('gear.html'+h)}</script>"""
# ---------- starter lists: names as on the rate card; prices always come from the rate card ----------
STARTERS = [
 ('Music video', 'music video', "Sony FX6 Full Kit x1, Canon New FD Prime Set x1, Tilta Nucleus M II x1, Tilta Mirage Mattebox Full Kit x1, Vaxis Black Mist Set (95mm) x1, Sachtler Video 18SB Tripod x1, Nanlite 1200C x1, Nanlite PavoTube II 30C x4, C-stand x6, Hi-roller Stand x1, Sandbag x2, Jojen 1200W Water Haze Machine x1",
  ['Sony FX6 Full Kit', 'Canon New FD Prime Set', 'Nanlite 1200C', 'Nanlite PavoTube II 30C'], ''),
 ('TVC', 'TVC', "Blackmagic PYXIS 6K Full Kit x1, DZOFilm Arles Prime Set x1, Tilta Nucleus M II x1, Tilta Mirage Mattebox Full Kit x1, Sachtler Video 20P Tripod x1, Nanlux 1200B x1, Nanlite 720B x2, Parabolic Softbox 120 x1, 4x4 Floppy x4, 4x4 Panel with 216 Diffusion x2, C-stand x10, Hi-roller Stand x3, Sandbag x6, Seetec Playback (1 camera) x1",
  ['Blackmagic PYXIS 6K Full Kit', 'DZOFilm Arles Prime Set', 'Nanlux 1200B', 'C-stand'], ''),
 ('Film', 'film', "Sony FX6 Full Kit x1, NISI Athena Prime Set x1, Tilta Nucleus M x1, Tilta Mirage Mattebox Base Kit x1, Sachtler Ace XL II Tripod x1, Nanlite 500B x2, Nanlite PavoTube II 15C x2, 4x4 Floppy x2, C-stand x6, Hi-roller Stand x2, Sandbag x4, Sennheiser MKH 416 x1, TASCAM Portacapture X8 Recorder x1, Carbon Fiber Boom Pole x1",
  ['Sony FX6 Full Kit', 'NISI Athena Prime Set', 'Nanlite 500B', 'Sennheiser MKH 416'], ''),
 ('Student project', 'student', "Sony FX6 Full Kit x1, Sigma Art Zoom Set x1, Benro BV8 Tripod x1, Nanlite 300B x2, Lantern Softbox x1, C-stand x4, Sandbag x4, 5-in-1 Reflector, 80cm x1, Audio-Technica AT875R x1, TASCAM Portacapture X8 Recorder x1, Carbon Fiber Boom Pole x1",
  ['Sony FX6 Full Kit', 'Sigma Art Zoom Set', 'Nanlite 300B', 'Audio-Technica AT875R'], "50% off equipment with a valid school ID. Tick I'm a student in your list."),
]
def _resolve(nm):
    it = byname.get(nm)
    if it and it['kind'] != 'crew': return it, 0
    m = re.match(r'(.+?) \((.+)\)$', nm)          # "Seetec Playback (1 camera)" picks the option; "(95mm)" is only a size note
    it = byname.get(m.group(1)) if m else None
    if not it or it['kind'] == 'crew': return None, 0
    if it['kind'] == 'matrix':
        for j, (lab, _) in enumerate(it['rates']):
            if lab.lower() == m.group(2).lower(): return it, j
        return it, 0
    return it, 0
def _rate(it, o):
    v = it['rates'][o][1] if it['kind'] == 'matrix' else it.get('rate', '')
    return peso_n(v)
def _wof(it):   # real wattage of a light, the same reading as the gear page (500W and up needs a Hi-roller or Combo stand)
    if it['sec'] != 'LIGHTING': return 0
    m = re.search(r'F(\d{3,4})B?i?\b', it['name']) or re.search(r'\b(\d{3,4})[BCX]?\b', it['name'])
    return int(m.group(1)) if m else 0
def _crew_total(got):
    # the same crew the gear page suggests in its default Crew mode (computeCrew in tools_js.txt), priced from the rate card
    its = [(it, q) for it, o, q in got if it['kind'] not in ('crew', 'exp')]
    has = lambda rx: sum(q for it, q in its if re.search(rx, it['name'], re.I))
    R = []
    def put(n, q):
        if n not in byname or q < 1: return
        for r in R:
            if r[0] == n: r[1] += q; return
        R.append([n, q])
    if has(r'Ronin 2 Full Kit'): put('Ronin R2 Technician', 1)
    if has(r'Hard Rig|Hydra|Mamba'): put('Car Rigger', 1); put('Car Rig Grip (Utility)', 2 if has(r'Hard Rig|Hydra') else 1)
    pb, vtr = has(r'Playback$'), has(r'VTR Rack System')
    if pb or vtr: put('Video Assist Operator (with system)', 1); put('Video Assist Assistant', 2)
    if has(r'Maxi Stand'): put('Maxi Operator', has(r'Maxi Stand'))
    dd = has(r'Doorway Dolly'); jib = has(r'Jimmy Jib')
    if dd: put('Doorway Dolly Operator', 1)
    if jib: put('Jib Operator', 1)
    g12, g4 = has(r'12KVA'), has(r'4KVA')
    if g12 or g4: put('Generator Operator / Power Lead', 1)
    if g12: put('Generator Operator Assistant', 1)
    rest = [(it, q) for it, q in its if not re.search('MotoCrane', it['name'], re.I)]
    cams, rs = has(r'PYXIS|FX6'), has(r'RS4 Pro|RS3 Pro')
    if cams:
        if rs:
            put('Camera and RS3/4 Ronin Technician', 1)
            if cams > 1: put('Camera Technician', cams - 1)
        else: put('Camera Technician', cams)
    elif rs: put('Camera and RS3/4 Ronin Technician', 1)
    elif any(it['sec'] == 'LENSES' for it, q in its): put('Caretaker', 1)
    if not pb and not vtr and has(r'Monitor|Transmitter'): put('Video Assist Operator (patch only)', 1)
    big = sum(q for it, q in its if _wof(it) >= 600)
    bigF = has(r'(12x12|20x20) (Butterfly|Tubular Frame)')
    mid = sum(q for it, q in its if it['sec'] == 'LIGHTING' and re.search(r'Nanlite (500|300)|F22C|FL200R|MixPanel', it['name'], re.I))
    small = sum(q for it, q in its if it['sec'] == 'LIGHTING') - big - mid
    st = has(r'C-stand|Hi-roller|Wind-up|Combo Stand|8x8 Butterfly|10x10 Butterfly')
    if big or bigF: g = 6 if big + bigF >= 6 else 5 if big + bigF >= 4 else 4
    elif mid >= 2 or st >= 4: g = 3
    elif mid or small >= 3 or st: g = 2
    elif small: g = 1
    else: g = 0
    put('Grip / Lighting Technician', g)
    if dd: put('Dolly Grip (Utility)', 1)
    if jib: put('Jib Grip (Utility)', 1)
    t = sum(r[1] for r in R)
    if rest and t >= 2:
        n = t + 1
        R.insert(0, ['Head Crew (Team of 10+)' if n >= 10 else 'Head Crew', 1])
    return sum(_rate(byname[n], 0) * q for n, q in R if n in byname)
def _stand_check(got, label):
    # a Starter list must open with no stand warning: one Hi-roller or Combo stand for every light of 500W and up
    big = sum(q for it, o, q in got if _wof(it) >= 500); safe = sum(q for it, o, q in got if it['name'] in ('Hi-roller Stand', 'Combo Stand'))
    assert safe >= big, f'{label}: {big} big lights but {safe} Hi-roller/Combo stands'
    for it, o, q in got:
        m = re.search(r'\d+', str(it.get('qty', '')))
        assert not m or q <= int(m.group()), f'{label}: {it["name"]} x{q} is over stock'
def starter(spec):
    got = []
    for nm, q in re.findall(r'(.+?) x(\d+)(?:, |$)', spec):
        it, o = _resolve(nm)
        if it: got.append((it, o, int(q)))      # renamed or removed items are skipped
    return got
_codes = {}
for _i in ITEMS: _codes.setdefault(hc(_i['name']), []).append(_i['name'])
STARTER_TOTALS = {}; STARTER_CREWED = {}
def starter_card(label, key, spec, mains, note):
    got = starter(spec)
    if not got: return ''
    total = sum(_rate(it, o) * q for it, o, q in got)
    _stand_check(got, label)
    crewed = total + _crew_total(got)
    STARTER_TOTALS[key] = total; STARTER_CREWED[key] = crewed
    for it, o, q in got: assert len(_codes[hc(it['name'])]) == 1, it['name']
    url = 'gear.html#l=' + '.'.join(hc(it['name']) + (f'*{q}' if q > 1 or o else '') + (f'-{o}' if o else '') for it, o, q in got) + ('!stu' if key == 'student' else '!st')
    by_got = {it['name']: (it, o, q) for it, o, q in got}
    shown = [by_got[n] for n in mains if n in by_got][:4] or got[:3]
    lis = ''.join(f'<li>{esc(it["name"])}{f" ×{q}" if q > 1 else ""}</li>' for it, o, q in shown)
    more = len(got) - len(shown)
    if more > 0: lis += f'<li class="mut">Plus {more} more item{"s" if more != 1 else ""}</li>'
    PIC = {'music video': 'Nanlite 1200C', 'TVC': 'Blackmagic PYXIS 6K Full Kit', 'film': 'NISI Athena Prime Set', 'student': 'Sony FX6 Full Kit'}
    n0 = next((n for n in [PIC.get(key)] + [x[0]['name'] for x in shown] if n in by_got and n in PH), shown[0][0]['name'])
    nt = f'<p class="t5 stnote">{esc(note)}</p>' if note else ''
    return (f'<article class="stc"><div class="sth">{tile(n0, sizes="(max-width:640px) 88px, (max-width:1099px) 40vw, 22vw")}<div><h3 class="t3">{esc(label)}</h3>'
            f'<p class="stp"><b>{peso(total)}</b> per day, gear only</p><p class="stp"><b>{peso(crewed)}</b> per day, with crew</p></div></div><ul class="stl">{lis}</ul>{nt}'
            f'<a class="btn" href="{url}">Open {esc(key)} list</a></article>')
starter_h = ''.join(starter_card(*a) for a in STARTERS)
_hr = [(n, per_of(byname[n])[0]) for n in ['Sony FX6 Full Kit', 'Nanlite 1200C', 'C-stand'] if n in byname]
HRATES = ('<p class="hrates t5">' + ' <span aria-hidden="true">·</span> '.join(f'<span class="nw">{esc(n)} <b>{esc(r)}</b></span>' for n, r in _hr) + ' <span class="mut">per day</span></p>') if _hr else ''
starter_sec = ('<section class="sx dk" id="starter" aria-labelledby="sth2"><div class="wrap"><h2 class="t2" id="sth2">Start with your shoot.</h2>'
               '<p class="mut stsub">No tech req yet? Open a starter list, then change anything you like.</p>'
               f'<div class="stg">{starter_h}</div><p class="t5 mut stn">These are starting points. We confirm availability, crew and your final price in your quote.</p></div></section>') if starter_h else ''
print('starter totals', STARTER_TOTALS)

HOME = head(HOME_TITLE, HOME_DESC, '', extra='<link rel="preload" as="image" href="photos/bumper-poster.jpg" fetchpriority="high"><script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>') + '<style>' + HOME_CSS + '</style></head><body class="dk">\n' + G['nav_html']('', work=True) + f'''
<main>
<section class="dk film hero" aria-label="Arrowhead Cinepoint reel"><div class="reel"><video id="reel" muted loop playsinline preload="none" poster="photos/bumper-poster.jpg" aria-label="Arrowhead Cinepoint reel, no sound"></video></div>
<div class="band"><div class="wrap"><div class="row"><h1 class="t1"><span>Camera, lighting</span> <span>and grip.</span> <span>Crew from us too.</span></h1>
<div class="side"><p class="mut">Film equipment rental in the Philippines for movies, commercials and music videos. Rent the full unit or just what you need. Pick-up in North Caloocan, Metro Manila.</p>
{HRATES}
<div class="acts"><a class="btn" href="gear.html">See gear and day rates</a><a class="lnk" href="#tech-req" id="hbtn">Or paste your tech req</a></div>
<button class="pause" id="pz" aria-pressed="false">Pause reel</button></div></div></div></div></section>
<section class="dk hide" id="again" aria-label="Welcome back"><div class="wrap"><div><h2 class="t3" id="againh">Kumusta</h2><p class="mut" id="againt"></p></div><a class="btn" href="gear.html#reorder">Reorder your last list</a></div></section>

<section class="sx dk hide" id="rvh"><div class="wrap"><h2 class="t2">Pick up where you left off</h2><div class="rvg" id="rvhg"></div></div></section>

<section class="sx dk"><div class="wrap"><h2 class="t2">What we rent</h2><div class="cats">{cats_h}</div><p class="allc"><a class="lnk" href="gear.html">All {len(SECS)} categories: {n_items} items and {n_crew} crew roles</a></p>{guides_h}</div></section>

{starter_sec}

{tq_h}

<section class="sx dk" id="info"><div class="wrap"><div class="info">
<div><h3 class="t3">How booking works</h3><ol><li>Build your list, or paste your tech req.</li><li>Add your shoot details and send your request.</li><li>We confirm and send your quote.</li><li>Pick up in North Caloocan. Operators and crew are billed at their day rates.</li></ol></div>
<div><h3 class="t3">For production companies</h3><ul><li>Company documents and BIR-registered invoices on request.</li><li>Rental agreement and billing statement per job.</li><li>Payment by BPI bank transfer.</li><li>Package rates.</li></ul><a class="lnk" href="{MSG}">Request our company documents</a></div>
<div><h3 class="t3">Students</h3><p>50% off equipment with a valid school ID.</p><a class="lnk" href="terms.html#students">Student rates</a></div></div></div></section>

<section class="sx dk" id="work"><div class="wrap"><h2 class="t2 wh"><span>Great cinematographers.</span> <span>Full unit by Arrowhead.</span></h2><p class="mut wsub">Camera, lenses, lighting and grip, all from one rental house.</p>
<div class="wctl"><button class="pause" id="wpz" aria-pressed="false">Pause clips</button><span class="t5 mut" id="whint"><span class="hd2">Hover over a project to play its clip.</span><span class="hm2">The clip nearest the middle of your screen plays.</span></span></div>
<div class="wrows" id="wrows">{WFIRST}<div id="wmore" hidden>{WMORE}</div></div>
<button type="button" class="lnk wbtn" id="wall" aria-expanded="false" aria-controls="wmore" data-n="{WCOUNT}">See all {WCOUNT} projects</button><p class="t5 mut wlps">LPS: Lupon ng Pilipinong Sinematograpo</p></div></section>

<section class="sx dk film" id="productions"><div class="wrap"><h2 class="t2">Productions we work with</h2><p class="mut psub">Film, commercial and music video teams that rent from Arrowhead. Select a logo to visit their page.</p><div class="prods">{prods_h}</div></div></section>

<section class="aws dk film" aria-labelledby="awh"><div class="wrap"><h2 class="sro" id="awh">Arrowhead in numbers</h2>
<ul class="qn" aria-label="Arrowhead in numbers"><li><b class="t3">132+</b><span class="t5 mut">full-unit production bookings in 2026</span></li><li><b class="t3">100+</b><span class="t5 mut">crew deployed every month</span></li><li><b class="t3">20</b><span class="t5 mut">shoots a month on average</span></li></ul></div></section>

<section class="treq dk" id="treq" aria-labelledby="treqh"><div class="wrap"><h2 class="t3 treqh" id="treqh">Ready to build your list?</h2><div class="acts"><a class="btn" href="gear.html">See gear and day rates</a><a class="lnk" href="gear.html#paste">Or paste your tech req</a></div><p class="treqc t4"><a href="{MSG}">Message us</a> or call or text <a href="tel:+639166876334">0916 687 6334</a></p><p class="t5 mut treqp">Pick-up only, North Caloocan. You can book your own courier.</p></div></section>
</main>
''' + G['foot_html']('', 'Pick-up only.') + '''
''' + RET_JS + HOME_JS + '</body></html>'
open(D + 'web/index.html', 'w').write(fill(HOME, HOME_TITLE, HOME_DESC, '', motion=False))

# ---------- one page per item ----------
FULLUNIT = '<section class="sec2 fu"><div><h2>Need the full unit?</h2><p>Camera, lenses, lighting, grip and crew can all come from Arrowhead. Paste your tech req and see everything in one list.</p></div><a class="btn" href="%P%gear.html#paste">Paste your tech req</a></section>'
SUGP = [('PYXIS|FX6', ['DZOFilm Arles Prime Set', 'Tilta Nucleus M II', 'Tilta Mirage Mattebox Full Kit', '188Wh V-mount Battery', 'Accsoon CineView SDI Transmitter']), ('Prime Set|Zoom Set|Anamorphic Set', ['Tilta Nucleus M II', 'Tilta Mirage Mattebox Full Kit', 'Vaxis Black Mist Set']), ('Mattebox', ['Vaxis Black Mist Set', 'Vaxis Pure Mist Set', 'Neewer 4x5.65 ND Filter Kit']), ('Ronin 2 Full Kit', ['Ronin 2 Stand', 'Accsoon CineView SDI Transmitter']), ('RS4 Pro|RS3 Pro', ['Tilta Nucleus Nano II', 'Accsoon CineView HDMI Transmitter', 'Ronin RS4 / RS3 Stand']), ('Jimmy Jib', ['Sandbag', 'Accsoon CineView SDI Transmitter']), ('Nanlux 1200B|Nanlite 1200C|Nanlite 720|Nanlite 500', ['Hi-roller Stand', 'Nanlite Rapid 90 Parabolic Softbox', 'Nanlite Fresnel', 'Sandbag']), ('Nanlite 300|Nanlite 120|Nanlite 60B', ['C-stand', 'Lantern Softbox', 'Nanlite Fresnel', 'Sandbag']), ('Butterfly|Tubular Frame', ['Hi-roller Stand', 'Sandbag']), ('Playback', ['Foldable VTR Cart', 'Production Cart, Medium (1.5x3ft)']), ('Sennheiser|AT875R', ['Carbon Fiber Boom Pole', 'TASCAM Portacapture X8 Recorder']), ('TASCAM', ['Deity TC-1 Timecode']), ('Generator', ['30m Generator Cable', 'Straight Cable Extension', '15m Extension Reel']), ('Oil Haze', ['Haze Liquid (Oil)']), ('Water Haze', ['Haze Liquid (Water)'])]
def together(n):
    out = []
    for rx, lst in SUGP:
        if re.search(rx, n, re.I):
            for m in lst:
                if m in byname and m != n and m not in out and byname[m]['kind'] != 'crew': out.append(m)
    return out[:4]
def cph(nm, pre='', alt='', big=False):
    # card photo: small and large versions, or a quiet placeholder (desktop only) so a row of cards stays even
    ph = PH.get(nm)
    if not ph: return '<span class="ph none" aria-hidden="true"></span>'
    ss = ''
    if ph.get('t2'):
        b = webp_pair(PJ_IMG[nm]['img'], big=True) if big else None
        ss = f' srcset="{esc(pre + ph["t"])} 256w, {esc(pre + ph["t2"])} 512w' + (f', {pre}{b[0]} {b[1]}w' if b and b[1] > 512 else '') + f'" sizes="(max-width:1099px) 45vw, {"520px" if big else "260px"}"'
    return f'<span class="ph"><img src="{esc(pre + ph["t"])}"{ss} alt="{esc(alt)}" width=256 height=256 loading="lazy" decoding="async"></span>'
def card_h(x):
    nm = x['name']
    return f'<a class="card" href="{slug(nm)}.html">{cph(nm, "../")}<b>{esc(nm)}</b><span class="pr">{esc(rate_text(x).split(" · ")[0])}</span></a>'
RV_JS = """<script>(function(){var c=%CUR%;try{var k='ah_rv',l=JSON.parse(localStorage.getItem(k)||'[]').filter(function(x){return x.s!==c.s}),show=l.slice(0,4);l.unshift(c);localStorage.setItem(k,JSON.stringify(l.slice(0,12)));if(!show.length)return;var E=function(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')};document.getElementById('rvg').innerHTML=show.map(function(x){return '<a class="card" href="'+E(x.s)+'.html">'+(x.t?'<span class="ph"><img src="../'+E(x.t)+'" srcset="../'+E(x.t)+' 256w, ../'+E(x.t.replace('/w256/','/w512/'))+' 512w" sizes="(max-width:1099px) 45vw, 260px" alt="" loading="lazy"></span>':'<span class="ph none" aria-hidden="true"></span>')+'<b>'+E(x.n)+'</b><span class="pr">'+E(x.p)+'</span></a>'}).join('');document.getElementById('rv').classList.remove('hide')}catch(e){}})()</script>"""
def rv_html(n, sl, it):
    cur = json.dumps({'n': n, 's': sl, 't': PH.get(n, {}).get('t', ''), 'p': rate_text(it).split(' · ')[0]}, ensure_ascii=False).replace('</', '<\\/')
    return '<section class="sec2 hide" id="rv"><h2>Recently viewed</h2><div class="grid" id="rvg"></div></section>' + RV_JS.replace('%CUR%', cur)

import os
os.makedirs(D + 'web/gear', exist_ok=True)
for f in os.listdir(D + 'web/gear'): os.remove(D + 'web/gear/' + f)
pages = []
for it in ITEMS:
    if it['kind'] == 'crew': continue
    n, s = it['name'], slug(it['name'])
    ph = PH.get(n)
    img = ('../' + ph['f']) if ph and ph['f'].startswith('photos/') else (ph['f'] if ph else '')
    _b = webp_pair(PJ_IMG[n]['img'], big=True) if img.startswith('../photos/') and n in PJ_IMG else None
    pic = '../' + _b[0] if _b and _b[1] >= 600 else img   # lighter copy for the page; previews keep the original
    secname = nice(it['sec'])
    desc = f"Rent the {n} in Metro Manila from Arrowhead Cinepoint. {rate_text(it)}." + (f" {it['spec']}." if it['spec'] else '') + (f" Includes {it['inc']}." if it['inc'] else '')
    desc = tr90(desc.replace('..', '.'),300)
    ld = {"@context": "https://schema.org", "@type": "Product", "name": n, "description": (it['spec'] or it['inc'] or n),
          "category": secname, "brand": {"@type": "Brand", "name": n.split()[0]},
          "offers": {"@type": "Offer", "priceCurrency": "PHP", "price": low_price(it), "availability": "https://schema.org/InStock",
                     "url": SITE + 'gear/' + s + '.html', "seller": {"@type": "Organization", "name": "Arrowhead Cinepoint Audio Visual Rental"}}}
    if img: ld['image'] = SITE + img.replace('../', '').split('?')[0]
    sib = [x for x in ITEMS if x['sec'] == it['sec'] and x['name'] != n and x['kind'] != 'crew'][:4]
    sibh = ''.join(f'<a class="card" href="{slug(x["name"])}.html">{cph(x["name"], "../")}<b>{esc(x["name"])}</b><span class="pr">{esc(rate_text(x).split(" · ")[0])}</span></a>' for x in sib)
    rows = []
    if it['kind'] == 'matrix': rows += [(l, peso(p) + ' per day') for l, p in it['rates']]
    else: rows.append(('Rate', rate_text(it)))
    if it.get('mount'): rows.append(('Mount / type', it['mount']))
    if it.get('qty'): rows.append(('Available', it['qty']))
    if it['inc']: rows.append(("What's included", it['inc']))
    if it['op']: rows.append(('Goes out with', it['op']))
    _rt = rate_text(it).split(' · ')
    big = f'From {peso(low_price(it))} per day' if it['kind'] == 'matrix' else _rt[0]
    bm = re.match(r'^((?:From )?₱[\d,.]+)(.*)$', big)
    price = '<p class="price">' + (f'<b>{esc(bm[1])}</b>{esc(bm[2])}' if bm else f'<b>{esc(big)}</b>') + (f' <span>{esc(" · ".join(_rt[1:]))}</span>' if it['kind'] != 'matrix' and _rt[1:] else '') + '</p>'
    tbl = ''.join(f'<tr{" class=rate" if a == "Rate" else ""}><th>{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in rows)
    page = head(f'{n} rental · Arrowhead Cinepoint', desc, f'gear/{s}.html', depth=1,
                extra='<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>') + COMMON_CSS + '''<style>
.top{background:var(--plate);color:#fff}.top .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding-block:14px}.top a.home{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:600;font-size:14px}.top img{width:34px}.top .links{margin:0}
.crumb{font-size:13px;color:var(--mute);margin:20px 0 0}.crumb a{color:var(--mute)}
.item{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(18px,4vw,44px);margin-top:16px;align-items:start}
.item .pic{background:#fff;border:1px solid var(--line);border-radius:14px;aspect-ratio:1;display:flex;align-items:center;justify-content:center;padding:18px}.item .pic img{width:100%;height:100%;object-fit:contain}
.item h1{margin:0;font-size:clamp(24px,3.6vw,36px);line-height:1.1;font-weight:600}.item .spec{color:var(--mute);margin:8px 0 14px}
.item table{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0 16px}.item th{text-align:left;color:var(--mute);font-weight:500;width:38%;padding:8px 8px 8px 0;vertical-align:top;border-bottom:1px solid var(--line)}.item td{padding:8px 0;border-bottom:1px solid var(--line)}
.item .acts{display:flex;flex-wrap:wrap;gap:10px}.fine{font-size:12.5px;color:var(--mute);margin-top:12px}
@media(max-width:760px){.item{grid-template-columns:1fr}}.item.nopic{grid-template-columns:1fr;max-width:760px}
</style></head><body>
<main class="wrap">
<p class="crumb"><a href="../">Home</a> › <a href="../gear.html#c=''' + slug(secname) + '''">''' + esc(secname) + '''</a> › ''' + esc(n) + '''</p>
<div class="item''' + ('' if img else ' nopic') + '''">''' + (f'<div class="pic"><img src="{esc(pic)}" alt="{esc(n)}" fetchpriority="high"></div>' if img else '') + '''
<div class="info"><h1>''' + esc(n) + '''</h1>''' + (f'<p class="spec">{esc(it["spec"])}</p>' if it['spec'] else '') + price + '''
<table>''' + tbl + '''</table>
<div class="acts"><a class="btn" href="../gear.html#add=''' + hc(n) + '''">Add to my list</a><a class="btn ghost" href="%%MSG%%">Ask on Messenger</a></div>
<p class="fine">Day rate per 14-hour shoot day in Philippine Peso. Package discounts apply. Students get 50% off equipment.''' + (' Product photo for reference.' if img else '') + '''</p></div></div>
''' + (('<section class="sec2"><h2>Rented together</h2><div class="grid">' + ''.join(card_h(byname[m]) for m in together(n)) + '</div></section>') if together(n) else '') + FULLUNIT.replace('%P%', '../') + (f'<section class="sec2"><h2>More in {esc(secname)}</h2><div class="grid">{sibh}</div>{guide_link(it["sec"])}</section>' if sibh else '') + rv_html(n, s, it) + '''
</main>
%%FOOT%%
</body></html>'''
    _h = fill(page, f'{n} rental · Arrowhead Cinepoint', desc, f'gear/{s}.html')
    _pj = PJ.get(n, {}).get('img', '')
    _src = D + 'web/' + _pj.split('?')[0] if _pj.startswith('photos/') else ''
    if _src and os.path.exists(_src):
        os.makedirs(D + 'web/photos/og', exist_ok=True)
        _r = it['rates'][0][1] if it['kind'] == 'matrix' else it.get('rate', '')
        _rate = (('from ' if it['kind'] == 'matrix' else '') + peso(_r)) if _r else ''
        og_card(n, _rate, 'per 14-hour shoot day', _src, D + f'web/photos/og/{s}.jpg')
        _h = _h.replace(SITE + 'og-pick-gear-online.png', SITE + f'photos/og/{s}.jpg')
    open(D + f'web/gear/{s}.html', 'w').write(_h)
    pages.append(f'gear/{s}.html')

# ---------- category landing pages (search-friendly, built from the live rate card) ----------
LAND = [
 dict(slug='camera-rental-manila', h1='Cinema camera rental in Metro Manila', mt='Cinema camera rental Manila · Sony FX6, Blackmagic PYXIS 6K',
      desc='Rent a Sony FX6 or Blackmagic PYXIS 6K full kit in Metro Manila. Built-up cinema camera packages with media, monitor and adapters, from Arrowhead Cinepoint in North Caloocan.',
      secs=['CAMERAS'], also=['camera-support', 'gimbals-and-stabilizers', 'power'],
      lead='Two full-frame cinema cameras, each built up and ready to shoot. Both go out as a full kit with rods, plates, cards and adapters.',
      pts=[('Sony FX6: when you need speed',
            'E-mount, full-frame 4K up to 120fps, built-in variable ND and dual base ISO. It suits documentary, commercial and event work where you reframe and relight quickly and cannot stop to swap ND filters.'),
           ('Blackmagic PYXIS 6K: when you are grading',
            'L-mount, full-frame 6K in Blackmagic RAW with 13 stops of dynamic range. It suits shoots where the image will be graded properly and you want RAW to work with.'),
           ('What is in the kit',
            'Both kits come with rods, handles and a V-mount plate, a top monitor, a manual follow focus, and EF, PL and FD adapters, so most of our lens sets fit right away. The FX6 kit carries four CFexpress cards with a reader. The PYXIS kit carries two 1TB SSDs.'),
           ('Pair it with the right lens set', 'Our cinema lens sets are in PL, EF and FD mounts. See <a href="cinema-lens-rental-philippines.html">cinema lens rental</a> to match a set to your camera.')],
      faq=[('How much is a cinema camera rental per day?', 'Both the Sony FX6 Full Kit and the Blackmagic PYXIS 6K Full Kit are listed at ₱14,000 per 14-hour shoot day. Your quote is usually lower because package discounts are applied.'),
           ('Does the camera come with a camera technician?', 'Our gear goes out with Arrowhead crew. Build your list and we work out a tentative crew from it; the final crew is confirmed in your quote.'),
           ('Can I rent the camera for a student film?', 'Yes. Students get 50% off equipment with a valid school ID.')]),
 dict(slug='cinema-lens-rental-philippines', h1='Cinema lens rental in the Philippines', mt='Cinema lens rental Philippines · PL, EF and vintage FD sets',
      desc='Rent cinema lens sets in the Philippines: DZOFilm Arles, Arcana anamorphic, NISI Athena, Sigma Art, Canon FD and more, in PL, EF and FD mounts. Arrowhead Cinepoint, North Caloocan.',
      secs=['LENSES', 'LENS ADAPTERS'], also=['cameras', 'focus-matteboxes-and-filters'],
      lead='Matched cine primes and zooms, anamorphic glass, fast photo primes and vintage Canon FD sets. Sets are rented complete, so your focal lengths are already matched.',
      pts=[('Pick the look first',
            'For a clean, modern full-frame image, start with the DZOFilm Arles or NISI Athena PL sets. For a wider, more stretched frame, the DZOFilm Arcana is a 1.5x anamorphic set. For a softer, older look, the Canon FD sets and a few single character lenses like the Lomography Petzval and the Helios give swirly bokeh.'),
           ('Then check the mount',
            'Sets come in PL, EF and FD. Our Sony FX6 and Blackmagic PYXIS 6K kits include EF, PL and FD adapters. Some sets also ship with their own adapters, listed under what is included. Other adapters are in the adapters section if you are bringing your own camera.'),
           ('Budget sets',
            'The DZOFilm Vespid, Sigma Art and Canon FD sets are the lower-cost options. The Sigma Art sets are fast photo glass with autofocus when used with the MC-11 adapter.'),
           ('Not sure which set?', 'Paste your lens list into <a href="gear.html">our gear page</a> and it will suggest the closest sets we carry.')],
      faq=[('How much does a cinema lens set cost per day?', 'Sets are priced per day from the rate card below, from ₱1,500 for a single lens to ₱16,000 for the DZOFilm Arles T1.4 prime set. Your quote is usually lower with package discounts.'),
           ('Can I rent lenses without a camera?', 'Yes, you can list only lenses. Our gear goes out with Arrowhead crew, and a caretaker looks after the lenses on set.'),
           ('Do you have anamorphic lenses?', 'Yes. The DZOFilm Arcana Anamorphic Set is 1.5x, with 32, 45 and 75mm lenses at T2.1, in PL mount.')]),
 dict(slug='lighting-equipment-rental-manila', h1='Lighting equipment rental in Metro Manila', mt='Lighting equipment rental Manila · Nanlite, Nanlux, Aputure, Godox',
      desc='Rent film lighting in Metro Manila: Nanlux and Nanlite LED fixtures, PavoTube tubes, softboxes, fresnels, butterflies and frames. Arrowhead Cinepoint, North Caloocan.',
      secs=['LIGHTING', 'LIGHT SHAPING'], also=['stands-and-grip', 'power'],
      lead='LED fixtures from small on-camera lights to 1200W-class heads, plus the softboxes, fresnels, flags and butterfly frames to shape them. One list, one pickup.',
      pts=[('Fixtures',
            'Most of our lights are Nanlux and Nanlite, from the 1200B and 1200C down to the 60B. Bi-color (B) and full-color (C) versions are listed separately, so you can choose daylight-to-tungsten white light or full color. PavoTube tubes cover practical and accent work.'),
           ('Shaping and control',
            'Softboxes, domes, fresnels, spotlight projectors, reflectors and floppies are listed alongside the lights. Larger frames run from 8x8 up to 20x20 butterflies.'),
           ('Power',
            'Large LED heads need a lot of power. Silent inverter generators in 4KVA and 12KVA, V-mount batteries and cable are on the <a href="gear.html#c=power">power list</a>. A generator operator is assigned when a generator is on your list.'),
           ('Stands and grip', 'You will need stands, arms and clamps for most of this. See <a href="grip-equipment-rental-philippines.html">grip equipment rental</a>.')],
      faq=[('How much does it cost to rent a light per day?', 'Day rates run from ₱500 for small fixtures to ₱7,000 for the 1200W-class Nanlux and Nanlite heads. Your quote is usually lower with package discounts.'),
           ('Do you provide a gaffer or grips?', 'Our gear goes out with Arrowhead crew. We work out a tentative grip and lighting crew from your list; the final crew is confirmed in your quote.'),
           ('Do you rent generators?', 'Yes. Toyohama silent inverter generators in 4KVA and 12KVA, with cable and a power operator.')]),
 dict(slug='grip-equipment-rental-philippines', h1='Grip equipment rental in the Philippines', mt='Grip equipment rental Philippines · C-stands, Maxi stands, clamps',
      desc='Rent grip equipment in the Philippines: C-stands, Maxi stands, wind-ups, boom arms and clamps from Arrowhead Cinepoint, North Caloocan, Metro Manila.',
      secs=['STANDS AND GRIP', 'CAMERA SUPPORT'], also=['light-shaping', 'lighting'],
      lead='The stands, arms, clamps and camera support that hold a set together. Priced per piece, so you can build exactly the count you need.',
      pts=[('Stands',
            'C-stands and baby C-stands come with a grip head and arm. Wind-up, hi-roller, combo, lowboy and rolling stands cover most lighting and flag positions, and the Maxi stand is for heavy or tall setups.'),
           ('Clamps are listed individually',
            'Matthellini, alligator, super and C-clamps are each their own item, so you only take the ones you will use.'),
           ('Rigging',
            'Boom arms, the Kupo menace arm rig and the polecat help when stands cannot go where the light needs to be.'),
           ('Camera support', 'Tripods, dollies, jibs and shoulder rigs are in the camera support section on the same list.')],
      faq=[('How much does a C-stand cost per day?', 'A C-stand or baby C-stand is listed at ₱400 per day. Clamps are ₱200 per day each. Your quote is usually lower with package discounts.'),
           ('Do you provide grips with the equipment?', 'Our gear goes out with Arrowhead crew. We work out a tentative grip crew from your list; the final crew is confirmed in your quote.'),
           ('Can I rent just a few stands?', 'Yes. Add the pieces you need to your list and send it for a quote.')]),
 dict(slug='gimbal-rental-manila', h1='Gimbal and stabilizer rental in Metro Manila', mt='Gimbal rental Manila · DJI Ronin 2, RS4 Pro, RS3 Pro',
      desc='Rent a DJI Ronin 2, RS4 Pro or RS3 Pro gimbal in Metro Manila, with support rigs and Ronin technicians. Arrowhead Cinepoint, North Caloocan.',
      secs=['GIMBALS AND STABILIZERS'], also=['vehicle-rigs', 'cameras'],
      lead='From the RS3 Pro for lighter cinema builds to the Ronin 2 for heavy cinema cameras, with the ring grips and support arms that make a full day of gimbal work possible.',
      pts=[('Pick by payload',
            'The RS3 Pro and RS4 Pro are 3-axis gimbals rated to 4.5kg. The Ronin 2 handles up to 13.6kg for larger builds.'),
           ('Full kits',
            'The RS4 Pro Full Kit adds a Tilta ring grip and an Easyrig. The RS3 Pro Full Kit adds a ring grip and a Thanos SE support. These shorten the setup for long shooting days.'),
           ('Operators',
            'Gimbal work goes with a technician: Camera and RS3/4 Ronin Technician, or the Ronin R2 Technician and Utility for the Ronin 2. We assign them from your list.')],
      faq=[('How much is a gimbal rental per day?', 'Gimbals are listed from ₱4,000 per day for the RS3 Pro to ₱30,000 for the Ronin 2 Full Kit. Your quote is usually lower with package discounts.'),
           ('Does a gimbal come with an operator?', 'Our gear goes out with Arrowhead crew. A Ronin technician is added when a gimbal is on your list; the final crew is confirmed in your quote.')]),
 dict(slug='video-village-rental-manila', h1='Video village and monitor rental in Metro Manila', mt='Video village rental Manila · playback, client monitors, wireless video',
      desc='Rent video village, client monitors, wireless video transmitters and teleprompters in Metro Manila. Arrowhead Cinepoint, North Caloocan.',
      secs=['VIDEO VILLAGE'], also=['cameras', 'sound-and-communication'],
      lead='Playback systems for the director and client, field monitors, wireless video and a teleprompter. Priced as packages by number of cameras, or by the piece.',
      pts=[('Playback packages',
            'iPad, Seetec and SWIT playback systems are priced by number of cameras, and include the monitors, VTR playback and splitter and wireless transmitters listed on each item.'),
           ('Single monitors',
            'Client, director and floor monitors can be rented one at a time, including the SWIT FM215 HDR and K21-C, Seetec ATEM, and compact Portkeys and Viltrox monitors.'),
           ('Wireless video',
            'Accsoon CineView HDMI and SDI transmitters come with cables, a magic arm and a battery.'),
           ('Operators', 'A video assist operator is assigned when a playback system is on your list, or a patch-only operator for simpler setups.')],
      faq=[('How much does a video village cost per day?', 'Playback packages start at ₱8,000 per day for one camera on the iPad system, and rise with the system and number of cameras. Single monitors start at ₱1,000 per day.'),
           ('Can I rent a teleprompter?', 'Yes. The Desview T12 Teleprompter comes with a tripod and iPad.')]),
 dict(slug='camera-crew-rental-philippines', h1='Camera crew rental in the Philippines', mt='Camera crew rental Philippines · camera techs, grips, DIT',
      desc='Arrowhead crew goes out with the equipment: camera technicians, DIT, grips, lighting techs, video assist and power operators. Day rates for Metro Manila productions.',
      secs=['CREW'], also=[],
      lead='Our equipment goes out with our own people. They know the kit, set it up, and look after it on set.',
      pts=[('How crew gets assigned',
            'You do not pick crew. Build your gear list and we work out a tentative crew from it: a camera technician with a camera package, grips and a head crew with a lighting load, a power operator with a generator, and so on. The final crew is confirmed in your quote.'),
           ('Rates',
            'Crew are listed per person per 14-hour shoot day. Overtime beyond 14 hours is ₱200 per person per hour, billed per started hour. Jobs outside Metro Manila add ₱500 per crew member per day.'),
           ('Equipment only?', 'Ask us on Messenger if you only need equipment. We will tell you what is possible.')],
      faq=[('How much does crew cost per day?', 'Crew run from ₱1,800 to ₱6,000 per person per day depending on the role. The full list is below.'),
           ('What counts as a shoot day?', 'A shoot day is 14 hours, from call time to wrap, including setup and pack-up. Overtime beyond 14 hours is ₱200 per person per hour.'),
           ('Do you work outside Metro Manila?', 'Yes. Jobs outside Metro Manila add ₱500 per crew member per day.')]),
]
SECBYSLUG = {slug(nice(s['title'])): s for s in SECS}
landing_pages = []
for L in LAND:
    cards = []; hasph = 0
    for t in L['secs']:
        sec = next((s for s in SECS if s['title'] == t), None)
        if not sec: continue
        if L['slug'] == 'camera-crew-rental-philippines':
            groups = {}
            for it in sec['items']: groups.setdefault(it['op'] or 'General', []).append(it)
            body = ''.join(f'<h3>{esc(g)}</h3><table class="rt">' + ''.join(f'<tr><td>{esc(i["name"])}</td><td class="n">{esc(rate_text(i))}</td></tr>' for i in its) + '</table>' for g, its in groups.items())
            cards.append(f'<section class="sec2"><h2>Crew day rates</h2><p class="sub">Per person, per 14-hour shoot day. Tentative crew is worked out from your gear list.</p>{body}</section>')
            continue
        g = ''
        for it in sec['items']:
            n = it['name']; s2 = slug(n); ph = PH.get(n)
            im = f'<img src="{esc(ph["t"])}" alt="{esc(n)}" width=256 height=256 loading="lazy" decoding="async">' if ph else ''
            sub = esc(tr90(it['spec'] or it['inc'],110))
            g += f'<a class="card" href="gear/{s2}.html">{cph(n, "", n, len(sec["items"]) < 3)}<b>{esc(n)}</b><small>{sub}</small><span class="pr">{esc(rate_text(it).split(" · ")[0])}</span></a>'
        cards.append(f'<section class="sec2"><h2>{esc(nice(sec["title"]))}</h2><div class="grid">{g}</div></section>')
    pts = ''.join(f'<div><b>{esc(h)}</b><p>{p}</p></div>' for h, p in L['pts'])
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in L['faq'])
    also = ''.join(f'<a class="chip" href="gear.html#c={a}">{esc(nice(a.replace("-", " ")))}</a>' for a in L['also'])
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L['faq']]}
    page = head(L['mt'], L['desc'], L['slug'] + '.html', extra='<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>') + COMMON_CSS + '''<style>
.lh{padding:clamp(26px,5vw,52px) 0 6px}.lh h1{margin:0;font-size:clamp(26px,4.4vw,42px);line-height:1.08;font-weight:600;letter-spacing:-.01em;max-width:22ch;text-wrap:balance}.lh p{color:var(--mute);max-width:640px;margin:12px 0 18px;font-size:clamp(15px,1.7vw,17px)}
.lh .acts{display:flex;flex-wrap:wrap;gap:10px}
.tips{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin-top:28px}.tips div{border-top:2px solid var(--ink);padding-top:10px}.tips b{display:block;margin-bottom:4px}.tips p{margin:0;color:var(--mute);font-size:14.5px}.tips a{color:inherit}
.rt{width:100%;border-collapse:collapse;font-size:14.5px;margin:0 0 14px}.rt td{padding:9px 0;border-bottom:1px solid var(--line)}.rt .n{text-align:right;white-space:nowrap}.sec2 h3{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:22px 0 4px}
.faq2 details{border-bottom:1px solid var(--line);padding:12px 0}.faq2 summary{font-weight:600;cursor:pointer;min-height:24px;list-style:none;display:flex;justify-content:space-between;gap:12px}.faq2 summary::-webkit-details-marker{display:none}.faq2 summary::after{content:'+';font-weight:500;font-size:20px;line-height:1;color:var(--mute);transition:transform .2s cubic-bezier(.2,.8,.2,1)}.faq2 details[open]:not(.shut) summary::after{transform:rotate(225deg)}.faq2 p{margin:8px 0 0;color:var(--mute);max-width:680px}
.chips3{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.chips3 .chip{font-size:13px;padding:7px 12px}
</style></head><body>
<main class="wrap">
<p class="crumb" style="font-size:13px;color:var(--mute);margin:20px 0 0"><a href="./" style="color:var(--mute)">Home</a> › ''' + esc(L['h1']) + '''</p>
<div class="lh"><h1>''' + esc(L['h1']) + '''</h1><p>''' + L['lead'] + '''</p>
<div class="acts"><a class="btn" href="gear.html">Build my list</a><a class="btn ghost" href="%%MSG%%">Ask on Messenger</a></div></div>
<div class="tips">''' + pts + '''</div>
''' + ''.join(cards) + '''
''' + FULLUNIT.replace('%P%', '') + '''<section class="sec2 faq2"><h2>Questions</h2>''' + faq + '''<p style="margin-top:14px">Day rates are per 14-hour shoot day in Philippine Peso. Students get 50% off equipment. See the <a href="terms.html">rental terms</a>.</p></section>
''' + (f'<section class="sec2"><h2>Also on the rate card</h2><div class="chips3">{also}</div></section>' if also else '') + '''
</main>
%%FOOT%%
</body></html>'''
    open(D + 'web/' + L['slug'] + '.html', 'w').write(fill(page, L['mt'], L['desc'], L['slug'] + '.html'))
    landing_pages.append(L['slug'] + '.html')

# ---------- sitemap + robots ----------
today = date.today().isoformat()
urls = ['', 'gear.html', 'terms.html', 'faq.html'] + landing_pages + pages
open(D + 'web/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(D + 'web/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
print('home ok, item pages:', len(pages))
