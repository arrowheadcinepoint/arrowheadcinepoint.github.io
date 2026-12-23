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
.card:hover{border-color:var(--ink)}@media(hover:hover){.card,.cat2{transition:transform .2s,box-shadow .2s,border-color .15s}.card:hover,.cat2:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(0,0,0,.09)}}.card .ph{aspect-ratio:4/3;background:#fff;border-radius:8px;display:flex;align-items:center;justify-content:center;overflow:hidden}.card .ph img{width:86%;height:86%;object-fit:contain}
.card b{font-size:14.5px;line-height:1.3}.card small{color:var(--mute);font-size:12.5px}.card .pr{font-weight:600;font-size:13.5px;margin-top:auto}
@media(max-width:520px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.card{padding:8px}.card b{font-size:13px}.card small{display:none}.top .links a{font-size:12px;padding:5px 10px;min-height:32px}}
.catg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}@media(max-width:900px) and (min-width:521px){.catg{grid-template-columns:repeat(3,minmax(0,1fr))}}
.cat2{display:grid;grid-template-columns:44px minmax(0,1fr);grid-template-rows:auto auto;column-gap:10px;align-items:center;padding:6px 10px 6px 6px;border:1px solid var(--line);border-radius:10px;text-decoration:none;color:inherit;min-height:56px}.cat2:hover{border-color:var(--ink)}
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


cats = []
PREF = {'CAMERAS': 'Sony FX6 Full Kit', 'LENSES': 'DZOFilm Arles Prime Set', 'LIGHTING': 'Nanlite 1200C', 'GIMBALS AND STABILIZERS': 'DJI Ronin 2 Full Kit',
        'VEHICLE RIGS': 'MotoCrane Radical Camera Car Package', 'VIDEO VILLAGE': 'SWIT FM215 HDR Quad Monitor', 'STANDS AND GRIP': 'C-stand',
        'POWER': 'Toyohama 12KVA Generator', 'SOUND AND COMMUNICATION': 'Sennheiser MKH 416', 'CAMERA SUPPORT': 'Sachtler Video 20P Tripod',
        'LIGHT SHAPING': 'Nanlite Rapid 90 Parabolic Softbox', 'FOCUS, MATTEBOXES AND FILTERS': 'Tilta Nucleus M II', 'SET UTILITIES': 'Jojen 1200W Water Haze Machine'}
for s in SECS:
    n = PREF.get(s['title'])
    if not n or n not in PH: n = next((i['name'] for i in s['items'] if i['name'] in PH), None)
    img = 'photos/crew-icon.jpg?v=6' if s['title'] == 'CREW' else (PH[n]['t'] if n else '')
    cats.append(f'<a class="cat2" href="gear.html#c={slug(nice(s["title"]))}"><span class="ci">{f"<img src={chr(34)}{esc(thumb(img, 128))}{chr(34)} alt={chr(34)}{chr(34)} width=40 height=40 loading=lazy decoding=async>" if img else ""}</span><b>{esc(nice(s["title"]))}</b><small>{len(s["items"])} {"item" if len(s["items"]) == 1 else "items"}</small></a>')


FEAT = ['Sony FX6 Full Kit', 'Blackmagic PYXIS 6K Full Kit', 'DZOFilm Arles Prime Set', 'DZOFilm Arcana Anamorphic Set', 'Nanlux 1200B', 'Nanlite 1200C',
        'DJI Ronin 2 Full Kit', 'MotoCrane Radical Camera Car Package']
byname = {i['name']: i for i in ITEMS}
def tr90(t,n=84):
    t=t or ''
    if len(t)<=n: return t
    c=t[:n].rsplit(' ',1)[0].rstrip(' ,;:-')
    return c+'…'
feat = []
for n in FEAT:
    it = byname.get(n)
    if not it: continue
    img = PH.get(n, {}).get('t', '')
    feat.append(f'<a class="card" href="gear/{slug(n)}.html"><span class="ph">{f"<img src={chr(34)}{esc(thumb(img, 560))}{chr(34)} alt={chr(34)}{esc(n)}{chr(34)} loading=lazy decoding=async>" if img else ""}</span><b>{esc(n)}</b><small>{esc(tr90(it["spec"] or it["inc"]))}</small><span class="pr">{esc(rate_text(it).split(" · ")[0])}</span></a>')


