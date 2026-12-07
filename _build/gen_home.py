"""Builds the promotional pages on top of gen_web.py:
   web/index.html (home), web/gear/<slug>.html (one page per item), web/sitemap.xml, web/robots.txt
   Run after gen_web.py."""
import json, re, html, runpy, os, sys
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
.sec2{margin:46px 0 0}.sec2 h2{font-size:clamp(20px,2.8vw,28px);font-weight:800;margin:0 0 6px;letter-spacing:-.01em}.sec2 .sub{color:var(--mute);margin:0 0 18px;max-width:640px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.card{display:flex;flex-direction:column;gap:8px;border:1px solid var(--line);border-radius:12px;padding:12px;text-decoration:none;color:inherit;background:var(--bg)}
.card:hover{border-color:var(--ink)}.card .ph{aspect-ratio:4/3;background:#fff;border-radius:8px;display:flex;align-items:center;justify-content:center;overflow:hidden}.card .ph img{width:86%;height:86%;object-fit:contain}
.card b{font-size:14.5px;line-height:1.3}.card small{color:var(--mute);font-size:12.5px}.card .pr{font-weight:700;font-size:13.5px;margin-top:auto}
@media(max-width:520px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.card{padding:8px}.card b{font-size:13px}.card small{display:none}.top .links a{font-size:12px;padding:5px 10px;min-height:32px}}
.catg{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:8px}
.cat2{display:grid;grid-template-columns:44px minmax(0,1fr);grid-template-rows:auto auto;column-gap:10px;align-items:center;padding:6px 10px 6px 6px;border:1px solid var(--line);border-radius:10px;text-decoration:none;color:inherit;min-height:56px}.cat2:hover{border-color:var(--ink)}
.cat2 .ci{grid-row:1/3;width:44px;height:44px;background:#fff;border-radius:6px;display:flex;align-items:center;justify-content:center;overflow:hidden}.cat2 .ci img{width:92%;height:92%;object-fit:contain}
.cat2 b{font-size:13px;line-height:1.2;align-self:end}.cat2 small{color:var(--mute);font-size:11.5px;align-self:start}
@media(max-width:520px){.catg{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.cat2 b{font-size:12.5px}}
.foot2{margin-top:56px;padding:26px 0 110px;border-top:1px solid var(--line);color:var(--mute);font-size:13px;display:flex;flex-wrap:wrap;gap:8px 22px}.foot2 a{color:var(--mute)}
</style>'''

# ---------- home page ----------
cats = []
PREF = {'CAMERAS': 'Sony FX6 Full Kit', 'LENSES': 'DZOFilm Arles Prime Set', 'LIGHTING': 'Nanlite 1200C', 'GIMBALS AND STABILIZERS': 'DJI Ronin 2 Full Kit',
        'VEHICLE RIGS': 'MotoCrane Radical Camera Car Package', 'VIDEO VILLAGE': 'SWIT FM215 HDR Quad Monitor', 'STANDS AND GRIP': 'C-stand',
        'POWER': 'Toyohama 12KVA Generator', 'SOUND AND COMMUNICATION': 'Sennheiser MKH 416', 'CAMERA SUPPORT': 'Sachtler Video 20P Tripod',
        'LIGHT SHAPING': 'Nanlite Rapid 90 Parabolic Softbox', 'FOCUS, MATTEBOXES AND FILTERS': 'Tilta Nucleus M II', 'SET UTILITIES': 'Jojen 1200W Water Haze Machine'}
for s in SECS:
    n = PREF.get(s['title'])
    if not n or n not in PH: n = next((i['name'] for i in s['items'] if i['name'] in PH), None)
    img = 'photos/crew-icon.jpg?v=6' if s['title'] == 'CREW' else (PH[n]['t'] if n else '')
    cats.append(f'<a class="cat2" href="gear.html#c={slug(nice(s["title"]))}"><span class="ci">{f"<img src={chr(34)}{esc(img)}{chr(34)} alt={chr(34)}{chr(34)} loading=lazy>" if img else ""}</span><b>{esc(nice(s["title"]))}</b><small>{len(s["items"])} {"item" if len(s["items"]) == 1 else "items"}</small></a>')

FEAT = ['Sony FX6 Full Kit', 'Blackmagic PYXIS 6K Full Kit', 'DZOFilm Arles Prime Set', 'DZOFilm Arcana Anamorphic Set', 'Nanlux 1200B', 'Nanlite 1200C',
        'DJI Ronin 2 Full Kit', 'MotoCrane Radical Camera Car Package']
byname = {i['name']: i for i in ITEMS}
feat = []
for n in FEAT:
    it = byname.get(n)
    if not it: continue
    img = PH.get(n, {}).get('t', '')
    feat.append(f'<a class="card" href="gear/{slug(n)}.html"><span class="ph">{f"<img src={chr(34)}{esc(img)}{chr(34)} alt={chr(34)}{esc(n)}{chr(34)} loading=lazy>" if img else ""}</span><b>{esc(n)}</b><small>{esc(it["spec"] or it["inc"])[:90]}</small><span class="pr">{esc(rate_text(it).split(" · ")[0])}</span></a>')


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
CL_ORDER = ['Pizzabox Productions', 'Arcade', 'FR:GM:NT', 'Artillerie', 'This Side Up', 'Pocket Media Productions', 'TBA Studios', 'Tatler Philippines', 'Alasingko Media', 'Equinox Manila']
CLIENT_LOGOS = ''.join(f'<div><img src="{CL[n]["f"]}" alt="{esc(n)}" title="{esc(n)}" width="{CL[n]["w"]}" height="{CL[n]["h"]}" loading="lazy"></div>' for n in CL_ORDER if n in CL)
HOME = head('Arrowhead Cinepoint · Camera, lighting and grip rental in Metro Manila',
            'Camera, cinema lens, lighting, grip, car rig and crew rental in Metro Manila. Live day rates, paste your gear list, and get a quote on Messenger. North Caloocan.',
            '', extra='<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>') + COMMON_CSS + '''<style>
.hero{background:var(--plate);color:#fff}.hero .wrap{padding-block:clamp(36px,7vw,84px)}
.tag{margin:0 0 14px;color:#bdbdbd;font-weight:700;font-size:12.5px;letter-spacing:.08em;text-transform:uppercase}.brand{display:flex;align-items:center;gap:12px;margin-bottom:clamp(22px,4vw,40px)}.brand img{width:48px;height:auto}.brand span{font-weight:800;font-size:15px;letter-spacing:.02em}
.hero h1{margin:0;font-size:clamp(30px,6vw,60px);line-height:1.04;font-weight:800;letter-spacing:-.02em;max-width:16ch;text-wrap:balance}
.hero p.lead{color:#d6d6d6;font-size:clamp(15px,1.8vw,18px);max-width:620px;margin:16px 0 22px}
.hero .cta{display:flex;flex-wrap:wrap;gap:10px}.hero .btn{background:#fff;color:#1f1f1f;border-color:#fff}.hero .btn.ghost{background:transparent;color:#fff;border-color:#666}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:#333;border-top:1px solid #333}.facts div{background:var(--plate);padding:16px max(4vw,14px)}.facts b{display:block;font-size:22px;font-weight:800}.facts span{color:#bdbdbd;font-size:13px}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}.why div{border:1px solid var(--line);border-radius:12px;padding:16px}.why b{display:block;font-size:15.5px;margin-bottom:4px}.why p{margin:0;color:var(--mute);font-size:14px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;counter-reset:s;list-style:none;padding:0;margin:0}.steps li{counter-increment:s;background:var(--sand);border-radius:12px;padding:16px;font-size:14px}.steps li::before{content:counter(s);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:99px;background:var(--btn);color:var(--btnink);font-weight:800;margin-bottom:8px}.steps b{display:block;font-size:15px;margin-bottom:2px}
.band{background:var(--sand);border-radius:14px;padding:clamp(18px,3vw,30px);display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;align-items:center}.band h2{margin:0 0 6px}.band p{margin:0;color:var(--mute)}.band ul{margin:0;padding-left:18px;font-size:14px}
.wks{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.wk{border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.wkp{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;background:#fff;aspect-ratio:2/1}.wkp a{display:flex;align-items:center;justify-content:center;padding:10px}.wkp img{width:100%;height:100%;object-fit:contain}
.wkb{padding:12px 14px 14px;display:flex;flex-direction:column;gap:2px}.wkb b{font-size:16px}.wkb small{color:var(--mute);font-size:12.5px}
.chips2{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 6px}.chip{font-size:12px;font-weight:600;border:1px solid var(--line);border-radius:99px;padding:3px 9px;text-decoration:none}.chip:hover{border-color:var(--ink)}
.ig{font-size:12.5px;font-weight:700;margin-top:auto;padding-top:4px}
.more{margin-top:14px}
.logos{background:var(--plate);border-radius:14px;padding:clamp(18px,3vw,30px);display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:clamp(18px,3vw,30px) 14px;align-items:center}.logos div{display:flex;align-items:center;justify-content:center;min-height:70px}.logos img{max-width:100%;height:auto}
.tgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}.tgrid div{border-top:2px solid var(--ink);padding-top:10px}.tgrid small{display:block;font-size:11.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin-bottom:4px}.tgrid p{margin:0;font-size:15.5px;font-weight:700;line-height:1.5}
.films{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.films div{background:var(--plate);color:#fff;border-radius:12px;padding:18px 16px}.films b{display:block;font-size:18px;font-weight:800}.films span{color:#bdbdbd;font-size:13.5px}
.lead2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;align-items:start;border:1px solid var(--line);border-radius:14px;padding:clamp(18px,3vw,28px)}.lead2 h2{margin:0 0 6px}.lead2 p{margin:0 0 8px;color:var(--mute)}.lead2 ul{margin:0;padding-left:18px;font-size:14.5px}
</style></head><body>
<header class="hero"><div class="wrap">
<p class="tag">Where every shot hits the mark</p>
<h1>Camera, lighting and grip rental, with the crew to run it.</h1>
<p class="lead">Cinema cameras, lens sets, LED lighting, gimbals, car rigs and video village for films, commercials and music videos across Metro Manila. Based in North Caloocan.</p>
<div class="cta"><a class="btn" href="gear.html">See gear and day rates</a><a class="btn ghost" href="gear.html#paste">Paste your gear list</a><a class="btn ghost" href="%%MSG%%">Message us</a></div>
</div>
<div class="facts"><div><b>132+</b><span>full-unit production bookings in 2026</span></div><div><b>100+</b><span>crew deployed every month</span></div><div><b>20</b><span>shoots a month on average</span></div><div><b>''' + str(n_items) + '''</b><span>items you can rent</span></div></div>
</header>
<main class="wrap">
<section class="sec2"><h2>What we rent</h2><p class="sub">Every rate is live from our rate sheet. Tap a category to see the gear and add it to your list.</p><div class="catg">''' + ''.join(cats) + '''</div></section>
<section class="sec2"><h2>Popular kits</h2><p class="sub">The packages productions book most.</p><div class="grid">''' + ''.join(feat) + '''</div><p class="more"><a class="btn ghost" href="gear.html">Browse all gear</a></p></section>
<section class="sec2"><h2>More than a rental house</h2><p class="sub">Boutique in scale, complete in capability. The value is not only the gear. It is a team that knows how a Philippine shoot actually moves.</p><div class="why">
<div><b>Package</b><p>We build a camera, lens, lighting and grip package that fits your production, with media, monitors, batteries and adapters included.</p></div>
<div><b>People</b><p>Operators, technicians, grips and caretakers go out with the gear. We work out the crew from your list.</p></div>
<div><b>Logistics</b><p>Pull-out, transport, setup and returns are handled, with every item accounted for.</p></div>
<div><b>Flexibility</b><p>From a focused unit to multi-department packages, scaled to your shoot.</p></div>
</div></section>
<section class="sec2 trust"><h2>Productions we work with</h2><div class="logos">''' + CLIENT_LOGOS + '''</div></section>
%%LEAD%%
<section class="sec2"><h2>How booking works</h2><ol class="steps">
<li><b>Build your list</b>Add gear on the rates page, or paste the list you already have. We work out the crew from your gear.</li>
<li><b>Send it to us</b>Submit and send it to our Messenger page. Your list is already typed in.</li>
<li><b>Get your quote</b>We confirm availability and send a packaged quote, rental agreement and billing statement.</li>
<li><b>Shoot</b>Pick up from North Caloocan or ask about delivery. Our operator comes with the gear.</li>
</ol></section>
<section class="sec2 band"><div><h2>For production companies</h2><p>Accounting needs our company documents? We send DTI, BIR 2303 and other papers on request, and issue BIR-registered invoices.</p></div>
<ul><li>Rental agreement and billing statement per job</li><li>Payment by BPI bank transfer</li><li>Multi-day and package rates</li><li><a href="%%MSG%%">Request our company documents</a></li></ul></section>
<section class="sec2 band"><div><h2>Students</h2><p>Students from any school get 50% off equipment rental. Show a valid school ID.</p></div><div><a class="btn" href="terms.html#students">Student rates</a></div></section>
</main>
<footer class="wrap foot2"><span>Arrowhead Cinepoint Audio Visual Rental · Caloocan City, Metro Manila</span><a href="gear.html">Gear &amp; rates</a><a href="terms.html">Rental terms</a><a href="terms.html#privacy">Privacy</a><a href="faq.html">FAQ</a><a href="%%MSG%%">Messenger</a><a href="''' + esc(CONTACT['facebook']) + '''">Facebook</a><a href="https://www.instagram.com/arrowhead.cinepoint/">Instagram</a></footer>
<script>{const h=location.hash;if(/^#(l|list|add|c|q)=/.test(h))location.replace('gear.html'+h)}</script>
</body></html>'''
LEAD_HTML = ('<section class="sec2 lead2"><div><h2>Run by filmmakers</h2><p>Arrowhead is led by cinematographer and filmmaker Adam Dumaguin, '
  'with a team that is on set every week. We prepare each package the way we would want it on our own shoots.</p></div>'
  '<div><p style="font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase">Recognition</p><ul>'
  '<li>Best Cinematographer, Cinemalaya 2026</li><li>Best Screenplay, FAMAS 2025</li><li>Film Ambassador of the Philippines, 2022</li></ul></div></section>\n')
HOME = HOME.replace('%%LEAD%%', LEAD_HTML)
open(D + 'web/index.html', 'w').write(fill(HOME, 'Arrowhead Cinepoint · Camera, lighting and grip rental in Metro Manila',
     'Camera, cinema lens, lighting, grip, car rig and crew rental in Metro Manila. Live day rates, paste your gear list, and get a quote on Messenger. North Caloocan.', ''))

# ---------- one page per item ----------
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
    desc = desc.replace('..', '.')[:300]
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
.top{background:var(--plate);color:#fff}.top .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding-block:14px}.top a.home{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;font-size:14px}.top img{width:34px}.top .links{margin:0}
.crumb{font-size:13px;color:var(--mute);margin:20px 0 0}.crumb a{color:var(--mute)}
.item{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(18px,4vw,44px);margin-top:16px;align-items:start}
.item .pic{background:#fff;border:1px solid var(--line);border-radius:14px;aspect-ratio:1;display:flex;align-items:center;justify-content:center;padding:18px}.item .pic img{width:100%;height:100%;object-fit:contain}
.item h1{margin:0;font-size:clamp(24px,3.6vw,36px);line-height:1.1;font-weight:800}.item .spec{color:var(--mute);margin:8px 0 14px}
.item table{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0 16px}.item th{text-align:left;color:var(--mute);font-weight:600;width:38%;padding:8px 8px 8px 0;vertical-align:top;border-bottom:1px solid var(--line)}.item td{padding:8px 0;border-bottom:1px solid var(--line)}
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
''' + (f'<section class="sec2"><h2>More in {esc(secname)}</h2><div class="grid">{sibh}</div></section>' if sibh else '') + '''
</main>
<footer class="wrap foot2"><span>Arrowhead Cinepoint Audio Visual Rental · Caloocan City, Metro Manila</span><a href="../gear.html">Gear &amp; rates</a><a href="../terms.html">Rental terms</a><a href="../terms.html#privacy">Privacy</a><a href="../faq.html">FAQ</a></footer>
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

# ---------- sitemap + robots ----------
today = date.today().isoformat()
urls = ['', 'gear.html', 'terms.html', 'faq.html'] + pages
open(D + 'web/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(D + 'web/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
print('home ok, item pages:', len(pages))