# ---------- recent work (from the Instagram DP spotlight posts) ----------
IG = 'https://www.instagram.com/arrowhead.cinepoint/'
WORK = [
  ('New Moon', 'Pizzabox Production', 'Daniel Roxas', 'John Lexter Laguinday', ['Blackmagic PYXIS 6K Full Kit', 'DZOFilm Arles Prime Set'], 'DUsvBkvksFO'),
  ('Luzviminda', 'ALAMAT · FRGMNT Manila', '', 'Ian Guevara', ['Blackmagic PYXIS 6K Full Kit', 'Canon New FD Prime Set'], 'DUQMk0fEmdc'),
  ('Masasanay Din', 'JRLDM · FRGMNT Manila', '', 'Ardan Arcega', ['Blackmagic PYXIS 6K Full Kit', 'Canon FD SSC Legacy Prime Set'], 'DUVSt4eklY4'),
  ('Project Run', 'Sunnies Flask · Manilaman', 'Gio Puyat', 'Ardan Arcega', ['Movmax "Dana" Dolly', 'Hi-roller Stand'], 'DOnArw8kw4L'),
  ('Ano Ba Talaga Tayo', 'The Juans · Seamless Creatives', 'John Manalo', 'Ardan Arcega', ['Blackmagic PYXIS 6K Full Kit', 'Canon FD SSC Legacy Prime Set'], 'DOaFQ9ekrgW'),
  ('Numbers', 'KZ Tandingan · MAW Studio', 'Jaydee Alberto', 'John Lexter Laguinday', ['Sony FX6 Full Kit', 'NISI Athena Prime Set'], 'DOVMYqikjKR'),
  ('Dilaw', 'Maki ft. Maloi · MAW Studio', 'Jaydee Alberto', 'John Lexter Laguinday', ['Sony FX6 Full Kit', 'Sigma Art Prime Set'], 'DOInjsnknu7'),
]
work = []
for title, who, director, dp, gear, pid in WORK:
    pics = ''.join(f'<a href="gear/{slug(g)}.html" title="{esc(g)}"><img src="{esc(PH[g]["t"])}" alt="{esc(g)}" loading="lazy"></a>' for g in gear if g in PH)
    chips = ''.join(f'<a class="chip" href="gear/{slug(g)}.html">{esc(g.replace(" Full Kit", "").replace(" Prime Set", " primes"))}</a>' for g in gear)
    cred = f'DP {esc(dp)}' + (f' · Dir. {esc(director)}' if director else '')
    work.append(f'<article class="wk"><div class="wkp">{pics}</div><div class="wkb"><b>{esc(title)}</b><small>{esc(who)}</small><small>{cred}</small><div class="chips2">{chips}</div><a class="ig" href="https://www.instagram.com/p/{pid}/" rel="noopener">See the frames on Instagram →</a></div></article>')
WORK_HTML = ('<section class="sec2"><h2>Shot on Arrowhead gear</h2><p class="sub">Recent music videos and commercials, and the kits that shot them. '
             'DPs like Ardan Arcega, John Lexter Laguinday and Ian Guevara rent with us.</p><div class="wks">' + ''.join(work) +
             f'</div><p class="more"><a class="btn ghost" href="{IG}" rel="noopener">More on our Instagram</a></p></section>')

n_items = len([i for i in ITEMS if i['kind'] != 'crew'])
n_crew = len([i for i in ITEMS if i['kind'] == 'crew'])
LD = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Arrowhead Cinepoint Audio Visual Rental",
      "description": "Camera, lens, lighting, grip, car rig and crew rental for film, TV commercials and music videos in Metro Manila.",
      "url": SITE, "image": SITE + "og.png", "priceRange": "₱₱",
      "address": {"@type": "PostalAddress", "addressLocality": "Caloocan City", "addressRegion": "Metro Manila", "addressCountry": "PH"},
      "areaServed": "Metro Manila", "sameAs": [CONTACT['facebook']]}
CL = json.load(open(D + 'clients.json'))
CL_ORDER = ['Pizzabox Productions', 'Arcade', 'FR:GM:NT', 'Ilaya Ilaya', 'This Side Up', 'Pocket Media Productions', 'TBA Studios', 'Tatler Philippines', 'Eccholine', 'Equinox Manila']
CLIENT_LOGOS = ''.join(f'<div><img src="{CL[n]["f"]}" alt="{esc(n)}" title="{esc(n)}{", Belgium production company" if n=="Eccholine" else ""}" width="{CL[n]["w"]}" height="{CL[n]["h"]}" loading="lazy"></div>' for n in CL_ORDER if n in CL)
HOME = head('Arrowhead Cinepoint · Camera, lighting and grip rental in Metro Manila',
            'Camera, cinema lens, lighting, grip, car rig and crew rental in Metro Manila. Live day rates, paste your tech req (gear list), and get a quote on Messenger. North Caloocan.',
            '', extra='<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>') + COMMON_CSS + '''<style>
.hero{background:var(--plate);color:#fff}.hero .wrap{padding-block:clamp(36px,7vw,84px)}
.tag{margin:0 0 14px;color:var(--acc);font-weight:600;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase}.brand{display:flex;align-items:center;gap:12px;margin-bottom:clamp(22px,4vw,40px)}.brand img{width:48px;height:auto}.brand span{font-weight:600;font-size:15px;letter-spacing:.02em}
.hero h1{margin:0;font-size:clamp(30px,6vw,60px);line-height:1.06;font-weight:600;letter-spacing:-.02em;max-width:16ch;text-wrap:balance}
.hero p.lead{color:#d6d6d6;font-size:clamp(15px,1.8vw,18px);max-width:620px;margin:16px 0 22px}
.hero .cta{display:flex;flex-wrap:wrap;gap:10px}.trusted{margin:22px 0 0;color:#bdbdbd;font-size:13px;letter-spacing:.01em}.trusted b{color:#e6e6e6;font-weight:600}.hero .btn{background:#fff;color:#1f1f1f;border-color:#fff}.hero .btn.ghost{background:transparent;color:#fff;border-color:#666}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:#333;border-top:1px solid #333}.facts div{background:var(--plate);padding:16px max(4vw,14px)}.facts b{display:block;font-size:22px;font-weight:600}.facts span{color:#bdbdbd;font-size:13px}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}.why div{border:1px solid var(--line);border-radius:12px;padding:16px}.why b{display:block;font-size:15.5px;margin-bottom:4px}.why p{margin:0;color:var(--mute);font-size:14px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;counter-reset:s;list-style:none;padding:0;margin:0}.steps li{counter-increment:s;background:var(--sand);border-radius:12px;padding:16px;font-size:14px}.steps li::before{content:counter(s);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:99px;background:var(--acc);color:#1f1f1f;font-weight:600;margin-bottom:8px}.steps b{display:block;font-size:15px;margin-bottom:2px}
.band{background:var(--sand);border-radius:14px;padding:clamp(18px,3vw,30px);display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;align-items:center}.band h2{margin:0 0 6px}.band p{margin:0;color:var(--mute)}.band ul{margin:0;padding-left:18px;font-size:14px}
.wks{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.wk{border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.wkp{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;background:#fff;aspect-ratio:2/1}.wkp a{display:flex;align-items:center;justify-content:center;padding:10px}.wkp img{width:100%;height:100%;object-fit:contain}
.wkb{padding:12px 14px 14px;display:flex;flex-direction:column;gap:2px}.wkb b{font-size:16px}.wkb small{color:var(--mute);font-size:12.5px}
.chips2{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 6px}.chip{font-size:12px;font-weight:500;border:1px solid var(--line);border-radius:99px;padding:3px 9px;text-decoration:none}.chip:hover{border-color:var(--ink)}
.ig{font-size:12.5px;font-weight:600;margin-top:auto;padding-top:4px}
.more{margin-top:14px}@media(max-width:700px){.pk{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin-right:calc(-1*max(4vw,14px));padding-right:max(4vw,14px);padding-bottom:6px;scrollbar-width:none}.pk::-webkit-scrollbar{display:none}.pk .card{flex:0 0 64%;scroll-snap-align:start}}.fold summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center}.fold summary::-webkit-details-marker{display:none}.fold summary h2{margin:0 0 8px}.fold summary::after{content:'+';font-size:22px;font-weight:500;display:none;padding:0 6px}.fold summary::after{transition:transform .6s cubic-bezier(.34,1.56,.64,1)}.fold[open]:not(.shut) summary::after{transform:rotate(225deg)}@media(max-width:700px){.fold summary::after{display:block}}.qband .qb{display:flex;flex-wrap:wrap;gap:8px}
.logos{background:var(--plate);border-radius:14px;overflow:hidden;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:1px;border:1px solid #2e2e2e;background:#2e2e2e}.logos div{display:flex;align-items:center;justify-content:center;min-height:104px;padding:22px 20px;background:var(--plate);transition:background .2s}.logos div:hover{background:#262626}.logos img{max-width:100%;max-height:44px;width:auto;height:auto;opacity:.8;transition:opacity .2s}.logos div:hover img{opacity:1}.logos div.wide img{max-height:52px}.trust .note{margin:14px 0 0;color:var(--mute);font-size:13.5px}
.tgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}.tgrid div{border-top:2px solid var(--ink);padding-top:10px}.tgrid small{display:block;font-size:11.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin-bottom:4px}.tgrid p{margin:0;font-size:15.5px;font-weight:600;line-height:1.5}
.films{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.films div{background:var(--plate);color:#fff;border-radius:12px;padding:18px 16px}.films b{display:block;font-size:18px;font-weight:600}.films span{color:#bdbdbd;font-size:13.5px}
.lead2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;align-items:start;border:1px solid var(--line);border-radius:14px;padding:clamp(18px,3vw,28px)}.lead2 h2{margin:0 0 6px}.lead2 p{margin:0 0 8px;color:var(--mute)}.lead2 ul{margin:0;padding-left:18px;font-size:14.5px}
.herovid{position:relative;overflow:hidden;background:#1f1f1f;min-height:min(80vh,620px);display:flex;align-items:center}.herovid .wrap{width:100%}@media(max-width:700px){.herovid{min-height:0}}.herovid video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}.herovid:before{content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(15,15,15,.28),rgba(15,15,15,.5))}.herovid .wrap{position:relative;z-index:2}.hero h1,.hero p.lead,.hero p.tag{text-shadow:0 1px 14px rgba(0,0,0,.45)}.hero p.lead{color:#e6e6e6}
@media (prefers-reduced-motion:no-preference){
.hero .tag,.hero h1,.hero p.lead,.hero .cta{animation:heroIn .8s cubic-bezier(.2,.8,.2,1) backwards}
.hero h1{animation-delay:.08s}.hero p.lead{animation-delay:.18s}.hero .cta{animation-delay:.28s}
@keyframes heroIn{from{opacity:0;transform:translateY(20px)}}
.facts>div{animation:heroIn .7s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(.35s + var(--i,0)*70ms)}
.rv.in .grid>*,.rv.in .catg>*,.rv.in .steps>li,.rv.in .why>div,.rv.in .logos>div,.rv.in .tgrid>*{animation:stg .55s cubic-bezier(.2,.8,.2,1) backwards;animation-delay:calc(var(--i,0)*55ms)}
@keyframes stg{from{opacity:0;transform:translateY(14px)}}
:root{interpolate-size:allow-keywords}
}
#reel::-webkit-media-controls,#reel::-webkit-media-controls-start-playback-button,#reel::-webkit-media-controls-overlay-play-button{display:none!important;-webkit-appearance:none}#reel{pointer-events:none}</style></head><body>
<section class="hero" aria-label="Arrowhead Cinepoint"><div class="herovid"><video id="reel" muted loop playsinline preload="none" poster="photos/bumper-poster.jpg" aria-hidden="true" tabindex="-1" data-m="video/arrowhead-bumper-480.mp4" data-d="video/arrowhead-bumper.mp4"></video><div class="wrap">
<p class="tag">Where every shot hits the mark</p>
<h1>Camera, lighting and grip rental. Crew included.</h1>
<p class="lead">For films, commercials and music videos across Metro Manila. Based in Caloocan City, Philippines.</p>
<div class="cta"><a class="btn" href="gear.html#paste">Got a tech req? Get a quote</a><a class="btn ghost" href="gear.html">See gear and day rates</a><a class="btn ghost" href="%%MSG%%">Message us</a></div>
<p class="trusted">Trusted by %%TRUSTED%%</p>
</div></div>
<script>(function(){try{var v=document.getElementById('reel');if(!v)return;var c=navigator.connection||{};
if(matchMedia('(prefers-reduced-motion: reduce)').matches||c.saveData||/(^|-)2g$/.test(c.effectiveType||''))return;
function go(){var s=document.createElement('source');s.src=matchMedia('(max-width:700px)').matches?v.getAttribute('data-m'):v.getAttribute('data-d');s.type='video/mp4';v.appendChild(s);v.load();var p=v.play();if(p&&p.catch)p.catch(function(){})}
function later(){if(window.requestIdleCallback)requestIdleCallback(go,{timeout:3000});else setTimeout(go,1500)}
if(document.readyState==='complete')later();else addEventListener('load',later)}catch(e){}})()</script>
<div class="facts"><div><b>132+</b><span>full-unit production bookings in 2026</span></div><div><b>100+</b><span>crew deployed every month</span></div><div><b>20</b><span>shoots a month on average</span></div><div><b>''' + str(n_items) + '''</b><span>items you can rent</span></div></div>
</section>
<main class="wrap">
<section class="sec2 band hide" id="again"><div><h2>Kumusta</h2><p id="againt"></p></div><div class="qb"><a class="btn" href="gear.html#reorder">Reorder your last list</a></div></section>
<section class="sec2"><h2>What we rent</h2><div class="catg">''' + ''.join(cats) + '''</div></section>
<section class="sec2 band qband"><div><h2>Got a tech req?</h2><p>Paste it, or paste a Google Sheets link from your cinematographer, and we match it to our rate card. A plain gear list works too.</p></div><div class="qb"><a class="btn" href="gear.html#paste">Paste your tech req</a> <a class="btn ghost" href="%%MSG%%">Message us</a></div></section>
<section class="sec2 hide" id="rvh"><h2>Pick up where you left off</h2><div class="grid pk" id="rvhg"></div></section>
<section class="sec2"><h2>Popular kits</h2><div class="grid pk">''' + ''.join(feat) + '''</div><p class="more"><a class="btn ghost" href="gear.html">Browse all gear</a></p></section>
<section class="sec2"><h2>How booking works</h2><ol class="steps">
<li><b>Build your list</b>Add gear, or paste your tech req.</li>
<li><b>Send it to us</b>Send it to our Messenger page.</li>
<li><b>Get your quote</b>We confirm and send your quote.</li>
<li><b>Shoot</b>Pick up or delivery, operator included.</li>
</ol></section>
<section class="sec2 trust" id="productions"><details class="fold" open><summary><h2>Productions we work with</h2></summary><div class="logos">''' + CLIENT_LOGOS + '''</div></details></section>
<section class="sec2"><details class="fold" open><summary><h2>More than a rental house</h2></summary><div class="why">
<div><b>Package</b><p>Built around your shoot, accessories included.</p></div>
<div><b>People</b><p>Operators and crew go out with the gear.</p></div>
<div><b>Logistics</b><p>Pull-out, setup and returns handled.</p></div>
<div><b>Flexibility</b><p>From a small unit to full departments.</p></div>
</div></details></section>
%%LEAD%%
<section class="sec2 band"><div><h2>For production companies</h2><p>Company documents and BIR-registered invoices on request.</p></div>
<ul><li>Rental agreement and billing statement per job</li><li>Payment by BPI bank transfer</li><li>Multi-day and package rates</li><li><a href="%%MSG%%">Request our company documents</a></li></ul></section>
<section class="sec2 band"><div><h2>Students</h2><p>50% off equipment with a valid school ID.</p></div><div><a class="btn" href="terms.html#students">Student rates</a></div></section>
</main>
<style>.foot3{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px;margin-top:34px}.foot3 a{color:var(--mute);padding:9px 0}.foot3+.foot2{margin-top:22px}</style><nav class="foot3 wrap" aria-label="Rental guides"><a href="camera-rental-manila.html">Camera rental</a><a href="cinema-lens-rental-philippines.html">Lens rental</a><a href="lighting-equipment-rental-manila.html">Lighting rental</a><a href="grip-equipment-rental-philippines.html">Grip rental</a><a href="gimbal-rental-manila.html">Gimbal rental</a><a href="video-village-rental-manila.html">Video village</a><a href="camera-crew-rental-philippines.html">Crew</a></nav>
<footer class="wrap foot2"><span>Arrowhead Cinepoint Audio Visual Rental · Caloocan City, Metro Manila</span><a href="gear.html">Gear &amp; rates</a><a href="terms.html">Rental terms</a><a href="terms.html#privacy">Privacy</a><a href="faq.html">FAQ</a><a href="%%MSG%%">Messenger</a><a href="''' + esc(CONTACT['facebook']) + '''">Facebook</a><a href="https://www.instagram.com/arrowhead.cinepoint/">Instagram</a><small class="dev2">© 2026 Arrowhead Cinepoint Audio Visual Rental. All rights reserved. Website developed by Adam Dumaguin in New Zealand, 2026</small></footer>
<script>try{if(matchMedia('(max-width:700px)').matches)document.querySelectorAll('details.fold').forEach(d=>d.open=false)}catch(e){}</script>
<script>try{if(location.hash==='#productions'){const d=document.querySelector('#productions details');if(d)d.open=true}}catch(e){}</script>
<script>{const h=location.hash;if(/^#(l|list|add|c|q)=/.test(h))location.replace('gear.html'+h)}</script>
<script>(function(){var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.grid,.catg,.steps,.why,.logos,.tgrid,.facts').forEach(function(c){Array.prototype.forEach.call(c.children,function(k,i){k.style.setProperty('--i',Math.min(i,9))})});
if(rm||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var el=e.target,m=el.dataset.n.match(/^(\\d+)(\\D*)$/);if(!m)return;var to=+m[1],suf=m[2],t0=performance.now(),D=1100;
(function f(t){var p=Math.min(1,(t-t0)/D),v=Math.round(to*(1-Math.pow(1-p,3)));el.textContent=v+suf;if(p<1)requestAnimationFrame(f)})(t0)})},{threshold:.6});
document.querySelectorAll('.facts b').forEach(function(b){b.dataset.n=b.textContent.trim();b.textContent=b.dataset.n.replace(/^\\d+/,'0');io.observe(b)})})()</script>
<script>(function(){try{var g=function(k){try{return JSON.parse(localStorage.getItem(k)||'[]')}catch(e){return[]}},E=function(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')};
var rv=g('ah_rv');if(rv.length){document.getElementById('rvhg').innerHTML=rv.slice(0,4).map(function(x){return '<a class="card" href="gear/'+E(x.s)+'.html"><span class="ph">'+(x.t?'<img src="'+E(x.t)+'" alt="" loading="lazy">':'')+'</span><b>'+E(x.n)+'</b><span class="pr">'+E(x.p)+'</span></a>'}).join('');document.getElementById('rvh').classList.remove('hide')}
var h=g('ah_hist');if(h.length){var r=h[0],n=r.c.reduce(function(a,x){return a+(x[2]||1)},0),d=new Date(r.d).toLocaleDateString('en-PH',{month:'short',day:'numeric'});var fm=g('ah_form'),nm=String((fm&&fm.f_name)||'').trim().split(/\\s+/)[0].slice(0,20);if(nm)document.querySelector('#again h2').textContent='Kumusta, '+nm;document.getElementById('againt').textContent='Welcome back. '+(r.p?r.p+' · ':'')+'Your last list: '+n+(n===1?' item':' items')+', sent '+d+'.';document.getElementById('again').classList.remove('hide')}}catch(e){}})()</script>
</body></html>'''
LEAD_HTML = ('<section class="sec2 lead2"><div><h2>Run by filmmakers</h2><p>Arrowhead is led by cinematographer and filmmaker Adam Dumaguin, '
  'with a team that is on set every week. We prepare each package the way we would want it on our own shoots.</p></div>'
  '<div><p style="font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase">Recognition</p><ul>'
  '<li>Best Cinematographer, Cinemalaya 2026</li><li>Best Screenplay, FAMAS 2025</li><li>Film Ambassador of the Philippines, 2022</li></ul></div></section>\n')
TRUST_N = [n for n in CL_ORDER if n in CL and n not in ('Eccholine', 'Equinox Manila')][:5]
HOME = HOME.replace('%%TRUSTED%%', ' · '.join(f'<b>{esc(n)}</b>' for n in TRUST_N))
try: QUOTES = json.load(open(D + 'testimonials.json'))
except Exception: QUOTES = []
if QUOTES:
    qh = ''.join(f'<figure class="tq"><blockquote>{esc(q["quote"])}</blockquote><figcaption><b>{esc(q["name"])}</b>{(", " + esc(q["role"])) if q.get("role") else ""}</figcaption></figure>' for q in QUOTES[:3])
    HOME = HOME.replace('<section class="sec2"><details class="fold" open><summary><h2>More than a rental house', '<section class="sec2"><h2>What clients say</h2><div class="tqs">' + qh + '</div></section>\n<section class="sec2"><details class="fold" open><summary><h2>More than a rental house', 1)
    HOME = HOME.replace('.more{margin-top:14px}', '.more{margin-top:14px}.tqs{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.tq{margin:0;border:1px solid var(--line);border-top:2px solid var(--acc);border-radius:12px;padding:18px}.tq blockquote{margin:0 0 12px;font-size:16px;line-height:1.5}.tq figcaption{font-size:13px;color:var(--mute)}.tq figcaption b{color:var(--ink)}', 1)
HOME = HOME.replace('%%LEAD%%', LEAD_HTML)
open(D + 'web/index.html', 'w').write(fill(HOME, 'Arrowhead Cinepoint · Camera, lighting and grip rental in Metro Manila',
     'Camera, cinema lens, lighting, grip, car rig and crew rental in Metro Manila. Live day rates, paste your tech req (gear list), and get a quote on Messenger. North Caloocan.', ''))

# ---------- one page per item ----------
SUGP = [('PYXIS|FX6', ['DZOFilm Arles Prime Set', 'Tilta Nucleus M II', 'Tilta Mirage Mattebox Full Kit', '188Wh V-mount Battery', 'Accsoon CineView SDI Transmitter']), ('Prime Set|Zoom Set|Anamorphic Set', ['Tilta Nucleus M II', 'Tilta Mirage Mattebox Full Kit', 'Vaxis Black Mist Set']), ('Mattebox', ['Vaxis Black Mist Set', 'Vaxis Pure Mist Set', 'Neewer 4x5.65 ND Filter Kit']), ('Ronin 2 Full Kit', ['Ronin 2 Stand', 'Accsoon CineView SDI Transmitter']), ('RS4 Pro|RS3 Pro', ['Tilta Nucleus Nano II', 'Accsoon CineView HDMI Transmitter', 'Ronin RS4 / RS3 Stand']), ('Jimmy Jib', ['Sandbag', 'Accsoon CineView SDI Transmitter']), ('Nanlux 1200B|Nanlite 1200C|Nanlite 720|Nanlite 500', ['Hi-roller Stand', 'Nanlite Rapid 90 Parabolic Softbox', 'Nanlite Fresnel', 'Sandbag']), ('Nanlite 300|Nanlite 120|Nanlite 60B', ['C-stand', 'Lantern Softbox', 'Nanlite Fresnel', 'Sandbag']), ('Butterfly|Tubular Frame', ['Hi-roller Stand', 'Sandbag']), ('Playback', ['Foldable VTR Cart', 'Production Cart, Medium (1.5x3ft)']), ('Sennheiser|AT875R', ['Carbon Fiber Boom Pole', 'TASCAM Portacapture X8 Recorder']), ('TASCAM', ['Deity TC-1 Timecode']), ('Generator', ['30m Generator Cable', 'Straight Cable Extension', '15m Extension Reel']), ('Oil Haze', ['Haze Liquid (Oil)']), ('Water Haze', ['Haze Liquid (Water)'])]
def together(n):
    out = []
    for rx, lst in SUGP:
        if re.search(rx, n, re.I):
            for m in lst:
                if m in byname and m != n and m not in out and byname[m]['kind'] != 'crew': out.append(m)
    return out[:4]
def card_h(x):
    nm = x['name']
    im = ('<img src="' + esc('../' + PH[nm]['t']) + '" alt="" loading=lazy>') if nm in PH else ''
    return f'<a class="card" href="{slug(nm)}.html"><span class="ph">{im}</span><b>{esc(nm)}</b><span class="pr">{esc(rate_text(x).split(" · ")[0])}</span></a>'
RV_JS = """<script>(function(){var c=%CUR%;try{var k='ah_rv',l=JSON.parse(localStorage.getItem(k)||'[]').filter(function(x){return x.s!==c.s}),show=l.slice(0,4);l.unshift(c);localStorage.setItem(k,JSON.stringify(l.slice(0,12)));if(!show.length)return;var E=function(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')};document.getElementById('rvg').innerHTML=show.map(function(x){return '<a class="card" href="'+E(x.s)+'.html"><span class="ph">'+(x.t?'<img src="../'+E(x.t)+'" alt="" loading="lazy">':'')+'</span><b>'+E(x.n)+'</b><span class="pr">'+E(x.p)+'</span></a>'}).join('');document.getElementById('rv').classList.remove('hide')}catch(e){}})()</script>"""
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
    secname = nice(it['sec'])
    desc = f"Rent the {n} in Metro Manila from Arrowhead Cinepoint. {rate_text(it)}." + (f" {it['spec']}." if it['spec'] else '') + (f" Includes {it['inc']}." if it['inc'] else '')
    desc = tr90(desc.replace('..', '.'),300)
    ld = {"@context": "https://schema.org", "@type": "Product", "name": n, "description": (it['spec'] or it['inc'] or n),
          "category": secname, "brand": {"@type": "Brand", "name": n.split()[0]},
          "offers": {"@type": "Offer", "priceCurrency": "PHP", "price": low_price(it), "availability": "https://schema.org/InStock",
                     "url": SITE + 'gear/' + s + '.html', "seller": {"@type": "Organization", "name": "Arrowhead Cinepoint Audio Visual Rental"}}}
    if img: ld['image'] = SITE + img.replace('../', '').split('?')[0]
    sib = [x for x in ITEMS if x['sec'] == it['sec'] and x['name'] != n and x['kind'] != 'crew'][:4]
    sibh = ''.join(f'<a class="card" href="{slug(x["name"])}.html"><span class="ph">{("<img src=" + chr(34) + esc("../" + PH[x["name"]]["t"]) + chr(34) + " alt=" + chr(34) + chr(34) + " loading=lazy>") if x["name"] in PH else ""}</span><b>{esc(x["name"])}</b><span class="pr">{esc(rate_text(x).split(" · ")[0])}</span></a>' for x in sib)
    rows = []
    if it['kind'] == 'matrix': rows += [(l, peso(p) + ' per day') for l, p in it['rates']]
    else: rows.append(('Rate', rate_text(it)))
    if it.get('mount'): rows.append(('Mount / type', it['mount']))
    if it.get('qty'): rows.append(('Available', it['qty']))
    if it['inc']: rows.append(("What's included", it['inc']))
    if it['op']: rows.append(('Goes out with', it['op']))
    tbl = ''.join(f'<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>' for a, b in rows)
    page = head(f'{n} rental · Arrowhead Cinepoint', desc, f'gear/{s}.html', depth=1,
                extra='<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>') + COMMON_CSS + '''<style>
.top{background:var(--plate);color:#fff}.top .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding-block:14px}.top a.home{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:600;font-size:14px}.top img{width:34px}.top .links{margin:0}
.crumb{font-size:13px;color:var(--mute);margin:20px 0 0}.crumb a{color:var(--mute)}
.item{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(18px,4vw,44px);margin-top:16px;align-items:start}
.item .pic{background:#fff;border:1px solid var(--line);border-radius:14px;aspect-ratio:1;display:flex;align-items:center;justify-content:center;padding:18px}.item .pic img{width:100%;height:100%;object-fit:contain}
.item h1{margin:0;font-size:clamp(24px,3.6vw,36px);line-height:1.1;font-weight:600}.item .spec{color:var(--mute);margin:8px 0 14px}
.item table{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0 16px}.item th{text-align:left;color:var(--mute);font-weight:500;width:38%;padding:8px 8px 8px 0;vertical-align:top;border-bottom:1px solid var(--line)}.item td{padding:8px 0;border-bottom:1px solid var(--line)}
.item .acts{display:flex;flex-wrap:wrap;gap:10px}.fine{font-size:12.5px;color:var(--mute);margin-top:12px}
@media(max-width:760px){.item{grid-template-columns:1fr}}
</style></head><body>
<main class="wrap">
<p class="crumb"><a href="../">Home</a> › <a href="../gear.html#c=''' + slug(secname) + '''">''' + esc(secname) + '''</a> › ''' + esc(n) + '''</p>
<div class="item"><div class="pic">''' + (f'<img src="{esc(img)}" alt="{esc(n)}">' if img else '') + '''</div>
<div><h1>''' + esc(n) + '''</h1>''' + (f'<p class="spec">{esc(it["spec"])}</p>' if it['spec'] else '') + '''
<table>''' + tbl + '''</table>
<div class="acts"><a class="btn" href="../gear.html#add=''' + hc(n) + '''">Add to my list</a><a class="btn ghost" href="%%MSG%%">Ask on Messenger</a></div>
<p class="fine">Day rate per 14-hour shoot day in Philippine Peso. Package and multi-day discounts apply. Students get 50% off equipment. Product photo for reference.</p></div></div>
''' + (('<section class="sec2"><h2>Rented together</h2><div class="grid">' + ''.join(card_h(byname[m]) for m in together(n)) + '</div></section>') if together(n) else '') + (f'<section class="sec2"><h2>More in {esc(secname)}</h2><div class="grid">{sibh}</div></section>' if sibh else '') + rv_html(n, s, it) + '''
</main>
<style>.foot3{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px;margin-top:34px}.foot3 a{color:var(--mute);padding:9px 0}.foot3+.foot2{margin-top:22px}</style><nav class="foot3 wrap" aria-label="Rental guides"><a href="../camera-rental-manila.html">Camera rental</a><a href="../cinema-lens-rental-philippines.html">Lens rental</a><a href="../lighting-equipment-rental-manila.html">Lighting rental</a><a href="../grip-equipment-rental-philippines.html">Grip rental</a><a href="../gimbal-rental-manila.html">Gimbal rental</a><a href="../video-village-rental-manila.html">Video village</a><a href="../camera-crew-rental-philippines.html">Crew</a></nav>
<footer class="wrap foot2"><span>Arrowhead Cinepoint Audio Visual Rental · Caloocan City, Metro Manila</span><a href="../gear.html">Gear &amp; rates</a><a href="../terms.html">Rental terms</a><a href="../terms.html#privacy">Privacy</a><a href="../faq.html">FAQ</a><small class="dev2">© 2026 Arrowhead Cinepoint Audio Visual Rental. All rights reserved. Website developed by Adam Dumaguin in New Zealand, 2026</small></footer>
</body></html>'''
    _h = fill(page, f'{n} rental · Arrowhead Cinepoint', desc, f'gear/{s}.html')
    _pj = PJ.get(n, {}).get('img', '')
    _src = D + 'web/' + _pj.split('?')[0] if _pj.startswith('photos/') else ''
    if _src and os.path.exists(_src):
        os.makedirs(D + 'web/photos/og', exist_ok=True)
        _r = it['rates'][0][1] if it['kind'] == 'matrix' else it.get('rate', '')
        _rate = (('from ' if it['kind'] == 'matrix' else '') + peso(_r)) if _r else ''
        og_card(n, _rate, 'per 14-hour shoot day', _src, D + f'web/photos/og/{s}.jpg')
        _h = _h.replace(SITE + 'og.png', SITE + f'photos/og/{s}.jpg')
    open(D + f'web/gear/{s}.html', 'w').write(_h)
    pages.append(f'gear/{s}.html')

# ---------- category landing pages (search-friendly, built from the live rate card) ----------
LAND = [
 dict(slug='camera-rental-manila', h1='Cinema camera rental in Metro Manila', mt='Cinema camera rental Manila · Sony FX6, Blackmagic PYXIS 6K',
      desc='Rent a Sony FX6 or Blackmagic PYXIS 6K full kit in Metro Manila. Built-up cinema camera packages with media, monitor and adapters, from Arrowhead Cinepoint in North Caloocan.',
      secs=['CAMERAS'], also=['camera-support', 'gimbals-and-stabilizers', 'power'],
      lead='Two full-frame cinema cameras, each built up and ready to shoot. Both go out as a full kit, so you are not chasing rods, plates, cards and adapters separately.',
      pts=[('Sony FX6: when you need speed',
            'E-mount, full-frame 4K up to 120fps, built-in variable ND and dual base ISO. It suits documentary, commercial and event work where you reframe and relight quickly and cannot stop to swap ND filters.'),
           ('Blackmagic PYXIS 6K: when you are grading',
            'L-mount, full-frame 6K in Blackmagic RAW with 13 stops of dynamic range. It suits shoots where the image will be graded properly and you want RAW to work with.'),
           ('What is in the kit',
            'Both kits come with rods, handles and a V-mount plate, a top monitor, a manual follow focus, and EF, PL and FD adapters, so most of our lens sets mount without extra hunting. The FX6 kit carries four CFexpress cards with a reader. The PYXIS kit carries two 1TB SSDs.'),
           ('Pair it with the right lens set', 'Our cinema lens sets are in PL, EF and FD mounts. See <a href="cinema-lens-rental-philippines.html">cinema lens rental</a> to match a set to your camera.')],
      faq=[('How much is a cinema camera rental per day?', 'Both the Sony FX6 Full Kit and the Blackmagic PYXIS 6K Full Kit are listed at ₱14,000 per 14-hour shoot day. Your quote is usually lower because package and multi-day discounts are applied.'),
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
      faq=[('How much does a cinema lens set cost per day?', 'Sets are priced per day from the rate card below, from ₱1,500 for a single lens to ₱16,000 for the DZOFilm Arles T1.4 prime set. Your quote is usually lower with package and multi-day discounts.'),
           ('Can I rent lenses without a camera?', 'Yes, you can list only lenses. Our gear goes out with Arrowhead crew, and a caretaker looks after the lenses on set.'),
           ('Do you have anamorphic lenses?', 'Yes. The DZOFilm Arcana Anamorphic Set is 1.5x, with 32, 45 and 75mm lenses at T2.1, in PL mount.')]),
 dict(slug='lighting-equipment-rental-manila', h1='Lighting equipment rental in Metro Manila', mt='Lighting equipment rental Manila · Nanlite, Nanlux, Aputure, Godox',
      desc='Rent film lighting in Metro Manila: Nanlux and Nanlite LED fixtures, PavoTube tubes, softboxes, fresnels, butterflies and frames. Arrowhead Cinepoint, North Caloocan.',
      secs=['LIGHTING', 'LIGHT SHAPING'], also=['stands-and-grip', 'power'],
      lead='LED fixtures from small on-camera lights to 1200W-class heads, plus the softboxes, fresnels, flags and butterfly frames to shape them. One list, one pickup.',
      pts=[('Fixtures',
            'Nanlux and Nanlite do most of the work here, from the 1200B and 1200C down to the 60B. Bi-color (B) and full-color (C) versions are listed separately, so you can choose between daylight and tungsten tones only, or full-color control. PavoTube tubes cover practical and accent work.'),
           ('Shaping and control',
            'Softboxes, domes, fresnels, spotlight projectors, reflectors and floppies are listed alongside the lights. Larger frames run from 8x8 up to 20x20 butterflies.'),
           ('Power',
            'Bigger LED heads draw real power. Silent inverter generators in 4KVA and 12KVA, V-mount batteries and cable are on the <a href="gear.html#c=power">power list</a>. A generator operator is assigned when a generator is on your list.'),
           ('Stands and grip', 'You will need stands, arms and clamps for most of this. See <a href="grip-equipment-rental-philippines.html">grip equipment rental</a>.')],
      faq=[('How much does it cost to rent a light per day?', 'Day rates run from ₱500 for small fixtures to ₱7,000 for the 1200W-class Nanlux and Nanlite heads. Your quote is usually lower with package and multi-day discounts.'),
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
      faq=[('How much does a C-stand cost per day?', 'A C-stand or baby C-stand is listed at ₱400 per day. Clamps are ₱200 per day each. Your quote is usually lower with package and multi-day discounts.'),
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
      faq=[('How much is a gimbal rental per day?', 'Gimbals are listed from ₱4,000 per day for the RS3 Pro to ₱30,000 for the Ronin 2 Full Kit. Your quote is usually lower with package and multi-day discounts.'),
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
            im = f'<img src="{esc(ph["t"])}" alt="{esc(n)}" loading="lazy">' if ph else ''
            sub = esc(tr90(it['spec'] or it['inc'],110))
            g += f'<a class="card" href="gear/{s2}.html"><span class="ph">{im}</span><b>{esc(n)}</b><small>{sub}</small><span class="pr">{esc(rate_text(it).split(" · ")[0])}</span></a>'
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
.faq2 details{border-bottom:1px solid var(--line);padding:12px 0}.faq2 summary{font-weight:600;cursor:pointer;min-height:24px;list-style:none;display:flex;justify-content:space-between;gap:12px}.faq2 summary::-webkit-details-marker{display:none}.faq2 summary::after{content:'+';font-weight:500;font-size:20px;line-height:1;color:var(--mute);transition:transform .6s cubic-bezier(.34,1.56,.64,1)}.faq2 details[open]:not(.shut) summary::after{transform:rotate(225deg)}.faq2 p{margin:8px 0 0;color:var(--mute);max-width:680px}
.chips3{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.chips3 .chip{font-size:13px;padding:7px 12px}
</style></head><body>
<main class="wrap">
<p class="crumb" style="font-size:13px;color:var(--mute);margin:20px 0 0"><a href="./" style="color:var(--mute)">Home</a> › ''' + esc(L['h1']) + '''</p>
<div class="lh"><h1>''' + esc(L['h1']) + '''</h1><p>''' + L['lead'] + '''</p>
<div class="acts"><a class="btn" href="gear.html">Build my list</a><a class="btn ghost" href="%%MSG%%">Ask on Messenger</a></div></div>
<div class="tips">''' + pts + '''</div>
''' + ''.join(cards) + '''
<section class="sec2 faq2"><h2>Questions</h2>''' + faq + '''<p style="margin-top:14px">Day rates are per 14-hour shoot day in Philippine Peso. Students get 50% off equipment. See the <a href="terms.html">rental terms</a>.</p></section>
''' + (f'<section class="sec2"><h2>Also on the rate card</h2><div class="chips3">{also}</div></section>' if also else '') + '''
</main>
<style>.foot3{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px;margin-top:34px}.foot3 a{color:var(--mute);padding:9px 0}.foot3+.foot2{margin-top:22px}</style><nav class="foot3 wrap" aria-label="Rental guides"><a href="camera-rental-manila.html">Camera rental</a><a href="cinema-lens-rental-philippines.html">Lens rental</a><a href="lighting-equipment-rental-manila.html">Lighting rental</a><a href="grip-equipment-rental-philippines.html">Grip rental</a><a href="gimbal-rental-manila.html">Gimbal rental</a><a href="video-village-rental-manila.html">Video village</a><a href="camera-crew-rental-philippines.html">Crew</a></nav>
<footer class="wrap foot2"><span>Arrowhead Cinepoint Audio Visual Rental · Caloocan City, Metro Manila</span><a href="gear.html">Gear &amp; rates</a><a href="terms.html">Rental terms</a><a href="terms.html#privacy">Privacy</a><a href="faq.html">FAQ</a><small class="dev2">© 2026 Arrowhead Cinepoint Audio Visual Rental. All rights reserved. Website developed by Adam Dumaguin in New Zealand, 2026</small></footer>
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
