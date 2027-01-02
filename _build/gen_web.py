import json, base64, io, os, re, html
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image

D = os.environ.get('AH_DIR') or (os.path.dirname(os.path.abspath(__file__)) + '/')
SITE = 'https://arrowheadcinepoint.com/'
FEED_ID = '1HCFDMZSZoKRnO9D4_hnoIUbN78VPEn457L9GnopXOQg'
CONTACT = {
    'messenger': 'https://m.me/61586393670468',
    'facebook': 'https://www.facebook.com/profile.php?id=61586393670468',
    'viber': '639166876334',
    'whatsapp': '639166876334',
    'phone': '',
    'requests': 'https://script.google.com/macros/s/AKfycbz02CF4mzaCjq5YYafnh1pD4M2FlVCrjYaDhUkFrH9SFzNSe1pbkg4mlrlos_muUebJjg/exec',   # Apps Script web app URL for the Requests sheet
}

def sized(u, w):
    if u.startswith('photos/'): return u + '?v=6'
    if 'cdn.shopify.com' in u or '/cdn/shop/' in u: return u + '?width=' + str(w)
    if 'scene7.com' in u: return u + '?wid=' + str(w)
    return u

def webp_pair(u, big=False):
    """Small square WebP copies (256 and 512 px) of a local gear photo, with empty white margin trimmed so the
    product fills the frame. Made once into photos/w256 and photos/w512; falls back to the original JPG."""
    if not u.startswith('photos/') or not u.lower().endswith(('.jpg', '.jpeg')): return None
    root = os.path.dirname(D.rstrip('/')); orig = os.path.join(root, u); name = os.path.splitext(os.path.basename(u))[0] + '.webp'
    outs = {w: os.path.join(root, 'photos', 'w%d' % w, name) for w in ((900,) if big else (256, 512))}   # 900: home page tiles only
    try:
        if not os.path.exists(orig): return None
        if any((not os.path.exists(o)) or os.path.getmtime(o) < os.path.getmtime(orig) for o in outs.values()):
            im = Image.open(orig).convert('RGB'); bw = im.getpixel((0, 0))
            if min(bw) >= 235:      # plain white backdrop: trim it, then pad to a square with an 8% margin
                from PIL import ImageChops
                diff = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).convert('L').point(lambda v: 255 if v > 14 else 0)
                bb = diff.getbbox()
                if bb: im = im.crop(bb)
                side = int(max(im.size) * 1.16)
                sq = Image.new('RGB', (side, side), (255, 255, 255)); sq.paste(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2)); im = sq
            else:                   # photo has its own background: keep it whole, just make it square
                side = max(im.size); sq = Image.new('RGB', (side, side), bw); sq.paste(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2)); im = sq
            for w, o in outs.items():
                os.makedirs(os.path.dirname(o), exist_ok=True)
                w = min(w, im.size[0]) if big else w   # never enlarge the original
                im.resize((w, w), Image.LANCZOS).save(o, 'WEBP', quality=84 if big else 72, method=6)
    except Exception: return None
    if big:
        try: return 'photos/w900/' + name, Image.open(outs[900]).size[0]
        except Exception: return None
    return 'photos/w256/' + name, 'photos/w512/' + name

PH = {}
for k, v in json.load(open(D + 'photos.json')).items():
    if not v.get('img'): continue
    PH[k] = {'t': sized(v['img'], 240), 'f': sized(v['img'], 1000)}
    wp = webp_pair(v['img'])
    if wp: PH[k]['t'] = wp[0] + '?v=7'; PH[k]['t2'] = wp[1] + '?v=7'
ROWS = json.load(open(D + 'feed.json'))
_n = datetime.now(ZoneInfo('Asia/Manila'))
UPDATED = f'{_n.day} {_n:%B %Y}'

im = Image.open(D + 'logo.png'); im.thumbnail((180, 180))
buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
LOGO = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

HEAD = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="object-src 'none'; base-uri 'self'; form-action 'self'">
<title>%%TITLE%%</title>
<meta name="description" content="%%DESC%%">
<link rel="canonical" href="%%CANON%%">
<meta property="og:type" content="website"><meta property="og:url" content="%%CANON%%">
<meta property="og:title" content="%%TITLE%%">
<meta property="og:description" content="%%DESC%%">
<meta property="og:image" content="%%SITE%%og-pick-gear-online.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%%SITE%%og-pick-gear-online.png">
<link rel="icon" type="image/png" href="favicon.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#0d0d0c">
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "8709c9610224441c908a0f5c5b42455d"}'></script>
<link rel="preload" href="%%FONTP%%fonts/nunito-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:"Nunito Sans";font-style:normal;font-weight:200 1000;font-display:swap;src:url(%%FONTP%%fonts/nunito-sans-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Nunito Fallback";src:local(Arial),local("Liberation Sans"),local(Helvetica);size-adjust:99%;ascent-override:102%;descent-override:35.7%;line-gap-override:0%}
@font-face{font-family:"Nunito Sans";font-style:normal;font-weight:200 1000;font-display:swap;src:url(%%FONTP%%fonts/nunito-sans-peso.woff2) format("woff2");unicode-range:U+20B1}
:root{color-scheme:light;--bg:light-dark(#fff,#141414);--ink:light-dark(#1f1f1f,#eeeeee);--mute:light-dark(#595959,#a8a8a8);--line:light-dark(#e6e6e6,#2c2c2c);--sand:light-dark(#f6f6f4,#1d1d1d);--pkg:light-dark(#faf8f4,#1f1e1c);--head:light-dark(#efefef,#222);--plate:#1f1f1f;--btn:light-dark(#1f1f1f,#eeeeee);--acc:#c9a45c;--btnink:light-dark(#ffffff,#111111)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 "Avenir Next",Avenir,"Nunito Sans","Nunito Fallback","Helvetica Neue",Arial,sans-serif;overflow-x:clip}
.wrap{max-width:1120px;margin:0 auto;padding:0 max(4vw,14px)}
html{scroll-padding-top:130px;scroll-behavior:smooth}
a{color:inherit}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
.plate{background:var(--plate);color:#fff}
.hd{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;column-gap:clamp(16px,3vw,32px);padding-block:clamp(24px,4vw,40px)}
.plate img{width:clamp(56px,9vw,96px);height:auto}
::selection{background:rgba(201,164,92,.35)}
.plate h1{margin:0;font-size:clamp(22px,4vw,40px);line-height:1.1;font-weight:600;letter-spacing:-.01em;text-wrap:balance}
.plate p{margin:8px 0 0;color:#cfcfcf;font-size:14px}
.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.links a{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:8px 14px;border-radius:99px;font-weight:600;font-size:13.5px;text-decoration:none;border:1px solid #555;color:#fff}
.links a.pri{background:#fff;color:#1f1f1f;border-color:#fff}
@media(hover:hover) and (pointer:fine){.links a:hover{border-color:#fff}}@media(max-width:600px){.hd{align-items:start}.plate img{width:44px;margin-top:4px}.links{gap:6px}.links a{min-height:44px;padding:6px 14px;font-size:12.5px;display:inline-flex;align-items:center}}.links a:focus-visible{outline:2px solid #fff;outline-offset:2px}
footer{margin:44px 0 0;padding:22px 0 110px;border-top:1px solid var(--line);color:var(--mute);font-size:13px}
footer.wrap{padding-top:22px;padding-bottom:110px}

.popr{margin:22px 0 0}.popr h2{font-size:15px;margin:0 0 8px;font-weight:600}.popl{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px;scrollbar-width:none}.popl::-webkit-scrollbar{display:none}
.pc{flex:0 0 150px;scroll-snap-align:start;border:1px solid var(--line);border-radius:12px;padding:10px;display:flex;flex-direction:column;gap:4px}.pci{aspect-ratio:1;background:#fff;border-radius:8px;display:grid;place-items:center;overflow:hidden}.pci img{width:86%;height:86%;object-fit:contain}.pc b{font-size:13px;line-height:1.25}.pc span.pp{font-size:12.5px;color:var(--mute)}.pc .ab{margin-top:4px;width:100%}@media(min-width:700px){.pc{flex-basis:176px}}
.fth{display:inline-flex}.fth:empty{display:none}.fth img{width:28px;height:28px;border-radius:50%;object-fit:contain;background:#fff;border:2px solid var(--btn);margin-left:-9px;box-sizing:content-box}.fth img:first-child{margin-left:0}
.stk{display:flex;width:fit-content;align-items:center;gap:6px;font-size:12px;font-weight:600;color:#2f7d4f;margin-top:3px}.stk i{width:7px;height:7px;border-radius:50%;background:#34a265;box-shadow:0 0 0 3px rgba(52,162,101,.18)}
body.compact .stk{display:none}
.plate .hd>img{display:none}.plate .hd{grid-template-columns:minmax(0,1fr)}

/* ---------- motion ---------- */
@media (prefers-reduced-motion:no-preference){
@view-transition{navigation:auto}
.ah{view-transition-name:ah}
::view-transition-old(root){animation:vtOut .14s ease-out both}
::view-transition-new(root){animation:vtIn .22s ease-out both}
@keyframes vtOut{to{opacity:0}}
@keyframes vtIn{from{opacity:0;transform:translateY(8px)}}
html{scroll-behavior:smooth}
dialog[open]{animation:dlgIn .22s cubic-bezier(.2,.8,.2,1)}
dialog[open]::backdrop{animation:bdIn .22s ease-out}
dialog.closing{animation:dlgOut .16s ease-out forwards}
dialog.closing::backdrop{animation:bdOut .16s ease-out forwards}
@keyframes dlgIn{from{opacity:0;transform:translateY(10px) scale(.97)}}
@keyframes dlgOut{to{opacity:0;transform:translateY(8px) scale(.98)}}
@keyframes bdIn{from{opacity:0}}@keyframes bdOut{to{opacity:0}}
@media(max-width:640px){@keyframes dlgIn{from{opacity:.4;transform:translateY(60px)}}@keyframes dlgOut{to{opacity:0;transform:translateY(60px)}}}
.btn,.tb,.ab,.stp button,.cgrid button,.chips button,.fab,.cat2,.card,.chip{transition:transform .12s ease,border-color .15s,background-color .15s,box-shadow .2s}
.btn:active,.tb:active,.ab:active,.stp button:active,.cgrid button:active,.chips button:active,.fab:active,.cat2:active,.card:active{transform:scale(.96)}
@media(hover:hover) and (pointer:fine){.card:hover,.cat2:hover,.cgrid button:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.08)}.card:hover,.cat2:hover,.cgrid button:hover{border-color:var(--acc)}.btn:hover{border-color:var(--ink)}.btn:not(.ghost):hover{opacity:.86}.btn.ghost:hover{background:var(--sand)}.t tr.i:hover td{background:var(--sand)}body.tiles .t tr.i:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.1)}}.btn:focus-visible,.card:focus-visible,.cat2:focus-visible{outline:2px solid var(--acc);outline-offset:2px}.btn:active,.cat2:active,.card:active{transform:scale(.97)}
.stp.pop{animation:pop .22s cubic-bezier(.2,.8,.2,1)}
@keyframes pop{from{transform:scale(.88);opacity:.5}}
#fabn.bump{animation:bump .25s cubic-bezier(.2,.8,.2,1)}
@keyframes bump{40%{transform:scale(1.15)}}
@keyframes rowIn{from{opacity:0}}
#cs1.fw,#cs2.fw{animation:stFw .34s cubic-bezier(.2,.8,.2,1)}#cs1.bk,#cs2.bk{animation:stBk .34s cubic-bezier(.2,.8,.2,1)}
@keyframes stFw{from{opacity:0;transform:translateX(40px)}}@keyframes stBk{from{opacity:0;transform:translateX(-40px)}}
#cbar:not([hidden]){animation:barUp .3s cubic-bezier(.2,.8,.2,1)}@keyframes barUp{from{opacity:0;transform:translateY(14px)}}
#cart.cin .cl li.ci{animation:rowIn .2s ease-out backwards}
.cl li.ci{transition:height .24s cubic-bezier(.4,0,.2,1),opacity .2s}.cl li.ci.gone{height:0!important;opacity:0;border-bottom-width:0}
@media(hover:hover) and (pointer:fine){body.tiles .t.std tr.i{transition:transform .2s,box-shadow .2s,border-color .15s}body.tiles .t.std tr.i:hover{transform:translateY(-3px);box-shadow:0 8px 22px rgba(0,0,0,.09);border-color:var(--ink)}body.tiles .t.std tr.i:hover td{background:transparent}}
.chips button{transition:background-color .2s,color .2s,border-color .2s,transform .12s}
.rv{opacity:0;transform:translateY(8px);transition:opacity .3s ease,transform .3s cubic-bezier(.23,1,.32,1)}.rv.in{opacity:1;transform:none}
.fi{opacity:0;transition:opacity .3s ease}.fi.ld{opacity:1}
#toast:not(.hide){animation:toastIn .24s cubic-bezier(.2,.8,.2,1)}
@keyframes toastIn{from{opacity:0;transform:translate(-50%,12px)}}
.sendst:not(:empty){animation:toastIn2 .22s ease-out}@keyframes toastIn2{from{opacity:0;transform:translateY(-4px)}}
.optg .btn.done{animation:pop .22s ease-out}
}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;padding:10px 16px;border-radius:99px;font:inherit;font-weight:600;font-size:14px;text-decoration:none;border:1px solid var(--btn);background:var(--btn);color:var(--btnink);cursor:pointer}
.btn.ghost{background:transparent;color:var(--ink);border-color:var(--line)}
.btn:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
/* touch: no double-tap delay, no grey tap flash, and a visible pressed state on everything tappable */
a,button,summary,label,input,select,textarea,[role=button]{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.ab:active,.tb:active,.pbt:active,.stp button:active,.drawer a:active,.mbtn:active,.ah a:active,.cgrid button:active,.vw button:active,.linkb:active,.more:active,summary:active{opacity:.62}
.btn:active{opacity:.9}
%%SKIN%%</style>
'''

INDEX = HEAD + '''</head><body>
<a class="skip" href="#list">Skip to the gear list</a>
<header class="plate"><div class="wrap hd"><img src="%%LOGO%%" alt="Arrowhead Cinepoint logo"><div><h1>Gear and day rates</h1><p id="sub">Rent the full unit or just what you need · North Caloocan, Metro Manila</p></div></div></header>

<style>
.guide{margin-top:10px;border:1px solid var(--line);border-radius:12px;padding:0}
.guide summary{list-style:none;cursor:pointer;padding:12px 16px;font-size:14px;font-weight:600;display:flex;justify-content:space-between;align-items:center}.guide summary::-webkit-details-marker{display:none}
.guide summary::after{content:"+";font-size:20px;font-weight:400;color:var(--mute);line-height:1}.guide summary::after{transition:transform .2s cubic-bezier(.2,.8,.2,1)}.guide[open]:not(.shut) summary::after{transform:rotate(225deg)}
.guide ul{margin:0;padding:0 16px 14px;list-style:none;display:grid;gap:12px;font-size:14px}.guide b{font-weight:500}
.notes1{margin:14px 0 16px;font-size:12.5px;color:var(--mute)}.notes1 a{color:inherit;text-underline-offset:2px}.chips2{display:flex;flex-wrap:wrap;gap:6px;margin-top:18px}.chips2 span{font-size:12.5px;color:var(--mute);border:1px solid var(--line);border-radius:99px;padding:5px 12px}
.plate .hd{padding-block:clamp(18px,3vw,28px)}
.how{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:18px 0 0;padding:0;list-style:none;counter-reset:s}
.how li{border:1px solid var(--line);border-radius:8px;padding:12px 14px;font-size:13.5px;counter-increment:s}
.how li::before{content:counter(s);display:inline-grid;place-items:center;width:22px;height:22px;border-radius:99px;background:var(--btn);color:var(--btnink);font-weight:600;font-size:12px;margin-right:8px}
.how b{font-weight:600}
.cats h2{margin:26px 0 10px;font-size:clamp(18px,2.4vw,22px);font-weight:600}
.cgrid[hidden]{display:none}.cgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}@media(max-width:900px) and (min-width:521px){.cgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
.cgrid button{display:grid;grid-template-columns:44px minmax(0,1fr);grid-template-rows:auto auto;column-gap:10px;align-items:center;padding:6px 10px 6px 6px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);font:inherit;text-align:left;cursor:pointer;min-height:56px}
@media(hover:hover) and (pointer:fine){.cgrid button:hover{border-color:var(--ink)}}.cgrid button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.cgrid .ci{grid-row:1/3;width:44px;height:44px;background:#fff;border-radius:6px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.cgrid .ci img{width:92%;height:92%;object-fit:contain}
.cgrid .ci.tx{background:var(--sand);font-size:18px;font-weight:600;color:var(--mute)}
.cgrid b{font-size:13px;font-weight:600;line-height:1.2;align-self:end}.cgrid small{color:var(--mute);font-size:11.5px;align-self:start}
@media(max-width:520px){.cgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.cgrid b{font-size:12.5px}}
</style>
<style>
.bar{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);margin-top:24px}
.bar .wrap{display:flex;gap:10px;align-items:center;padding-block:10px;flex-wrap:wrap}
.bar input{flex:1 1 220px;font:inherit;font-size:16px;padding:10px 12px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);min-height:44px}
.qw{position:relative;flex:1 1 220px;display:flex}.qw input{flex:1;width:100%;padding-right:44px}.qw input::-webkit-search-cancel-button{-webkit-appearance:none;display:none}#qx{position:absolute;right:4px;top:50%;transform:translateY(-50%);width:36px;height:36px;border:0;border-radius:50%;background:var(--line);color:var(--ink);font-size:20px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center}#qx[hidden]{display:none}#qx:active{transform:translateY(-50%) scale(.9)}
.bar input:focus-visible{outline:2px solid var(--ink);outline-offset:1px}
.chips{display:flex;gap:8px;overflow-x:auto;flex:1 1 100%;scrollbar-width:thin;padding-bottom:2px}
.chips button{flex:none;font:inherit;font-size:13px;font-weight:500;color:var(--ink);background:transparent;padding:9px 14px;border:1px solid var(--line);border-radius:99px;white-space:nowrap;cursor:pointer;min-height:44px}
@media(hover:hover) and (pointer:fine){.chips button:hover{border-color:var(--ink)}}
.chips button[aria-pressed=true]{background:var(--btn);color:var(--btnink);border-color:var(--btn)}
#count{font-size:13px;color:var(--mute)}#count:empty{display:none}
.vc{display:none;flex:none;min-width:44px;height:44px;gap:6px;padding:0 10px!important;font:inherit;font-size:12.5px;font-weight:600;align-items:center;justify-content:center;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);cursor:pointer;padding:0}.vc:focus-visible{outline:2px solid var(--ink);outline-offset:2px}.vc svg{display:none}.vc .vl{line-height:1}.vc[data-m=photo] .i-photo,.vc[data-m=compact] .i-compact,.vc[data-m=tiles] .i-tiles{display:block}
.fast{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 16px;margin-top:14px;border:1px solid var(--line);border-radius:10px;padding:14px 16px;font-size:14px}.fast b{font-weight:600}.fast .fx{color:var(--mute)}
/* CONTENT-VISIBILITY START: delete everything from this line to the END line to turn it off; nothing else depends on it */
.sec{content-visibility:auto;contain-intrinsic-size:auto calc(var(--n,6)*68px + 260px)}
/* placeholder heights close to the real ones (measured per view and screen width) so the page does not jump while scrolling */
body.compact .sec{contain-intrinsic-size:auto calc(var(--n,6)*51px + 110px)}body.tiles .sec{contain-intrinsic-size:auto calc(var(--n,6)*70px + 226px)}
@media(max-width:1000px){body.tiles .sec{contain-intrinsic-size:auto calc(var(--n,6)*120px + 188px)}}
@media(max-width:640px){.sec{contain-intrinsic-size:auto calc(var(--n,6)*112px + 370px)}body.compact .sec{contain-intrinsic-size:auto calc(var(--n,6)*92px + 55px)}body.tiles .sec{contain-intrinsic-size:auto calc(var(--n,6)*143px + 157px)}}
/* CONTENT-VISIBILITY END */
@media(max-width:640px){
.plate .hd{padding-block:16px}.plate p{margin-top:8px;font-size:13px}.plate h1{font-size:22px}
.notes1{margin-top:10px}
.guide{margin-top:8px}.guide summary{padding:10px 16px}
.fast{margin-top:12px;padding:10px 12px;font-size:13px;flex-wrap:nowrap;gap:10px}.fast .fx{display:none}.fast .btn{flex:none;min-height:44px;padding:8px 14px}
.bar{margin-top:12px}.bar .wrap{gap:12px 8px;padding-block:6px}.bar .qw{flex:1 1 0;min-width:0}.bar .vw{display:none}.bar .vc{display:inline-flex}
.chips{padding-bottom:0;scrollbar-width:none}.chips::-webkit-scrollbar{display:none}
}
</style>
<section class="wrap" id="tools">
<p class="notes1">Rates updated %%UPDATED%% · ₱ per 14-hour day · <a href="students.html">Students 50% off</a></p>
<details class="guide" aria-label="How to read this list"><summary><span id="ghead">How this works</span></summary><ul id="guide"></ul></details>
<section class="fast" aria-label="Quick start"><div><b>Got a tech req?</b> <span class="fx">Paste it, or a Google Sheets link, and we match it to our gear.</span></div><button type="button" class="btn ghost" id="pasteb2">Paste tech req</button></section>
<section class="fast hide" id="hist" aria-label="Your recent lists"><div><b>Renting again?</b> Start from a list you sent before.</div><div id="histl" class="histl"></div></section>
<div class="cgrid" id="cgrid" hidden></div>
</section>

<div class="shop">
<div class="bar"><div class="wrap"><span class="qw"><input id="q" type="search" placeholder="Search gear" aria-label="Search the rate card" autocomplete="off"><button type="button" id="qx" aria-label="Clear search" hidden>×</button></span><span id="count" aria-live="polite"></span><button type="button" class="vc" id="vcyc" data-m="photo" aria-label="Change view, now List" title="Change view: List, Compact or Tiles"><svg class="i-photo" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg><svg class="i-compact" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 5h16M4 9.5h16M4 14h16M4 18.5h16"/></svg><svg class="i-tiles" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></svg><span class="vl">List</span></button><span class="vw" role="group" aria-label="Choose how the list looks"><button type="button" id="vphoto" aria-pressed="true">List</button><button type="button" id="vcompact" aria-pressed="false">Compact</button><button type="button" id="vtiles" aria-pressed="false">Tiles</button></span><div class="chips" id="chips" role="group" aria-label="Filter by category"></div></div></div>

<style>
.sec h2{margin:34px 0 10px;font-size:clamp(20px,2.6vw,26px);font-weight:600}
.t{width:100%;border-collapse:collapse;font-size:14px;margin-bottom:14px}
.t th{background:var(--head);text-align:left;font-size:12px;font-weight:500;color:var(--mute);padding:8px 10px}
.t td{padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
.t .n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.t td.pr{font-weight:500}
.t td.c1,.t td.c6{color:var(--mute);font-size:13px}

.t tr.g td{padding:16px 10px 6px;border:0;font-size:12px;font-weight:600;color:var(--mute);text-transform:uppercase;letter-spacing:.03em}
.t td.add{width:1%;white-space:nowrap;text-align:right}
.it{display:flex;align-items:flex-start;gap:10px}
.th{width:52px;height:52px;object-fit:contain;background:#fff;border:1px solid var(--line);border-radius:6px;flex:none}
.nm b{display:block;font-weight:500}
.sp{display:block;font-size:12.5px;color:var(--mute);margin-top:1px}
.more{display:inline-block;font-size:11.5px;font-weight:500;color:var(--mute);text-decoration:underline;margin-top:0;background:none;border:0;padding:8px 10px 8px 0;font-family:inherit;cursor:pointer}
.tag{display:inline-block;font-size:10.5px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;background:var(--btn);color:var(--btnink);border-radius:4px;padding:1px 6px;margin-left:6px;vertical-align:2px}
.ab{font:inherit;font-weight:600;font-size:13px;min-height:44px;min-width:64px;padding:6px 14px;border-radius:99px;border:1px solid var(--ink);background:transparent;color:var(--ink);cursor:pointer;white-space:nowrap}
@media(hover:hover) and (pointer:fine){.ab:hover{background:var(--head)}}.ab.on{background:var(--btn);color:var(--btnink);border-color:var(--btn)}
.stp{display:inline-flex;align-items:center;border-radius:99px;background:var(--btn);color:var(--btnink);min-height:44px}.stp button{width:40px;height:44px;border:0;background:none;color:inherit;font:inherit;font-size:18px;font-weight:600;cursor:pointer;border-radius:99px}.stp button:disabled{opacity:.35;cursor:not-allowed}.stp .q{min-width:18px;text-align:center;font-weight:600;font-size:14px;font-variant-numeric:tabular-nums}
.ab:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
tr.has .th,tr.has .nm b{cursor:pointer}
.note{color:var(--mute);font-size:13px;font-style:italic;margin:8px 0 0}
.hide{display:none!important}
#none{padding:30px 0;color:var(--mute)}
@media(max-width:640px){.th{width:44px;height:44px}.stack thead{display:none}.stack tr.i{display:grid;grid-template-columns:1fr auto;padding:10px 0;border-bottom:1px solid var(--line)}.stack tr.i td{display:flow-root;border:0;padding:2px 4px;text-align:start;grid-column:1}.stack tr.i td.c0{grid-column:1/-1}.stack tr.i td.add{grid-column:2;grid-row:2/span 4;align-self:center}.stack tr.i td::before{content:attr(data-l);float:left;width:6.5em;color:var(--mute);font-size:12px;font-weight:500}.stack tr.i td.c0::before,.stack tr.i td.add::before{display:none}.stack tr.i td:empty{display:none}.stack tr.g,.stack tr.g td{display:block}}
</style>
<main class="wrap" id="list"><div id="secs"></div>
<p id="none" class="hide">Nothing matches that search. Try a brand or item type, or <a href="%%MSG%%">message us on Messenger</a> and we will find it for you.</p>

<style>
.contact{margin-top:40px;border:1px solid var(--line);border-radius:10px;padding:20px clamp(16px,3vw,26px)}
.contact h2{margin:0 0 12px;font-size:20px;font-weight:600}.contact p{margin:0 0 12px;color:var(--mute);font-size:14px}
.contact .row{display:flex;flex-wrap:wrap;gap:10px}
</style>
<section class="contact" id="contact"><h2>Talk to us</h2><p>Viber / WhatsApp: 0916 687 6334<br>Based in North Caloocan, at the northern edge of Metro Manila. Pick up from us, or book your own courier.</p><div class="row"><a class="btn" href="%%MSG%%">Message us on Messenger</a>%%XBTNS%%<a class="btn ghost" href="terms.html">Rental terms &amp; student rates</a><a class="btn ghost" href="faq.html">FAQ</a></div></section>
</main>
</div>
%%FOOTG%%

<style>
dialog{border:0;padding:0;border-radius:12px;background:var(--bg);color:var(--ink);box-shadow:0 20px 60px rgba(0,0,0,.35)}dialog::backdrop{background:rgba(0,0,0,.55)}
#pd{width:min(560px,94vw);max-height:92vh}
#pd .pimg{background:#fff;display:flex;align-items:center;justify-content:center;height:min(48vh,380px);padding:16px}#pd .pimg img{width:100%;height:100%;object-fit:contain}
#pd .pb{padding:18px 20px 20px}#pd h3{margin:0 0 4px;font-size:20px;font-weight:600}#pd .pr{font-size:18px;font-weight:600;margin:6px 0 8px}#pd .inc,#pd .spx{color:var(--mute);font-size:14px;margin:0 0 6px}#pd .op{font-size:13px;color:var(--mute);margin:0 0 12px}
#pd .acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}
.x{position:absolute;top:8px;right:8px;width:44px;height:44px;border-radius:99px;border:0;background:rgba(0,0,0,.6);color:#fff;font-size:20px;cursor:pointer}
#pd .note2{font-size:11.5px;color:var(--mute);margin:12px 0 0}
.fab{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:20;display:inline-flex;align-items:center;gap:8px;min-height:52px;padding:12px 20px;border-radius:99px;border:0;background:var(--btn);color:var(--btnink);font:inherit;font-weight:600;font-size:15px;box-shadow:0 8px 24px rgba(0,0,0,.25);cursor:pointer}
.fab{white-space:nowrap}@media(max-width:479px){.fab{left:max(16px,env(safe-area-inset-left));right:max(16px,env(safe-area-inset-right));justify-content:center;padding-inline:16px}.fab .fc{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}@media(max-width:399px){.fth{display:none}}.fab .cnt{display:inline-grid;place-items:center;min-width:24px;height:24px;border-radius:99px;background:var(--btnink);color:var(--btn);font-size:13px;padding:0 6px}
#cart{width:min(620px,96vw);max-height:94vh}
#cart .cb{padding:20px 20px 0;overflow:auto;max-height:94vh}#cs2{padding-bottom:24px}#cs1{padding-bottom:6px}

.chd{display:flex;align-items:center;gap:6px;padding-right:52px;margin:0 0 12px;min-height:40px}.chd h3{flex:1;margin:0!important}.chd h3 span{font-weight:500;color:var(--mute);font-size:16px}
.cback{width:44px;height:44px;border:0;background:none;color:var(--ink);font-size:30px;line-height:1;cursor:pointer;margin-left:-12px;border-radius:99px}
.cedit{border:0;background:none;color:var(--ink);font:inherit;font-size:14px;font-weight:500;cursor:pointer;min-width:44px;min-height:44px;padding:8px 6px}
#cart [hidden]{display:none!important}
.ccard{background:var(--bg);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin-bottom:14px}.ccard .cl{margin:0;border:0}
.cl li.ci{display:block;position:relative;padding:0;overflow:hidden;border-bottom:1px solid var(--line);background:var(--bg)}.cl li.ci:last-child{border-bottom:0}
.cis{display:flex;gap:12px;padding:14px;background:var(--bg);transition:transform .25s cubic-bezier(.2,.8,.2,1);position:relative;z-index:1}
.cth{flex:0 0 84px;height:84px;border-radius:10px;background:#fff;border:1px solid var(--line);display:grid;place-items:center;overflow:hidden}.cth img{width:90%;height:90%;object-fit:contain}.cth:empty::before{content:"";width:34px;height:34px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3l8 4v10l-8 4-8-4V7zM12 11v10M4 7l8 4 8-4'/%3E%3C/svg%3E") center/contain no-repeat}
.cmain{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}.cmain .cn{font-size:14.5px;font-weight:500;line-height:1.3;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.cmain select{align-self:flex-start;max-width:100%;border-radius:99px;background:var(--sand);padding:5px 10px;margin-top:2px}
.cmain .cp{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px}.cmain .cp .rm{padding:2px 0;font-size:12px}
.crow{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:2px}.cpr{font-size:16px;font-weight:700}.cpr small{font-size:11.5px;font-weight:500;color:var(--mute)}
.cmain .qty button{width:32px;height:32px;flex:none}
.cl li.ci .cnote{margin-top:4px}
.cdel{position:absolute;top:0;right:0;bottom:0;width:88px;border:0;background:#c0392b;color:#fff;font:inherit;font-size:15px;font-weight:600;cursor:pointer;z-index:0}
.cl li.ci.sw .cis,.editing .cl li.ci .cis{transform:translateX(-88px)}
.cbar{position:sticky;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 -20px;padding:12px 20px calc(12px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--line);z-index:3}
.cbt{display:flex;flex-direction:column;line-height:1.2}.cbt small{font-size:12px;color:var(--mute)}.cbt b{font-size:20px}.cbt .cbn{font-size:11px}.cbs{display:flex;align-items:center;gap:8px;min-height:44px;font-size:13.5px;font-weight:500;color:var(--ink);cursor:pointer}.cbs input{width:20px;height:20px;flex:none;accent-color:var(--btn)}.crewb .gob{align-items:flex-start;margin-top:8px;padding:10px 0;line-height:1.35}.crewb .gob input{margin-top:1px}.crewb .gon{margin:0 0 4px}
.cbar .btn{min-width:140px;min-height:48px;font-size:16px}.cbar .btn:disabled{opacity:.4;cursor:not-allowed}
#sug{border:0;padding:0;margin:32px 0 14px}#sug h4{font-size:15px;margin:0 0 12px}#sugl{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.sg{border:1px solid var(--line);border-radius:12px;padding:10px;display:flex;flex-direction:column;gap:3px;min-width:0}.sg .sth{aspect-ratio:1;background:#fff;border-radius:8px;display:grid;place-items:center;overflow:hidden;margin-bottom:4px}.sg .sth img{width:88%;height:88%;object-fit:contain}.sg b{font-size:13px;line-height:1.25;font-weight:500;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.sg span{font-size:12.5px;color:var(--mute)}.sg .ab{margin-top:4px;width:100%}
.invf{display:grid;gap:10px;padding:12px;border:1px solid var(--line);border-radius:10px;background:var(--sand)}
@media(max-width:600px){#cart{width:100vw;max-width:100vw;height:100dvh;max-height:100dvh;border-radius:0;margin:0}#cart .cb{height:100dvh;max-height:100dvh;padding:16px 16px 0}.cbar{margin:0 -16px;padding-inline:16px}#cs2{padding-bottom:24px}}
#cart h3{margin:0 0 2px;font-size:20px;font-weight:600}#cart .lead{margin:0 0 14px;color:var(--mute);font-size:13.5px}
.cl{list-style:none;margin:0 0 14px;padding:0;border-top:1px solid var(--line)}
.cl li{display:grid;grid-template-columns:1fr auto auto;gap:6px 10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line)}
.cl .cn{font-weight:500;font-size:14px}.cl .cp{font-size:12.5px;color:var(--mute)}
.qty{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:99px}.qty button{width:36px;height:36px;border:0;background:none;color:var(--ink);font-size:18px;cursor:pointer;border-radius:99px}.qty button:disabled{opacity:.3;cursor:not-allowed}.qty span{min-width:22px;text-align:center;font-weight:500;font-variant-numeric:tabular-nums}
.cnote{grid-column:1/-1;margin-top:-2px}.nadd,.nview{position:relative;border:0;background:none;padding:2px 0;font:inherit;font-size:12.5px;cursor:pointer;text-align:left;color:var(--mute)}.nadd{text-decoration:underline}.nview{color:var(--ink);background:var(--sand);border-radius:6px;padding:5px 8px;width:100%}.nview span{font-weight:600}.cnote textarea{width:100%;font:inherit;font-size:15px;padding:7px 9px;border:1px solid var(--ink);border-radius:6px;background:var(--bg);color:var(--ink);resize:vertical;box-sizing:border-box}.ndone{margin-top:4px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:99px;padding:4px 12px;font:inherit;font-size:12.5px;font-weight:600;cursor:pointer}
.rm{border:0;background:none;color:var(--mute);text-decoration:underline;font:inherit;font-size:12.5px;cursor:pointer;padding:6px}
.cl select{font:inherit;font-size:13px;padding:4px 6px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);margin-top:4px}
.fm{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}.fm label{display:grid;gap:4px;font-size:12.5px;font-weight:500;color:var(--mute)}.fm .full{grid-column:1/-1}
.fm input,.fm textarea,.fm select{font:inherit;font-size:16px;padding:9px 10px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);font-weight:400}
.fm textarea{min-height:64px;resize:vertical}
.sumb{margin:14px 0 6px}.sm{margin:0;padding:10px 12px;background:var(--sand);border-radius:6px;font-size:14px}.sm>div{display:flex;justify-content:space-between;gap:12px;padding:3px 0}.sm dt{flex:1;color:var(--ink)}.sm dd{margin:0;flex:none;white-space:nowrap;font-variant-numeric:tabular-nums}.sm .tt{font-weight:700;border-top:1px solid var(--line);margin-top:5px;padding-top:8px;font-size:15px}.smn{margin:12px 2px 0;font-size:12px;line-height:1.4;color:var(--mute)}
.tot{display:flex;justify-content:space-between;gap:10px;font-weight:600;padding:10px 12px;background:var(--sand);border-radius:6px;font-size:14px}
.tot>span:first-child{flex:1}.tot>span:last-child{flex:none;white-space:nowrap}.tot small{display:block;font-weight:500;color:var(--mute);font-size:12px;margin-top:2px}
.sendrow{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.agree{display:flex;gap:8px;align-items:center;min-height:44px;margin-top:14px;font-size:13.5px;font-weight:500}.agree input{width:20px;height:20px;flex:none;accent-color:var(--btn);margin-top:1px}.agree.need{color:#c0392b}
.submitb{display:block;width:100%;margin-top:14px;min-height:52px;font-size:16px}
.submitb.sent,.submitb.sent:disabled{background:#1e7e34;border-color:#1e7e34;color:#fff;opacity:1;cursor:default;transition:background-color .25s ease-out,border-color .25s ease-out}.sendopts.ok{border-color:#1e7e34;background:#f1f8f2}.sendopts.ok h4{color:#1e7e34;font-size:15px}@media (prefers-reduced-motion:no-preference){.sendopts.ok{animation:sentIn .28s cubic-bezier(.23,1,.32,1)}}@keyframes sentIn{from{opacity:0;transform:translateY(6px)}}
.sendopts{margin-top:12px;border:1px solid var(--line);border-radius:10px;padding:14px}.tsbox{min-height:65px;margin:0 0 10px}.optg .btn.done{background:#1e7e34;border-color:#1e7e34;color:#fff}.optg .btn.fail{border-color:#c0392b;color:#c0392b}.dev{display:inline-block;margin-top:6px;font-size:11.5px;opacity:.75}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#111;padding:10px 14px;border-radius:8px;z-index:9999;font-weight:600}.skip:focus{left:8px}
.sendst{margin:10px 0 0;font-size:13.5px;font-weight:600;min-height:0}.sendst:empty{display:none}.sendst.ok{color:#1e7e34}.sendst.bad{color:#c0392b}
.asg{font-size:11.5px;font-weight:600;color:var(--mute);white-space:nowrap}.crewb{margin:14px 0 4px;border:1px solid var(--line);border-radius:10px;padding:12px 14px}.crewb h4{margin:0 0 8px;font-size:14px;font-weight:600}.crewb h4 small{display:block;font-weight:500;font-size:12px;opacity:.7;margin-top:2px}.seg{display:flex;gap:6px;margin:0 0 8px}.seg label{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;border:1px solid var(--line);border-radius:8px;padding:8px 6px;font-size:13px;font-weight:600;cursor:pointer}.seg label:has(input:checked){border-color:currentColor;background:rgba(0,0,0,.04)}.seg input{margin:0}.crl{margin:0!important}.crl li{grid-template-columns:1fr auto!important}.crl li{padding:7px 0!important}.crl .cq{font-weight:600;font-size:14px;white-space:nowrap}.crl .why{display:block;font-size:12px;opacity:.7;margin-top:2px}.crn{margin:8px 0 0;font-size:12.5px;opacity:.8}
.dr{display:grid;gap:6px}.drl{font-size:12.5px;font-weight:500;color:var(--mute)}.drr{display:grid;grid-template-columns:1fr 1fr 44px;gap:8px;align-items:end}.drr label{min-width:0}.drr input{width:100%;min-width:0}.drr small{font-weight:500;white-space:nowrap;font-size:11px}.drx{height:44px;width:44px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--mute);font-size:18px;cursor:pointer}.drx[hidden]{visibility:hidden;display:block}#dradd{justify-self:start;min-height:44px;font-size:13px}.drn{margin:0;font-size:13px;font-weight:600;color:var(--ink)}.drn:empty{display:none}
.privn{margin:8px 0 0;font-size:12px;color:var(--mute)}.privn a{color:inherit}
#npq{width:min(92vw,400px)}.npq{padding:20px}.npq h3{margin:0 0 8px;font-size:17px;line-height:1.3}.npq p{margin:0 0 16px;font-size:14px;color:var(--mute)}.npqb{display:grid;gap:8px}.npqb .btn{width:100%;justify-content:center}
.sendopts h4{margin:0 0 10px;font-size:14px;font-weight:600}.sendopts.fail{display:flex;flex-direction:column}.sendopts.fail h4{order:0}.sendopts.fail #sendst{order:1;margin:0}.sendopts.fail .optg{order:2;margin-top:12px}.sendopts.fail #sentnote{display:none}
.optg{display:grid;grid-template-columns:1fr 1fr;gap:8px}.optg .btn{width:100%;justify-content:center;text-align:center}.optg #sendm{grid-column:1/-1}.sendopts .lead{margin:10px 0 0!important;font-size:12.5px}
@media(max-width:420px){.optg{grid-template-columns:1fr}}
#toast{position:fixed;left:50%;bottom:88px;transform:translateX(-50%);background:var(--btn);color:var(--btnink);padding:10px 16px;border-radius:8px;font-size:14px;font-weight:500;z-index:40;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.fm h4{margin:34px 0 -2px;font-size:13px;font-weight:600;color:var(--ink)}.fm h4:first-child{margin-top:10px}.fm .chk{display:flex;align-items:center;min-height:44px;gap:8px;font-weight:500;color:var(--ink);font-size:13.5px}.fm .chk input{width:20px;height:20px;accent-color:var(--btn)}
.sug{border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:0 0 14px}.sug h4{margin:0 0 6px;font-size:13px;font-weight:600}.sug .sr{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:5px 0;font-size:13.5px}.sug .sr span small{display:block;color:var(--mute);font-size:12px}
.qbar{display:none}
.qty span,.stp .q{font-variant-numeric:tabular-nums}
.stp button,.qty button{position:relative;touch-action:manipulation;-webkit-touch-action:manipulation;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}
.stp button::after{content:"";position:absolute;inset:-6px -9px}.qty button::after{content:"";position:absolute;inset:-6px}
#utoast{position:fixed;left:50%;bottom:88px;transform:translateX(-50%);display:flex;align-items:center;gap:4px;max-width:calc(100vw - 32px);background:var(--btn);color:var(--btnink);padding:2px 4px 2px 16px;border-radius:8px;font-size:14px;font-weight:500;z-index:41;box-shadow:0 8px 24px rgba(0,0,0,.25)}
#utoast .um{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;padding-block:10px}
#utoast .ub{flex:none;min-width:44px;min-height:44px;padding:0 14px;border:0;background:none;color:inherit;font:inherit;font-weight:700;text-decoration:underline;text-underline-offset:3px;cursor:pointer;border-radius:6px}
#utoast .ub:focus-visible{outline:2px solid currentColor;outline-offset:-2px}
#utoast:not(.hide){animation:toastIn .24s cubic-bezier(.23,1,.32,1)}
@media (prefers-reduced-motion:reduce){#utoast:not(.hide){animation:ufade .12s ease-out!important}@keyframes ufade{from{opacity:0}}}
.tk{display:inline-block;width:12px;height:12px;margin:0 5px -1px 0;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}.tk path{stroke-dasharray:1;stroke-dashoffset:0}
.tkg path{animation:tkd .2s cubic-bezier(.23,1,.32,1) var(--d,0ms) both}@keyframes tkd{from{stroke-dashoffset:1;opacity:0}to{stroke-dashoffset:0;opacity:1}}
@media (prefers-reduced-motion:reduce){.tkg path{animation:tkf .12s ease-out var(--d,0ms) both!important}@keyframes tkf{from{opacity:0}}}
@media(max-width:640px){.qbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:15;background:var(--bg);border-top:1px solid var(--line);padding:6px 6px max(6px,env(safe-area-inset-bottom));gap:2px;overflow-x:auto;scrollbar-width:none}
.qbar button,.qbar a{flex:1 1 auto;min-width:0;min-height:44px;padding:6px 6px;border:0;background:none;color:var(--ink);font:inherit;font-size:12px;font-weight:500;text-decoration:none;display:flex;align-items:center;justify-content:center;border-radius:8px;cursor:pointer}
.qbar .msg{background:var(--btn);color:var(--btnink)}

.fab{bottom:calc(66px + env(safe-area-inset-bottom))!important}.stp button{width:30px}.t td.add{padding-left:4px;padding-right:0}#toast,#utoast{bottom:140px!important}footer{padding-bottom:170px!important}}
.empty{color:var(--mute);font-size:14px;padding:6px 0 14px}
.nadd::after{content:"";position:absolute;inset:-10px -8px}
@media(max-width:359px){.cmain .qty span{min-width:16px}.cth{flex-basis:64px;height:64px}.cis{gap:10px;padding:12px}}
@media(max-width:359px){.drr{grid-template-columns:1fr auto;column-gap:0;align-items:center}.drr .drx{margin-left:8px}.drr .drx[hidden]{display:none}.drr label:first-child{grid-column:1;grid-row:1}.drr label:nth-child(2){grid-column:1;grid-row:2}.drr .drx{grid-column:2;grid-row:1/span 2}}
.tb{font:inherit;font-size:13px;font-weight:500;min-height:44px;padding:8px 12px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);cursor:pointer;white-space:nowrap}.tb[aria-pressed=true]{border-color:var(--ink)}@media(hover:hover) and (pointer:fine){.tb:hover{border-color:var(--ink)}}

.histl{display:flex;flex-wrap:wrap;align-items:center;gap:8px}.hitem{display:inline-flex;align-items:center;gap:2px;max-width:100%;min-width:0}.hitem .ab{flex:0 1 auto;min-width:0;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.hx{flex:none;width:44px;height:44px;border:0;border-radius:99px;background:none;color:var(--mute);font-size:20px;cursor:pointer}@media(hover:hover) and (pointer:fine){.hx:hover{background:var(--head);color:var(--ink)}}.hclr{font-size:12.5px;color:var(--mute)}
.linkb{border:0;background:none;padding:0;font:inherit;color:var(--ink);text-decoration:underline;cursor:pointer}
#paste{width:min(620px,96vw);max-height:94vh}#paste .cb{padding:20px 20px 22px;overflow:auto;max-height:94vh}#paste h3{margin:0 0 2px;font-size:20px;font-weight:600}#paste .lead{margin:0 0 12px;color:var(--mute);font-size:13.5px}
#pastet{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);resize:vertical}
#pres{margin-top:14px}.pr{display:grid;gap:6px;padding:9px 0;border-bottom:1px solid var(--line)}.praw{font-size:12.5px;color:var(--mute)}.prm{display:flex;gap:8px}
.prm input{width:64px;font:inherit;font-size:16px;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink)}.prm select{flex:1;min-width:0;font:inherit;font-size:15px;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink)}
.pr.miss select{border-color:#c0392b;color:#c0392b}.psum{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:baseline;background:var(--sand);border-radius:10px;padding:10px 12px;margin:4px 0 8px;font-size:13px}.psum b{font-size:16px}.psum .pt{margin-left:auto;font-weight:600;font-size:16px;text-align:right}.psum .pt small{display:block;font-weight:500;font-size:11px;color:var(--mute)}#puseall{margin:2px 0 8px;font-size:13.5px}.pwarn{font-size:12.5px;color:#8a5a14;background:#fdf3e1;border-radius:6px;padding:6px 8px}.pr.isfit select{border-color:#2f7d4f;color:#1f5e3a}.pab small{display:block;font-weight:500;font-size:11px;opacity:.7}.praw b{color:var(--ink);font-weight:600}
.pr.isalt select{border-color:#b7791f;color:#8a5a14}.palt{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:12.5px;color:var(--mute)}.palt span{width:100%}.pab{font:inherit;font-size:13px;font-weight:600;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:99px;padding:5px 11px;cursor:pointer}.pab.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.phint{font-size:12.5px;color:var(--mute);margin:6px 0 0}.pst{margin-top:10px;font-size:14px}.pst:empty{display:none}.pst.perr{color:light-dark(#a4332b,#f0a39c);border:1px solid currentColor;border-radius:8px;padding:10px 12px}
.pr2{display:grid;gap:6px;padding:12px 0;border-bottom:1px solid var(--line)}.ptop{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 8px}.pname{font-size:15px;font-weight:600}.ppr{margin-left:auto;font-size:13px;color:var(--mute)}
.bdg{font-size:11.5px;font-weight:600;border:1px solid var(--line);border-radius:99px;padding:2px 9px;white-space:nowrap;color:var(--ink)}.b-exact{background:var(--ink);color:var(--bg);border-color:var(--ink)}.b-close{background:var(--sand)}.b-ask{color:light-dark(#a4332b,#f0a39c);border-color:currentColor}
.b-incl{background:transparent;color:var(--mute);border-style:dashed}.psec{font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--mute);margin:14px 0 0}.pparts{list-style:none;margin:0 0 0 2px;padding:0 0 0 12px;border-left:2px solid var(--line);display:grid;gap:4px}.pparts li{display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;font-size:13px}.pplus{font-size:11px;color:var(--mute);border:1px solid var(--line);border-radius:99px;padding:1px 7px}.pptn{flex:1 1 140px}.plink{background:none;border:0;color:var(--mute);font:inherit;font-size:12.5px;text-decoration:underline;min-height:32px;min-width:44px;cursor:pointer}.k-incl .pname{font-weight:500;color:var(--mute)}.pwhy{font-size:12.5px;color:var(--mute)}.pr2 .pwarn{font-size:12.5px;color:light-dark(#8a5a14,#e0b66a)}
.pact{display:flex;flex-wrap:wrap;align-items:center;gap:8px}.pq{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--mute)}.pq input{width:64px;min-height:44px;font:inherit;font-size:16px;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
.pbt{font:inherit;font-size:13.5px;font-weight:600;min-height:44px;padding:8px 14px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);cursor:pointer}.pbt:focus-visible,.pab:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.ppanel{display:grid;gap:8px;padding:10px;background:var(--sand);border-radius:10px}.psl{display:grid;gap:4px;font-size:12.5px;color:var(--mute)}.psl input{font:inherit;font-size:16px;min-height:44px;padding:6px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
.psr{display:flex;flex-wrap:wrap;gap:6px}.pnone{font-size:12.5px;color:var(--mute)}.pr2 .pab,.ppanel .pab{min-height:40px}.pab small{margin-left:6px;font-weight:500;color:var(--mute)}
.pgrp{margin-top:12px;border:1px solid var(--line);border-radius:10px;padding:0 12px}.pgrp summary{min-height:44px;display:flex;align-items:center;font-weight:600;font-size:14px;cursor:pointer}.psk{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:8px 0;border-top:1px solid var(--line);font-size:14px}.psk small{display:block;color:var(--mute);font-size:12px}
.pread{margin:8px 0;font-size:13px}.pread summary{min-height:44px;display:flex;align-items:center;cursor:pointer;font-weight:600}.pread pre{white-space:pre-wrap;word-break:break-word;max-height:180px;overflow:auto;background:var(--sand);padding:10px;border-radius:8px;font:12.5px/1.4 ui-monospace,monospace}
.chxl{list-style:none;margin:8px 0 0;padding:0}.chxl li{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:6px 0;border-top:1px solid var(--line);font-size:13.5px}.chxl li:first-child{border-top:0}.chxl small{display:block;color:var(--mute);font-size:12px}.chxx{flex:none;width:44px;height:44px;border:0;background:none;font-size:22px;line-height:1;color:var(--mute);cursor:pointer}.sm .xc dt{font-size:12.5px;color:var(--mute)}.chkb{border-color:var(--ink);background:var(--sand)}.chkb .sr{flex-wrap:wrap}.chkb .sr span{flex:1 1 220px}.ab.ghost2{border-color:var(--line);font-weight:500}
.vw{display:inline-flex;border:1px solid var(--line);border-radius:6px;overflow:hidden}.vw button{font:inherit;font-size:13px;font-weight:500;min-height:44px;padding:8px 12px;border:0;background:var(--bg);color:var(--ink);cursor:pointer;white-space:nowrap}.vw button+button{border-left:1px solid var(--line)}.vw button[aria-pressed=true]{background:var(--ink);color:var(--bg)}.vw button:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}
body.tiles .t.std{display:block}body.tiles .t.std thead{display:none}
body.tiles .t.std tbody{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px;padding:8px 0 4px}
body.tiles .t.std tr.g{display:block;grid-column:1/-1}body.tiles .t.std tr.g td{display:block}
body.tiles .t.std tr.i{display:flex;flex-direction:column;gap:6px;border:1px solid var(--line);border-radius:12px;padding:10px;background:var(--bg);min-width:0}
body.tiles .t.std tr.i td{display:block;border:0;padding:0;min-width:0}
body.tiles .t.std tr.i td:not(.c0):not(.pr):not(.add){display:none}
body.tiles .t.std .it{flex-direction:column;gap:8px}
body.tiles .t.std .th{width:100%;height:auto;aspect-ratio:1;padding:6px;box-sizing:border-box;cursor:pointer}
body.tiles .t.std tr.i:not(.has) .it::before{content:"";display:block;width:100%;aspect-ratio:1;background-color:var(--sand);border-radius:6px}
body.tiles .t.std tr.i:not(.has) .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3l8 4v10l-8 4-8-4V7zM12 11v10M4 7l8 4 8-4'/%3E%3C/svg%3E");background-position:center;background-repeat:no-repeat;background-size:34%}
body.tiles .t.std tr.i:not(.has)[data-c^="light"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 8h12l3 11H3z'/%3E%3Ccircle cx='12' cy='13.5' r='2.5'/%3E%3Cpath d='M12 3v5'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="stands"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3v14M12 17l-6 4M12 17l6 4M12 17v4M9 3h6'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="set-"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3l8 4v10l-8 4-8-4V7zM12 11v10M4 7l8 4 8-4'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="focus"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='8'/%3E%3Ccircle cx='12' cy='12' r='4'/%3E%3Cpath d='M12 4v3M12 17v3M4 12h3M17 12h3'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="power"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M13 2L5 14h6l-1 8 8-12h-6z'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="camera-s"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 4v6M8 4h8M12 10l-6 11M12 10l6 11M12 10v11'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="gimbals"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='8'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="expend"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='8'/%3E%3Ccircle cx='12' cy='12' r='2.5'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="video"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='5' width='18' height='12' rx='1.5'/%3E%3Cpath d='M8 21h8M12 17v4'/%3E%3C/svg%3E")}
body.tiles .t.std tr.i:not(.has)[data-c^="sound"] .it::before{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23b3ad9f' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='9' y='3' width='6' height='11' rx='3'/%3E%3Cpath d='M5 11a7 7 0 0014 0M12 18v3'/%3E%3C/svg%3E")}

body.tiles .t.std .sp,body.tiles .t.std .more{display:none}
body.tiles .t.std .nm b{font-size:14px;line-height:1.3}
body.tiles .t.std tr.i td.c0{flex:1 1 auto}body.tiles .t.std tr.i td.pr{text-align:left}body.tiles .t.std tr.i td.pr::before{display:none}body.tiles .t.std td.pr{font-weight:600}body.tiles .t.std td.pr::after{content:" / day";font-weight:500;font-size:12px;color:var(--mute)}
body.tiles .t.std tr.i td.add{width:auto;text-align:left;margin-top:auto;padding-top:4px;align-self:stretch}body.tiles .t.std td.add .adw{display:block;width:100%}body.tiles .t.std td.add .ab{width:100%!important;min-height:44px}body.tiles .t.std .stp{width:100%;justify-content:space-between}
@media(max-width:640px){.vw{flex:1 1 auto}.vw button{flex:1;min-height:38px;padding:6px 8px}body.tiles .t.std tbody{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
body.compact .th,body.compact .sp,body.compact .more,body.compact .cats,body.compact .how,body.compact #hist{display:none!important}
/* Compact keeps one slim entry point: Got a tech req? [Paste tech req] */
body.compact .fast:not(#hist){margin-top:6px;padding:6px 10px}body.compact .fast .fx{display:none}
.t td.pr{display:table-cell;padding:9px 10px;border-bottom:1px solid var(--line)}body.compact .t td{padding-top:5px;padding-bottom:5px}body.compact .ab,body.compact .stp{min-height:40px}body.compact .stp button{height:32px}body.compact .t td.c1{font-size:12px}
@media(max-width:640px){body.compact .stack tr.i{padding:6px 0}body.compact .stack tr.i td:not(.c0):not(.add):not(.pr){display:none}.bar .tb{flex:1 1 auto;min-height:38px;padding:6px 10px}}
@media(max-width:520px){.fm{grid-template-columns:1fr}}
</style>
<dialog id="npq" aria-labelledby="npqh"><div class="npq"><h3 id="npqh">Is this a new project, or an update to <span id="npqr"></span>?</h3><p>A new project starts a fresh request with its own reference. Your name, phone and email are kept. An update goes out as a revision of the request you already sent.</p><div class="npqb"><button type="button" class="btn" id="npqn">New project</button><button type="button" class="btn ghost" id="npqu">Update <span id="npqr2"></span></button></div></div></dialog>
<dialog id="pd" aria-label="Product details"><button class="x" data-close aria-label="Close">×</button><div class="pimg"><img id="pdi" alt=""></div><div class="pb"><h3 id="pdn"></h3><p class="pr" id="pdp"></p><p class="spx" id="pds"></p><p class="inc" id="pdc"></p><p class="op" id="pdo"></p><div class="acts"><button class="btn" id="pda">Add to my list</button><a class="btn ghost" href="%%MSG%%">Ask on Messenger</a><a class="btn ghost" id="pdl" href="#">Full page</a></div><p class="note2">Product photo for reference. Actual kit may differ slightly.</p></div></dialog>

<button class="fab hide" id="fab" aria-haspopup="dialog"><span class="fth" id="fth"></span>My list <span class="cnt" id="fabn">0</span><span id="fabt"></span></button>
<dialog id="cart" aria-label="My gear list"><button class="x" data-close aria-label="Close">×</button><div class="cb">
<div class="chd"><button type="button" class="cback" id="cback" aria-label="Back to my list" hidden>‹</button><h3 id="cttl">My gear list <span id="cnum"></span></h3><button type="button" class="cedit" id="cedit">Edit</button></div>
<div id="cs1">
<div class="ccard"><ul class="cl" id="cl"></ul></div><p class="empty hide" id="cempty">Your list is empty. Tap + Add next to any item, or <button type="button" class="linkb" id="pasteb3">paste your tech req</button>.</p>
<div class="crewb hide" id="crewb"><h4>Tentative crew <small>We assign the crew. Final crew is confirmed in your quote.</small></h4>
<ul class="cl crl" id="crl"></ul><p class="crn" id="crn"></p><label class="cbs gob hide" id="gow"><input type="checkbox" id="f_gearonly"><span>Equipment only. Ask Arrowhead if this can go out without crew.</span></label><p class="crn gon hide" id="gon">Gear only: ₱400 per day, if Arrowhead approves.</p></div>
<div class="sumb" id="sumb1"></div>
<div class="sug chkb hide" id="chx"><h4>For Arrowhead to check, not priced</h4><ul id="chxl" class="chxl"></ul></div>
<div class="sug chkb hide" id="chk"><h4>Before you send</h4><div id="chkl"></div></div>
<div class="sug hide" id="sug"><h4>Usually rented with</h4><div id="sugl"></div></div>
</div>
<div class="cbar" id="cbar"><div class="cbt"><small id="cbl">Total per day</small><b id="cbtot">₱0</b><small class="cbn">List rate. Your quote is usually lower.</small><label class="cbs hide" id="cbsw"><input type="checkbox" id="cb_student"> I'm a student, 50% off</label></div><button type="button" class="btn" id="cnext">Continue</button></div>
<div id="cs2" hidden>
<p class="lead">Tell us about your shoot and we will reply with your quote.</p>
<div class="fm">
<h4 class="full">You</h4>
<label>Rentee name<input id="f_name" autocomplete="name" placeholder="Your full name"></label>
<label>Contact number<input id="f_tel" type="tel" autocomplete="tel" inputmode="tel" placeholder="e.g. 0917 123 4567"></label>
<label class="full">Email<input id="f_email" type="email" autocomplete="email" inputmode="email" placeholder="For your rental agreement and billing"></label>
<label class="chk full"><input type="checkbox" id="f_student"> I'm a student (50% off equipment with a valid school ID)</label>
<label class="full hide" id="w_school">School<input id="f_school" autocomplete="off" placeholder="Your school"></label>
<h4 class="full">Project</h4>
<label>Production<input id="f_prod" autocomplete="organization" placeholder="Production or company"></label>
<label>Project code<input id="f_code" autocomplete="off" placeholder="If you have one"></label>

<h4 class="full">Shoot</h4>
<div class="full dr"><span class="drl">Shoot dates</span><div id="drs"></div><button type="button" class="linkb" id="dradd">+ Add separate dates</button><p class="drn" id="drn" role="status"></p><input type="hidden" id="f_date"><input type="hidden" id="f_days" value="1"></div>
<label class="full">Shoot location<input id="f_loc" placeholder="City or venue" autocomplete="off"></label>
<input type="hidden" id="f_pay">
<label class="full">Notes<textarea id="f_note" maxlength="2000" placeholder="Crew needs, special requests, anything else"></textarea></label>
<label class="chk full"><input type="checkbox" id="f_inv"> I need a BIR sales invoice</label>
<div class="full invf hide" id="w_inv">
<label>Company name<input id="f_bill" autocomplete="organization" placeholder="Name to print on the invoice"></label>
<label>Company address<input id="f_baddr" autocomplete="street-address" placeholder="Business address, not the shoot location"></label>
<label>TIN<input id="f_tin" inputmode="numeric" autocomplete="off" placeholder="000-000-000-00000"></label>
</div>
<input id="f_hp" class="hide" tabindex="-1" autocomplete="off" aria-hidden="true">
</div>
<div class="sumb" id="sumb2" aria-live="polite"></div>
<label class="agree"><input type="checkbox" id="f_terms"><span>I have read and agree to the <a href="terms.html" target="_blank" rel="noopener">rental terms</a>.</span></label>
<p class="privn">We use your details only to prepare and manage your rental. See our <a href="terms.html#privacy" target="_blank" rel="noopener">privacy notice</a>.</p>
<button type="button" class="btn submitb" id="submitb">Send request</button>
<button type="button" class="btn ghost submitb hide" id="newproj">Start new project</button>
<div class="sendopts hide" id="sendopts"><h4 id="sendh">Last step: how do you want to send it?</h4><p class="lead hide" id="sentnote">Your request is in. We will confirm availability and send your quote. This is not a confirmed booking yet. Want a faster reply? Message us on Messenger (optional).</p>
<div class="tsbox" id="tsbox"></div>
<div class="optg"><button class="btn" id="sendm">Also message us on Messenger (optional)</button>%%XSEND%%<button class="btn ghost" id="copyl">Copy list</button><button class="btn ghost" id="estb">Download estimate (PDF)</button></div>
<p class="sendst" id="sendst" role="status" aria-live="polite"></p>
<p class="lead">Messenger is optional. We open our page with your list already typed in the chat box. Just tap send. If the box is empty, paste it (we copy it for you too). Copy list includes a short link that opens this same list, handy for sending to your team.</p></div>
</div>
</div></dialog>
<dialog id="paste" aria-label="Send us your tech req"><button class="x" data-close aria-label="Close">×</button><div class="cb">
<h3>Send us your tech req</h3><p class="lead">Paste your tech req from Messenger, Viber, email or a doc. You can also copy cells from Excel or Google Sheets, or paste a Google Sheets link. We match each line to our gear and rates and suggest the closest we have.</p>
<label class="sr-only" for="pastet">Your tech req, or a Google Sheets link</label><textarea id="pastet" rows="8" placeholder="TECH REQ&#10;CAMERA DEPT&#10;2x Sony FX6&#10;DZOFilm Arles primes&#10;G&amp;E&#10;2x Nanlite 500C&#10;4 C-stands&#10;Haze machine"></textarea>
<p class="phint">Using a Google Sheet? Set it to Anyone with the link can view, open the tab with your gear list, then paste its link.</p>
<div class="sendrow"><button type="button" class="btn" id="pmatch">Match my list</button></div>
<p class="phint" id="pai">We may use our matching service to read lines we don't recognize. Please leave out personal details.</p>
<div id="pst" class="pst" role="status" aria-live="polite"></div>
<div id="pres"></div>
<div class="sendrow"><button type="button" class="btn hide" id="padd">Add to my list</button></div>
</div></dialog>
<div id="toast" class="hide" role="status"></div>
<div id="utoast" class="hide" role="status" aria-live="polite" aria-atomic="true"></div>
<nav class="qbar" id="qbar" aria-label="Quick links"><button type="button" data-f="cameras">Cameras</button><button type="button" data-f="lenses">Lenses</button><button type="button" data-f="lighting">Lighting</button><button type="button" data-f="stands-and-grip">Grip</button><button type="button" data-f="crew">Crew</button><a href="faq.html">FAQ</a><a href="%%MSG%%" class="msg">Chat</a></nav>

<script>
{
const FEEDS=['https://ops.arrowheadcinepoint.com/rates.csv','https://docs.google.com/spreadsheets/d/%%FEED%%/gviz/tq?tqx=out:csv&headers=0&sheet=web'];
const getFeed=i=>fetch(FEEDS[i],{cache:'no-store'}).then(r=>r.ok?r.text():Promise.reject()).then(t=>{if(!/rate card/i.test(t.slice(0,600)))throw 0;return t}).catch(e=>i+1<FEEDS.length?getFeed(i+1):Promise.reject(e));
const C=%%CONTACT%%;
const PH=%%PH%%;
function IA(ph){return 'src="'+esc(ph.t)+'"'+(ph.t2?' srcset="'+esc(ph.t)+' 1x,'+esc(ph.t2)+' 2x" width="256" height="256"':'')}

let ROWS=%%ROWS%%;
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sid=t=>t.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const nice=t=>t.toLowerCase().replace(/\\b\\w/g,c=>c.toUpperCase()).replace(/ And /g,' and ');
const peso=n=>'₱'+Math.round(n).toLocaleString('en-US');
const num=s=>{const m=String(s).replace(/,/g,'').match(/\\d+(\\.\\d+)?/);return m?parseFloat(m[0]):0};
const onlyA=r=>r[0]&&!r.slice(1,7).some(Boolean);
const caps=s=>/[A-Z]/.test(s)&&s===s.toUpperCase();
const isHdr=r=>r[0]==='Item'||r[0]==='Role'||r[2]==='1 camera'||r[4]==='Per unit';
function kind(h){if(h[2]==='1 camera')return'matrix';if(h[4]==='Per unit')return'exp';if(h[0]==='Role')return'crew';return'std'}
const COLS={std:[0,1,2,3,4,6],matrix:[0,1,2,3,4,5,6],exp:[0,4],crew:[0,1,4]};
const REN={'Available':'Qty','Mount / Type':'Mount'};

function parse(rows){
  rows=rows.map(r=>{r=(r||[]).slice(0,8);while(r.length<8)r.push('');return r.map(v=>String(v??'').trim())});
  const m={guide:[],ghead:'How to read this list',sections:[],footer:''};
  let i=rows.findIndex(r=>r[0].toUpperCase()==='HOW TO READ THIS LIST');
  if(i>=0){m.ghead=rows[i][0];for(i++;i<rows.length&&onlyA(rows[i])&&!caps(rows[i][0])&&!/^CONTENTS/i.test(rows[i][0]);i++)m.guide.push(rows[i][0])}
  let ci=rows.findIndex(r=>r[0].toUpperCase().startsWith('CONTENTS'));
  let start=ci>=0?ci+1:0;
  let cur=null,blk=null,pkg=false;
  for(let k=start;k<rows.length;k++){
    const r=rows[k];if(!r.some(Boolean))continue;
    if(onlyA(r)&&caps(r[0])){cur={title:r[0],blocks:[],notes:[]};m.sections.push(cur);blk=null;pkg=false;continue}
    if(!cur)continue;
    if(isHdr(r)){blk={hdr:r,kind:kind(r),rows:[]};cur.blocks.push(blk);pkg=false;continue}
    if(onlyA(r)){
      if(/^Arrowhead/.test(r[0])&&k>rows.length-4){m.footer=r[0];continue}
      if(/[.]$/.test(r[0])){cur.notes.push(r[0]);continue}
      if(blk){blk.rows.push({g:r[0]});pkg=/package/i.test(r[0]);continue}
    }
    if(!blk){blk={hdr:['Item',"What's included",'Mount / Type','Available','Day rate','','Operator',''],kind:'std',rows:[]};cur.blocks.push(blk)}
    blk.rows.push({c:r,p:pkg||(blk.kind==='matrix')});
  }
  return m;
}

const ITEMS={};
function render(m){
  $('#ghead').textContent=m.ghead.charAt(0)+m.ghead.slice(1).toLowerCase();
  $('#guide').innerHTML=m.guide.map(g=>{
    if(/^Questions/.test(g))return `<li><b>Questions or need a custom package?</b> <a href="${esc(C.messenger)}">Message us on Messenger</a> and we will put it together for you.</li>`;
    const j=g.indexOf(':');return '<li>'+(j>0&&j<30?`<b>${esc(g.slice(0,j))}:</b>${esc(g.slice(j+1))}`:esc(g))+'</li>'}).join('');
  for(const k in ITEMS)delete ITEMS[k];
  const out=[];
  for(const s of m.sections){
    const tabs=s.blocks.map(b=>table(b,s.title)).join('');
    out.push(`<section class="sec" style="--n:${(tabs.match(/<tr class="i[ "]/g)||[]).length}" id="${sid(s.title)}" data-t="${esc(nice(s.title))}"><h2>${esc(nice(s.title))}</h2>${tabs}${s.notes.map(n=>`<p class="note">${esc(n)}</p>`).join('')}</section>`);
  }
  $('#secs').innerHTML=out.join('');
  const PREF={CAMERAS:'Sony FX6 Full Kit',LENSES:'DZOFilm Arles Prime Set','LENS ADAPTERS':'Sigma MC-11 E to EF Adapter','FOCUS, MATTEBOXES AND FILTERS':'Tilta Nucleus M II','CAMERA SUPPORT':'Sachtler Video 20P Tripod','GIMBALS AND STABILIZERS':'DJI Ronin 2 Full Kit','VEHICLE RIGS':'MotoCrane Radical Camera Car Package','VIDEO VILLAGE':'SWIT FM215 HDR Quad Monitor',LIGHTING:'Nanlite 1200C','LIGHT SHAPING':'Nanlite Rapid 90 Parabolic Softbox',POWER:'Toyohama 12KVA Generator','SOUND AND COMMUNICATION':'Sennheiser MKH 416','STANDS AND GRIP':'C-stand','SET UTILITIES':'Jojen 1200W Water Haze Machine'};
  const TILE={CREW:'photos/crew-icon.jpg?v=6'};
  $('#cgrid').innerHTML=m.sections.map(s=>{const rows=s.blocks.flatMap(b=>b.rows.filter(r=>r.c));let n=PREF[s.title];if(!n||!PH[n])n=(rows.find(r=>PH[r.c[0]])||{c:[]}).c[0];const ph=TILE[s.title]?{t:TILE[s.title]}:(n&&PH[n]);const t=nice(s.title);
    return `<button type="button" data-f="${sid(s.title)}"><span class="ci${ph?'':' tx'}">${ph?`<img ${IA(ph)} alt="" loading="lazy">`:esc(t.charAt(0))}</span><b>${esc(t)}</b><small>${rows.length} ${rows.length===1?'item':'items'}</small></button>`}).join('');
  const chips=['All',...m.sections.map(s=>nice(s.title))];
  $('#chips').innerHTML=chips.map((c,i)=>`<button type="button" data-f="${i?sid(c):''}" aria-pressed="${(filter||'')===(i?sid(c):'')}">${esc(c)}</button>`).join('');
  IDX=null;run();refreshAdds();drawHist();drawPop();
}
function table(b,sec){
  const k=b.kind,h=b.hdr;
  const isP=j=>(k==='matrix'&&j>=2&&j<=5)||(k!=='matrix'&&j===4);
  for(const r of b.rows)if(r.c)for(let j=2;j<=5;j++)if(isP(j)&&/^\\d+(\\.\\d+)?$/.test(r.c[j]))r.c[j]=peso(+r.c[j]);
  let cols=COLS[k].filter(j=>j===0||b.rows.some(r=>r.c&&r.c[j]));
  if(k==='matrix')cols=COLS.matrix.filter(j=>j===0||j===6||b.rows.some(r=>r.c&&r.c[j]));
  const isN=j=>(k==='std'&&(j===3||j===4))||(k==='matrix'&&j>=2&&j<=5)||((k==='exp'||k==='crew')&&j===4);
  const th=cols.map(j=>`<th class="${isN(j)?'n ':''}c${j}">${esc(REN[h[j]]||h[j])}</th>`).join('')+'<th class="add"><span class="hide">Add</span></th>';
  const o=[`<table class="t ${k}${k==='std'||k==='matrix'?' stack':''}"><thead><tr>${th}</tr></thead><tbody>`];
  for(const r of b.rows){
    if(r.g){o.push(`<tr class="g"><td colspan="${cols.length+1}">${esc(r.g)}</td></tr>`);continue}
    const c=r.c,name=c[0],ph=PH[name];
    const opts=k==='matrix'?[2,3,4,5].map(j=>({l:h[j],p:num(c[j])})):[{l:'',p:num(c[4])}];
    const max=k==='matrix'?1:(k==='std'&&num(c[3])>0?num(c[3]):0);
    ITEMS[name]={name,kind:k,max,opts,sec,inc:c[1],spec:c[7],op:c[6],ph,unit:k==='exp'?'per unit':(k==='crew'?'per person per day':'per day'),hdr:h,row:c};
    const tds=cols.map(j=>{
      let v=esc(c[j]);const cl=(isN(j)?'n ':'')+'c'+j+((k==='std'&&j===4)||(k!=='std'&&isN(j))?' pr':'');
      if(j===0){
        const sp=c[7]?`<span class="sp">${esc(c[7])}</span>`:'';
        const tag=r.p&&k!=='matrix'&&!/(^|\\s)Set$/i.test(String(name).trim())?'<span class="tag">Set</span>':'';
        v=`<span class="it">${ph?`<img class="th" ${IA(ph)} alt="" loading="lazy" decoding="async">`:''}<span class="nm"><b>${v}${tag}</b>${sp}${k==='std'&&c[1]?`<span class="inc2">${esc(c[1])}</span>`:''}${ph?'<button type="button" class="more">Photo and details</button>':''}</span></span>`;
      }
      return `<td class="${cl}" data-l="${esc(REN[h[j]]||h[j])}">${v}</td>`}).join('');
    if(k==='crew'){o.push(`<tr class="i" data-k="${esc(name)}">${tds}<td class="add"><span class="asg">Assigned by us</span></td></tr>`);continue}
    o.push(`<tr class="i${r.p?' p':''}${ph?' has':''}" data-k="${esc(name)}" data-c="${sid(sec)}">${tds}<td class="add"><span class="adw" data-k="${esc(name)}"><button type="button" class="ab" data-add="${esc(name)}" aria-label="Add ${esc(name)} to my list">+ Add</button><span class="stp hide"><button type="button" data-minus="${esc(name)}" aria-label="Remove one ${esc(name)}">−</button><span class="q">1</span><button type="button" data-plus="${esc(name)}" aria-label="Add one more ${esc(name)}">+</button></span></span></td></tr>`);
  }
  o.push('</tbody></table>');return o.join('');
}

let filter='';
const qn=x=>x.toLowerCase().replace(/[\u2010-\u2015\u2212]/g,'-').replace(/[\u201c\u201d\u2033]/g,'"').replace(/[\u2018\u2019\u2032]/g,"'");
const QSTOP=new Set('rental rentals rent hire for the in a an of and per day price prices rate rates manila metro ph philippines po ng sa na ang yung may magkano'.split(' '));
const QSYN={ilaw:['lighting'],lights:['light'],lente:['lenses'],kamera:['cameras'],mic:['microphone','sound and comm'],mics:['microphone','sound and comm'],mikropono:['microphone','sound and comm'],usok:['haze','smoke'],baterya:['battery'],kable:['cable'],kuryente:['power']};
function run(){
  const v=qn($('#q').value.trim());$('#qx').hidden=!$('#q').value;
  let total=runPass(v,null);
  /* nothing for the exact words: try each word on its own, with everyday and Tagalog words */
  if(v&&!total){const w=v.split(/[^a-z0-9\u00f1./-]+/).filter(x=>x&&!QSTOP.has(x)).map(x=>QSYN[x]||[x]);if(w.length)total=runPass(v,w)}
  $('#count').textContent=v?total+(total===1?' match':' matches'):'';
  $('#none').classList.toggle('hide',total>0);
}
function runPass(v,words){
  const vc=v.replace(/[\\s\\-]+/g,'');let total=0;
  for(const s of document.querySelectorAll('.sec')){
    const fOK=!filter||(','+filter+',').includes(','+s.id+',');let shown=0;
    for(const t of s.querySelectorAll('.t')){
      let tShown=0,lastG=null,gHas=false;
      for(const tr of t.tBodies[0].rows){
        if(tr.classList.contains('g')){if(lastG)lastG.classList.toggle('hide',!!v&&!gHas);lastG=tr;gHas=false;continue}
        const tx=qn(tr.textContent)+(words?' '+qn(s.dataset.t||''):'');const hit=fOK&&(words?words.every(a=>a.some(x=>tx.includes(x))):(!v||tx.includes(v)||(vc.length>2&&tx.replace(/[\\s\\-]+/g,'').includes(vc))));
        tr.classList.toggle('hide',!hit);if(hit){tShown++;gHas=true}
      }
      if(lastG)lastG.classList.toggle('hide',!!v&&!gHas);
      t.classList.toggle('hide',!tShown);shown+=tShown;
    }
    s.classList.toggle('hide',!shown);total+=shown;
  }
  return total;
}
$('#q').addEventListener('input',run);
let qsT=0;$('#q').addEventListener('input',()=>{clearTimeout(qsT);qsT=setTimeout(()=>{if(!$('#q').value.trim()||!matchMedia('(max-width:640px)').matches)return;const r=document.querySelector('.sec:not(.hide) .t:not(.hide) tr.i:not(.hide)'),bar=document.querySelector('.bar');if(!r||!bar)return;const d=r.getBoundingClientRect().top-(bar.getBoundingClientRect().height+8);if(Math.abs(d)>4)scrollBy({top:d,behavior:'auto'})},260)});
const qxSync=()=>{$('#qx').hidden=!$('#q').value};$('#q').addEventListener('input',qxSync);
$('#qx').addEventListener('click',()=>{$('#q').value='';qxSync();run();$('#q').focus()});
function setFilter(f){filter=f||'';for(const x of $('#chips').children)x.setAttribute('aria-pressed',x.dataset.f===filter);$('#q').value='';run();document.querySelectorAll('.sec').forEach(x=>{x.classList.remove('enter');if(!x.classList.contains('hide')){void x.offsetWidth;x.classList.add('enter')}});{const ab=$('#chips').querySelector('[aria-pressed=true]');if(ab){const c=$('#chips');c.scrollTo({left:ab.offsetLeft-(c.clientWidth-ab.offsetWidth)/2,top:ab.offsetTop-(c.clientHeight-ab.offsetHeight)/2,behavior:'smooth'})}}const bar=document.querySelector('.bar'),ls=document.getElementById('list');window.scrollTo({top:Math.max(0,ls.getBoundingClientRect().top+window.scrollY-bar.offsetHeight),behavior:'instant'})}
$('#chips').addEventListener('click',e=>{const b=e.target.closest('button');if(b)setFilter(b.dataset.f&&b.dataset.f===filter?'':b.dataset.f)});
$('#cgrid').addEventListener('click',e=>{const b=e.target.closest('button');if(b)setFilter(b.dataset.f)});
$('#qbar').addEventListener('click',e=>{const b=e.target.closest('button[data-f]');if(b)setFilter(b.dataset.f)});

/* ---------- list (cart) ---------- */
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const cleanCart=a=>(Array.isArray(a)?a:[]).filter(x=>x&&typeof x.n==='string').map(x=>({n:x.n,o:Math.max(0,Math.floor(+x.o)||0),q:Math.min(999,Math.max(1,Math.floor(+x.q)||1)),...(typeof x.t==='string'&&x.t?{t:x.t.slice(0,200)}:{})}));
let cart=cleanCart(store.get('ah_cart',[]));let form=store.get('ah_form',{});if(!form||typeof form!=='object'||Array.isArray(form))form={};
{const h=store.get('ah_hist',[]),ok=(Array.isArray(h)?h:[]).filter(r=>r&&Array.isArray(r.c)&&r.c.every(x=>Array.isArray(x)&&typeof x[0]==='string'));if(!Array.isArray(h)||ok.length!==h.length)store.set('ah_hist',ok)}
const listed=()=>cart.filter(x=>ITEMS[x.n]&&ITEMS[x.n].kind!=='crew');
const keyOf=(n,o)=>n+'|'+(o||0);
let NOASK=0;/* a list that was emptied after a request was sent, then filled again, is a new job unless the client says it is an update */
function save(){store.set('ah_cart',cart.map(({ne,...x})=>x));refreshAdds();if(typeof SENT!=='undefined'&&SENT){if(!cart.length){if(!NOASK&&!SENT.emptied){SENT.emptied=1;store.set('ah_sent',SENT)}}else if(SENT.emptied){if(NOASK){SENT.emptied=0;store.set('ah_sent',SENT)}else if(typeof askProject==='function')askProject()}}if(typeof syncSend==='function'&&typeof SENT!=='undefined')syncSend()}
let toasted=0;try{toasted=sessionStorage.getItem('ah_t')?1:0}catch(e){}function add(n){const it=ITEMS[n];if(!it||it.kind==='crew')return;const f=cart.find(x=>x.n===n);if(f){if(it.max&&f.q>=it.max)return toast(it.max===1?`${n} is already in your list`:`We have ${it.max} of these. All ${it.max} are in your list`);f.q++}else cart.push({n,o:0,q:1});save();if(!toasted){toasted=1;try{sessionStorage.setItem('ah_t','1')}catch(e){}toast(`Added ${n}`)}}
function clamp(){for(const x of cart){const it=ITEMS[x.n];if(it&&it.max&&x.q>it.max)x.q=it.max;if(x.q>999)x.q=999}}
function refreshAdds(){
  clamp();
  const inList=new Set(cart.map(x=>x.n));
  const qty={};for(const x of cart)qty[x.n]=(qty[x.n]||0)+x.q;
  for(const w of document.querySelectorAll('.adw')){const q=qty[w.dataset.k]||0,it=ITEMS[w.dataset.k];w.querySelector('.ab').classList.toggle('hide',q>0);const st=w.querySelector('.stp');const was=st.classList.contains('hide');st.classList.toggle('hide',!q);if(q&&was&&refreshAdds.ready){st.classList.remove('pop');void st.offsetWidth;st.classList.add('pop')}if(q){st.querySelector('.q').textContent=q;st.querySelector('[data-plus]').disabled=!!(it&&it.max&&q>=it.max)}}
  for(const b of document.querySelectorAll('#sugl [data-add],#pda')){}
  const n=listed().reduce((a,x)=>a+x.q,0);const fn=$('#fabn');if(refreshAdds.ready&&String(n)!==fn.textContent&&n){fn.classList.remove('bump');void fn.offsetWidth;fn.classList.add('bump')}fn.textContent=n;{const nm=[...new Set(listed().map(x=>x.n))].slice(-3).reverse(),nw=nm[0];$('#fth').innerHTML=nm.map((q,i)=>{const p=PH[q];return p?`<img class="${i===0&&refreshAdds.ready&&nw!==refreshAdds.prev?'nw':''}" ${IA(p)} alt="">`:''}).join('');refreshAdds.prev=nw}refreshAdds.ready=true;{const c=calc();$('#fabt').innerHTML=c.day?' · '+peso(c.day)+'/day'+(c.cr?'<span class="fc"> with crew</span>':''):''}$('#fab').classList.toggle('hide',!n);
  if($('#cart').open)drawCart();
}
const POP=['Sony FX6 Full Kit','Blackmagic PYXIS 6K Full Kit','DZOFilm Arles Prime Set','DZOFilm Arcana Anamorphic Set','Nanlux 1200B','Nanlite 1200C','DJI Ronin 2 Full Kit','MotoCrane Radical Camera Car Package'];
function drawPop(){const el=$('#popl');if(!el)return;const h=POP.filter(n=>ITEMS[n]).map(n=>{const it=ITEMS[n],p=PH[n];return `<div class="pc"><div class="pci">${p?`<img ${IA(p)} alt="" loading="lazy">`:''}</div><b>${esc(n)}</b><span class="pp">${it.opts[0].p?peso(it.opts[0].p)+' / day':''}</span><button type="button" class="ab" data-pop="${esc(n)}">+ Add</button></div>`}).join('');el.innerHTML=h;$('#popr').classList.toggle('hide',!h)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-pop]');if(b)add(b.dataset.pop)});
function days(){return Math.max(1,parseInt($('#f_days').value)||1)}
let TOTAL='';
/* one set of numbers for the floating button, the list, the form, the estimate and the sent request */
let CHK=store.get('ah_chk',[]);CHK=(Array.isArray(CHK)?CHK:[]).filter(x=>x&&typeof x.t==='string').slice(0,60).map(x=>({t:x.t.slice(0,160),w:String(x.w||'').slice(0,140)}));
function chkSave(){store.set('ah_chk',CHK)}
function chkAdd(t,w){t=String(t||'').replace(/\\s+/g,' ').trim().slice(0,160);if(!t||CHK.length>=60||CHK.some(x=>x.t===t&&x.w===w))return;CHK.push({t,w:String(w||'').slice(0,140)})}
function chkAll(c){c=c||calc();return CHK.map(x=>({t:x.t,w:x.w})).concat(c.chk.map(x=>({t:x.q+'x '+x.n,w:'Rate on request'})))}
function calc(){let eq=0;const ex=[],chk=[];for(const x of cart){const it=ITEMS[x.n];if(!it||it.kind==='crew')continue;const o=it.opts[x.o]||it.opts[0];if(it.kind==='exp'){ex.push(x);continue}eq+=o.p*x.q;if(!o.p)chk.push(x)}
  const stu=$('#f_student').checked,disc=stu?eq/2:0,cw=cart.length?computeCrew(CREWMODE||'gear'):[];let cr=0;for(const c of cw)cr+=((ITEMS[c.n].opts[0]||{}).p||0)*c.q;
  const day=eq-disc+cr,d=days();return {eq,disc,cr,day,d,est:day*d,ex,chk,stu,nchk:chk.length+CHK.length,onreq:!!chk.length&&!eq}}
function sumRows(c){const r=[['Gear',peso(c.eq)]];if(c.stu)r.push(['Student discount','−'+peso(c.disc)]);if(c.cr)r.push(['Tentative crew',peso(c.cr)]);r.push(['Total per day'+(c.cr?', with crew':''),c.onreq?'Rate on request':peso(c.day),1]);if(c.d>1&&!c.onreq)r.push(['Estimated total for '+c.d+' days',peso(c.est)]);if(c.nchk)r.push(['Excludes '+c.nchk+(c.nchk===1?' item':' items')+' to check','',0,1]);return r}
function sumHtml(c){const n=c.ex.reduce((a,x)=>a+x.q,0);return '<dl class="sm">'+sumRows(c).map(r=>`<div${r[2]?' class="tt"':r[3]?' class="xc"':''}><dt>${r[0]}</dt><dd>${r[1]}</dd></div>`).join('')+'</dl><p class="smn">List rate'+(c.d>1?', per day and for '+c.d+' days':'')+'. Your quote is usually lower: package discounts are applied.'+(c.stu?' Student rate: 50% off equipment. Bring a valid school ID.':'')+'</p>'+(c.ex.length?`<p class="smn">Expendables (${n} ${n===1?'item':'items'}): billed as used, not in total.</p>`:'')}
function drawChx(c){const ck=chkAll(c),b=$('#chx');if(!b)return;b.classList.toggle('hide',!ck.length);$('#chxl').innerHTML=ck.map((x,i)=>`<li><span class="chxt">${esc(x.t)}${x.w?` <small>${esc(x.w)}</small>`:''}</span>${i<CHK.length?`<button type="button" class="chxx" data-cx="${i}" aria-label="Remove ${esc(x.t)} from the check list">×</button>`:''}</li>`).join('')}
function drawCart(){
  cart=cart.filter(x=>ITEMS[x.n]&&ITEMS[x.n].kind!=='crew');clamp();
  $('#cempty').classList.toggle('hide',cart.length>0);
  let tot=0;
  $('#cl').innerHTML=cart.map((x,i)=>{const it=ITEMS[x.n],o=it.opts[x.o]||it.opts[0];const line=o.p*x.q;if(it.kind!=='exp')tot+=line;
    const sel=it.kind==='matrix'?`<br><select data-o="${i}" aria-label="Number of cameras">${it.opts.map((p,j)=>`<option value="${j}"${j===x.o?' selected':''}>${esc(p.l)} · ${peso(p.p)}</option>`).join('')}</select>`:'';
    const ph=PH[x.n];
    return `<li class="ci"><div class="cis"><div class="cth">${ph?`<img ${IA(ph)} alt="" loading="lazy">`:''}</div><div class="cmain"><div class="cn">${esc(x.n)}</div>${sel}<div class="cp"><span>${it.max>1?it.max+' available':''}</span></div><div class="crow"><span class="cpr">${o.p?peso(o.p)+' <small>'+esc(it.unit)+'</small>':'Rate on request'}</span><span class="qty"><button type="button" data-d="${i}" aria-label="Less">−</button><span>${x.q}</span><button type="button" data-u="${i}" aria-label="More"${it.max&&x.q>=it.max?' disabled':''}>+</button></span></div>`
      +(x.t||x.ne?`<div class="cnote">${x.ne?`<textarea data-nt="${i}" rows="2" maxlength="200" placeholder="e.g. need PL mount, with 2 extra batteries, Day 2 only">${esc(x.t||'')}</textarea><button type="button" class="ndone" data-nd="${i}">Done</button>`:`<button type="button" class="nview" data-ne="${i}"><span>Note:</span> ${esc(x.t)}</button>`}</div>`
        :`<div class="cnote"><button type="button" class="nadd" data-ne="${i}">+ Add a note</button></div>`)+`</div></div><button type="button" class="cdel" data-r="${i}">Delete</button></li>`}).join('');
  tot+=drawCrew();
  const stu=$('#f_student').checked;let eq=0;for(const x of cart){const it=ITEMS[x.n],o=it.opts[x.o]||it.opts[0];if(it.kind!=='exp'&&it.kind!=='crew')eq+=o.p*x.q}
  {const c=calc(),open=c.chk.length;$('#cbsw').classList.toggle('hide',!(STUBOX||c.stu));$('#cb_student').checked=c.stu;TOTAL=peso(c.day);const tx=c.onreq?'Rate on request':TOTAL;const bt=$('#cbtot');tw(bt,tx);bt.classList.toggle('onreq',c.onreq);$('#cbl').textContent='Total per day'+(c.cr?', with crew':'');$('#fabt').innerHTML=c.day?' · '+peso(c.day)+'/day'+(c.cr?'<span class="fc"> with crew</span>':''):'';$('.cbn').textContent=open?(c.eq?'Plus '+open+(open===1?' item':' items')+' with rate on request.':'We will send you the rate.'):'List rate. Your quote is usually lower.';
   drawChx(c);
   for(const id of ['sumb1','sumb2']){const e=document.getElementById(id);if(e)e.innerHTML=cart.length?sumHtml(c):''}
   {const nq=cart.reduce((a,x)=>a+x.q,0);$('#cnum').textContent=nq?'('+nq+')':'';$('#cnext').disabled=!cart.length;$('#cedit').hidden=!cart.length||$('#cs1').hidden;if(!cart.length)$('#cs1').classList.remove('editing')}}
  drawSug();drawCheck();
}
const SUG=[
 [/PYXIS|FX6/i,['DZOFilm Arles Prime Set','Tilta Nucleus M II','Tilta Mirage Mattebox Full Kit','188Wh V-mount Battery','Accsoon CineView SDI Transmitter']],
 [/Prime Set|Zoom Set|Anamorphic Set/i,['Tilta Nucleus M II','Tilta Mirage Mattebox Full Kit','Vaxis Black Mist Set']],
 [/Mattebox/i,['Vaxis Black Mist Set','Vaxis Pure Mist Set','Neewer 4x5.65 ND Filter Kit']],
 [/Ronin 2 Full Kit/i,['Ronin 2 Stand','Accsoon CineView SDI Transmitter']],
 [/RS4 Pro|RS3 Pro/i,['Tilta Nucleus Nano II','Accsoon CineView HDMI Transmitter','Ronin RS4 / RS3 Stand']],
 [/Jimmy Jib/i,['Sandbag','Accsoon CineView SDI Transmitter']],
 [/Nanlux 1200B|Nanlite 1200C|Nanlite 720|Nanlite 500/i,['Hi-roller Stand','Nanlite Rapid 90 Parabolic Softbox','Nanlite Fresnel','Sandbag']],
 [/Nanlite 300|Nanlite 120|Nanlite 60B/i,['C-stand','Lantern Softbox','Nanlite Fresnel','Sandbag']],
 [/Butterfly|Tubular Frame/i,['Hi-roller Stand','Sandbag']],
 [/Playback/i,['Foldable VTR Cart','Production Cart, Medium (1.5x3ft)']],
 [/Sennheiser|AT875R/i,['Carbon Fiber Boom Pole','TASCAM Portacapture X8 Recorder']],
 [/TASCAM/i,['Deity TC-1 Timecode']],
 [/Generator/i,['30m Generator Cable','Straight Cable Extension','15m Extension Reel']],
 [/Oil Haze/i,['Haze Liquid (Oil)']],[/Water Haze/i,['Haze Liquid (Water)']],[/Smoke Machine/i,['Smoke Liquid (Oil)']],
];
function drawSug(){
  const have=new Set(cart.map(x=>x.n)),out=[];
  for(const x of cart)for(const [re,list] of SUG)if(re.test(x.n))for(const n of list)if(ITEMS[n]&&!have.has(n)&&!out.includes(n))out.push(n);
  const top=out.slice(0,4);$('#sug').classList.toggle('hide',!top.length);
  $('#sugl').innerHTML=top.map(n=>{const it=ITEMS[n],o=it.opts[0],ph=PH[n];return `<div class="sg"><div class="sth">${ph?`<img ${IA(ph)} alt="" loading="lazy">`:''}</div><b>${esc(n)}</b><span>${o.p?peso(o.p)+' '+esc(it.unit):''}</span><button type="button" class="ab" data-add="${esc(n)}">+ Add</button></div>`}).join('');
}
function parts(notes){const g=[],cr=[],ex=[];for(const x of cart){const it=ITEMS[x.n];if(!it)continue;const o=it.opts[x.o]||it.opts[0];const l=`${x.q}x ${x.n}${it.kind==='matrix'?' ('+o.l+')':''}`+(notes&&x.t&&x.t.trim()?` (note: ${x.t.trim()})`:'');if(it.kind==='crew')continue;(it.kind==='exp'?ex:g).push(l)}for(const c of (CREW||[]))cr.push(`${c.q}x ${c.n}`);return {g,cr,ex}}
const v=id=>{const e=$(id);return e.type==='checkbox'?e.checked:e.value.trim()};
let SENT=store.get('ah_sent',null);if(!SENT||typeof SENT!=='object'||!SENT.ref)SENT=null;
const sigNow=()=>JSON.stringify([cart.map(x=>[x.n,x.o,x.q,(x.t||'').trim()]),chkAll().map(x=>x.t),['f_name','f_tel','f_email','f_student','f_school','f_prod','f_code','f_inv','f_bill','f_baddr','f_tin','f_date','f_days','f_loc','f_note','f_gearonly'].map(f=>{const e=document.getElementById(f);return e?(e.type==='checkbox'?e.checked:e.value):''})]);
const revTxt=()=>{if(!SENT)return '';const ch=sigNow()!==SENT.sig,n=ch?SENT.rev+1:SENT.rev;return n>1?'REVISION '+n+' of '+SENT.ref:''};
/* one random reference for each project, made once and kept for revisions and retries. Format: AH- and five capital letters or numbers */
function projRef(){let r=store.get('ah_proj','');if(typeof r!=='string'||!/^AH-[A-Z0-9]{5}$/.test(r)){const cs='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',a=new Uint32Array(5);try{crypto.getRandomValues(a)}catch(e){for(let i=0;i<5;i++)a[i]=Math.floor(Math.random()*4294967296)}r='AH-'+Array.from(a,x=>cs[x%cs.length]).join('');store.set('ah_proj',r)}return r}
function refCode(){return SENT?SENT.ref:projRef()}
function listText(){
  const {g,cr,ex}=parts(true);
  const RV=revTxt(),GO=goOn(),L=[...(GO?[GOFLAG,'']:[]),...(RV?[RV,'']:[]),'Hi Arrowhead! I would like a quote for this list.',''];
  const add=(l,id)=>{if(v(id))L.push(l+': '+v(id))};
  add('Rentee name','#f_name');add('Contact number','#f_tel');add('Email','#f_email');
  if(v('#f_student'))L.push('Student: Yes'+(v('#f_school')?' ('+v('#f_school')+')':'')+', will show school ID');
  add('Production','#f_prod');add('Project code','#f_code');if($('#f_inv').checked){L.push('BIR sales invoice: Yes');add('Company name','#f_bill');add('Company address','#f_baddr');add('TIN','#f_tin')}
  add('Shoot date(s)','#f_date');L.push('Shoot days: '+days());add('Shoot location','#f_loc');
  add('Payment method','#f_pay');
  if(g.length)L.push('','Gear:',...g.map(x=>'- '+x));if(cr.length)L.push('','Tentative crew (Arrowhead to confirm):',...cr.map(x=>'- '+x));if(ex.length)L.push('','Expendables:',...ex.map(x=>'- '+x));
  {const ck=chkAll();if(ck.length)L.push('','For Arrowhead to check, not priced:',...ck.map(x=>'- '+x.t+(x.w?' ('+x.w+')':'')))}
  if(v('#f_note'))L.push('','Notes: '+v('#f_note'));
  {const c=calc();L.push('','Estimate at list rate (Arrowhead will send your final quote):',...sumRows(c).map(r=>'- '+r[0]+(r[1]?': '+r[1]:'')));if(c.ex.length)L.push('- Expendables: billed as used, not in total');if(GO)L.push('- '+GOTXT+' (not in total)')}
  L.push('','Reference: '+refCode(),'Open this list on our site: '+shareURL(),'(Sent from arrowheadcinepoint.com)');
  return L.join('\\n');
}
/* log each sent list to the Requests sheet (once per identical list) */
const REQ=C.requests||'';
function logReq(via){
  const done=Promise.resolve(true);if(!REQ){saveHist();return done}const t=listText();let h=0;for(const ch of t)h=(h*31+ch.charCodeAt(0))|0;
  if(store.get('ah_last',0)===h){saveHist();return done}
  const sig0=sigNow(),{g,cr,ex}=parts();
  const d={hp:$('#f_hp').value,name:v('#f_name'),tel:v('#f_tel'),email:v('#f_email'),student:v('#f_student'),school:v('#f_school'),prod:v('#f_prod'),code:v('#f_code'),bill:$('#f_inv').checked?v('#f_bill'):'',baddr:$('#f_inv').checked?v('#f_baddr'):'',tin:$('#f_inv').checked?v('#f_tin'):'',date:v('#f_date'),days:days(),loc:v('#f_loc'),mode:'',addr:'',pay:v('#f_pay'),gear:g.join('\\n'),crew:cr.join('\\n'),exp:ex.join('\\n'),total:peso(calc().day),tocheck:chkAll().map(x=>x.t+(x.w?' ('+x.w+')':'')).join('\\n'),note:v('#f_note'),terms:$('#f_terms').checked,items:cart.map(x=>{const it=ITEMS[x.n],o=it.opts[x.o]||it.opts[0];return {n:x.n+(it.kind==='matrix'?' ('+o.l+')':''),q:x.q,k:it.kind,m:it.max||0,t:(x.t||'').trim()}}).concat((CREW||[]).map(c=>({n:c.n,q:c.q,k:'crew'}))),crewmode:CREWMODE,ranges:(Array.isArray(form.f_ranges)?form.f_ranges:[]).filter(r=>r[0]||r[1]),via,text:t+(typeof techReqLog==='function'?techReqLog():'')};
  /* browsers refuse to finish requests over 64 KB after leaving the page, so a big one is sent normally and we wait for it */
  const big=new Blob([JSON.stringify(d)]).size>60000;
  /* a normal CORS request: the answer is read, so "sent" means any 2xx (Dispatch answers 204 with no body) unless a JSON body says ok:false or error */
  const sendIt=tk=>{if(tk)d.cf_turnstile=tk;const body=JSON.stringify(d);
  const ctl=typeof AbortController==='function'?new AbortController():null;
  const post=fetch('https://ops.arrowheadcinepoint.com/api/request',{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body,keepalive:!big,signal:ctl?ctl.signal:undefined})
    .then(async r=>{LASTFAIL='';if(r.ok){const t=(await r.text().catch(()=>'')).trim();if(!t)return true;let j=null;try{j=JSON.parse(t)}catch(_){}return j&&typeof j==='object'?(j.ok!==false&&!j.error):true}LASTFAIL=r.status===429?'rate':r.status===413?'big':r.status===403?'check':'';return false},()=>{LASTFAIL='';return false});
  return Promise.race([post,wait(25000).then(()=>{if(ctl)try{ctl.abort()}catch(_){}return false})])};
  const p=tsToken().then(sendIt)
    .then(ok=>{tsReset();if(ok){store.set('ah_last',h);saveHist();const ch=SENT&&sig0!==SENT.sig;SENT=SENT?{ref:SENT.ref,rev:ch?SENT.rev+1:SENT.rev,sig:sig0}:{ref:refCode(),rev:1,sig:sig0};store.set('ah_sent',SENT);syncSend();clearFail()}else sendFail(via);return ok});
  p.big=big;return p;
}
const wait=ms=>new Promise(r=>setTimeout(r,ms));
/* Cloudflare Turnstile: only the public site key lives here. It shows itself only when the visitor must tap. */
let TSID=null,TSTOK='',TSDEAD=false;
function tsRender(){if(TSID!==null||!window.turnstile||!$('#tsbox'))return;try{TSID=turnstile.render('#tsbox',{sitekey:'0x4AAAAAAHOGGH-h0_giAXVB',size:'flexible',theme:'auto',appearance:'interaction-only',callback:t=>{TSTOK=t},'expired-callback':()=>{TSTOK=''},'error-callback':()=>{TSTOK=''}})}catch(_){TSDEAD=true}}
(function(){const sc=document.createElement('script');sc.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';sc.async=true;sc.defer=true;sc.onload=tsRender;sc.onerror=()=>{TSDEAD=true};document.head.appendChild(sc)})();
/* wait up to about 10 seconds for a token; with none, send anyway (the chat-app fallback still works) */
async function tsToken(){for(let i=0;i<50&&!TSTOK&&!TSDEAD;i++){if(TSID===null)tsRender();await wait(200)}return TSTOK}
/* a token works once: get a fresh one after every post */
function tsReset(){TSTOK='';if(TSID!==null&&window.turnstile)try{turnstile.reset(TSID)}catch(_){}}
let LASTFAIL='';
const FAILMSG={rate:"We're getting a lot of requests right now. Your list is saved. Please message us on Messenger.",big:'This list is too long to send here. Please copy it and message us on Messenger.',check:'Please complete the quick check above, then send again.'};
/* failed state: message, Try again (solid), Messenger (outlined), then Copy list and Download estimate */
function clearFail(){const o=$('#sendopts');if(!o||!o.classList.contains('fail'))return;o.classList.remove('fail');const m=$('#sendm');m.textContent='Also message us on Messenger (optional)';if(!SENT)m.classList.remove('ghost');if(!SENT)$('#sendh').textContent='Last step: how do you want to send it?'}
function sendFail(via){const why=LASTFAIL;setTimeout(()=>{const o=$('#sendopts');o.classList.remove('hide','ok');o.classList.add('fail');$('#sendh').textContent='Not sent yet';const m=$('#sendm');m.textContent='Send it on Messenger instead';m.classList.add('ghost');
  const e=$('#sendst');e.className='sendst bad';e.textContent=FAILMSG[why]||'Your request may not have reached us. Check your signal, then try again.';
  const b=document.createElement('button');b.type='button';b.className='btn again';b.textContent='Try again';
  b.addEventListener('click',()=>{if(!ready())return;e.className='sendst';e.textContent='Sending…';logReq(via).then(ok=>{if(ok){setStatus(true,'Request sent');if(via==='Website')markSent()}})});e.appendChild(b);e.scrollIntoView({block:'nearest'})},400)}
/* open the chat app once the request is out; with no signal, stay here so nothing is lost */
function goChat(p,ms,url){Promise.all([Promise.race([p,wait(p.big?12000:ms)]),wait(ms)]).then(([ok])=>{if(ok!==false||navigator.onLine)location.href=url()})}
function ready(){if(!cart.length){toast('Add some gear first');return false}if(!$('#f_terms').checked){toast('Please agree to the rental terms first');$('.agree').classList.add('need');$('#f_terms').focus();return false}$('.agree').classList.remove('need');if(!$('#f_name').value.trim()||!$('#f_tel').value.trim()){toast('Please add your name and contact number');($('#f_name').value.trim()?$('#f_tel'):$('#f_name')).focus();return false}if(($('#f_tel').value.match(/\\d/g)||[]).length<7){toast('Please check your contact number');$('#f_tel').focus();return false}if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test($('#f_email').value.trim())){toast('Please add a valid email. Your agreement is sent there');$('#f_email').focus();return false}if(!$('#f_date').value){toast(DRERR||'Please pick your shoot date',DRERR?4000:0);const di=document.querySelector('#drs input');if(di)di.focus();return false}if($('#f_inv').checked){if(!$('#f_bill').value.trim()){toast('Please add your company name for the invoice');$('#f_bill').focus();return false}if(!$('#f_baddr').value.trim()){toast('Please add your company address for the invoice');$('#f_baddr').focus();return false}if(($('#f_tin').value.match(/\\d/g)||[]).length<9){toast('Please check your TIN. It has at least 9 digits');$('#f_tin').focus();return false}}return true}
async function copy(t){try{await navigator.clipboard.writeText(t);return true}catch(e){const a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();let ok=false;try{ok=document.execCommand('copy')}catch(_){}a.remove();return ok}}
let tt;function toast(m,ms){const t=$('#toast');const dl=document.querySelector('dialog[open]');(dl||document.body).appendChild(t);t.textContent=m;t.classList.remove('hide');clearTimeout(tt);tt=setTimeout(()=>t.classList.add('hide'),ms||2200)}
const fields=['f_name','f_tel','f_email','f_student','f_school','f_prod','f_code','f_inv','f_bill','f_baddr','f_tin','f_date','f_days','f_loc','f_pay','f_note','f_gearonly'];
function toggles(){$('#w_school').classList.toggle('hide',!$('#f_student').checked);$('#w_inv').classList.toggle('hide',!$('#f_inv').checked)}
let STUBOX=false;
document.addEventListener('change',e=>{if(e.target.id==='cb_student'){const f=$('#f_student');f.checked=e.target.checked;f.dispatchEvent(new Event('change'))}});
let cst=1;function cstep(n){const dir=n>cst?'fw':'bk',was=cst;cst=n;$('#cs1').hidden=n!==1;$('#cs2').hidden=n!==2;$('#cbar').hidden=n!==1;$('#cback').hidden=n!==2;$('#cedit').hidden=n!==1||!cart.length;$('#cttl').firstChild.textContent=n===1?'My gear list ':'Your details';$('#cnum').hidden=n!==1;$('#cart .cb').scrollTop=0;if($('#cart').open&&was!==n){const el=$(n===1?'#cs1':'#cs2');el.classList.remove('fw','bk');void el.offsetWidth;el.classList.add(dir)}}
$('#cnext').addEventListener('click',()=>{if(!cart.length)return toast('Add some gear first');cstep(2)});
$('#cback').addEventListener('click',()=>cstep(1));
$('#cedit').addEventListener('click',()=>{const e=$('#cs1').classList.toggle('editing');$('#cedit').textContent=e?'Done':'Edit'});
$('#f_inv').addEventListener('change',()=>{if($('#f_inv').checked&&!$('#f_bill').value.trim()&&$('#f_prod').value.trim()){$('#f_bill').value=$('#f_prod').value.trim();form.f_bill=$('#f_bill').value;store.set('ah_form',form)}toggles();if($('#f_inv').checked)setTimeout(()=>$('#f_bill').focus(),50)});
$('#f_tin').addEventListener('input',e=>{const d=e.target.value.replace(/\\D/g,'').slice(0,14);let o=d.slice(0,3);if(d.length>3)o+='-'+d.slice(3,6);if(d.length>6)o+='-'+d.slice(6,9);if(d.length>9)o+='-'+d.slice(9);e.target.value=o;form.f_tin=o;store.set('ah_form',form)});
/* swipe an item left to reveal Delete */
(function(){let x0=null,y0=0,li=null,dx=0,lock='';const cl=$('#cl');
 cl.addEventListener('touchstart',e=>{const t=e.touches[0];li=e.target.closest('li.ci');x0=t.clientX;y0=t.clientY;dx=0;lock='';document.querySelectorAll('#cl li.sw').forEach(o=>{if(o!==li)o.classList.remove('sw')})},{passive:true});
 cl.addEventListener('touchmove',e=>{if(!li||x0==null)return;const t=e.touches[0];dx=t.clientX-x0;const dy=t.clientY-y0;if(!lock)lock=Math.abs(dx)>8&&Math.abs(dx)>Math.abs(dy)?'h':(Math.abs(dy)>8?'v':'');if(lock==='h'){const base=li.classList.contains('sw')?-88:0;const v=Math.max(-88,Math.min(0,base+dx));const c=li.querySelector('.cis');c.style.transition='none';c.style.transform='translateX('+v+'px)'}},{passive:true});
 cl.addEventListener('touchend',()=>{if(!li)return;const c=li.querySelector('.cis');c.style.transition='';c.style.transform='';if(lock==='h'){const open=li.classList.contains('sw');if(dx<-40||(open&&dx<40))li.classList.add('sw');else li.classList.remove('sw')}x0=null;li=null})})();
for(const f of fields){const el=document.getElementById(f);const ck=el.type==='checkbox';if(form[f]!=null){if(ck)el.checked=!!form[f];else el.value=form[f]}el.addEventListener((el.tagName==='SELECT'||ck)?'change':'input',()=>{form[f]=ck?el.checked:el.value;store.set('ah_form',form);toggles();if(f==='f_days'||f==='f_student'||f==='f_loc'||f==='f_gearonly')drawCart()})}
{const e=$('#f_note');if(e.value.length>2000){e.value=e.value.slice(0,2000);form.f_note=e.value;store.set('ah_form',form)}e.addEventListener('input',()=>{if(e.value.length>=2000)toast('Notes can be up to 2,000 characters',3500)})}
toggles();
function openDlg(d){if(d.id==='cart'){cstep(1);$('#cs1').classList.remove('editing');$('#cedit').textContent='Edit'}try{d.showModal()}catch(e){d.setAttribute('open','')}if(typeof UNDO!=='undefined'&&UNDO){d.appendChild($('#utoast'));undoPos();setTimeout(undoPos,80);setTimeout(undoPos,420)}if(d.id==='cart'){d.classList.add('cin');setTimeout(()=>d.classList.remove('cin'),900);const b=$('#cbtot');b.dataset.v=0;tw(b,b.textContent)}}
$('#fab').addEventListener('click',()=>{drawCart();openDlg($('#cart'))});
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
function rmRow(t,i){const li=t.closest('li.ci');if(li&&li.classList.contains('gone'))return;const row=cart[+i];if(!row)return;const nm=row.n,op=row.o;/* the row is found again by item and option when the slide ends, because another removal may have moved the numbers */const go=()=>{const at=cart.findIndex(x=>x.n===nm&&x.o===op);if(at<0)return;const snap={...cart[at]};delete snap.ne;cart.splice(at,1);save();drawCart();offerUndo(snap,at)};if(!li||RM)return go();li.style.height=li.offsetHeight+'px';void li.offsetHeight;li.classList.add('gone');setTimeout(go,250)}
function tw(el,txt){const to=parseInt(String(txt).replace(/\\D/g,''))||0,from=+el.dataset.v||0;el.dataset.v=to;if(RM||from===to||!el.offsetParent){el.textContent=txt;return}const t0=performance.now();(function f(t){const k=Math.min(1,(t-t0)/340),e=1-Math.pow(1-k,3);if(k<1){el.textContent=peso(Math.round(from+(to-from)*e));requestAnimationFrame(f)}else el.textContent=txt})(t0)}
function fly(n){if(RM||!Element.prototype.animate)return;const fb=$('#fab'),ph=PH[n];if(!ph||fb.classList.contains('hide')||$('#cart').open)return;const src=[...document.querySelectorAll('img')].find(im=>im.offsetParent&&im.src.includes(ph.t.split('?')[0])&&im.getBoundingClientRect().top>=0&&im.getBoundingClientRect().bottom<=innerHeight);if(!src)return;const a=src.getBoundingClientRect(),b=fb.getBoundingClientRect(),g=document.createElement('img');g.src=ph.t;g.alt='';g.style.cssText=`position:fixed;z-index:99;left:${a.left}px;top:${a.top}px;width:${a.width}px;height:${a.height}px;object-fit:contain;background:#fff;border-radius:10px;pointer-events:none;box-shadow:0 6px 20px rgba(0,0,0,.25)`;document.body.appendChild(g);const dx=b.left+36-(a.left+a.width/2),dy=b.top+b.height/2-(a.top+a.height/2);g.animate([{transform:'none',opacity:1},{transform:`translate(${dx}px,${dy}px) scale(.2)`,opacity:.5}],{duration:560,easing:'cubic-bezier(.55,0,.25,1)'}).onfinish=()=>g.remove()}
$('#chxl').addEventListener('click',e=>{const b=e.target.closest('[data-cx]');if(!b)return;CHK.splice(+b.dataset.cx,1);chkSave();drawCart();syncSend()});
$('#cl').addEventListener('click',e=>{const t=e.target;let i;
  if((i=t.dataset.u)!=null){const it=ITEMS[cart[i].n];if(it.max&&cart[i].q>=it.max)return toast(`We have ${it.max} of these`);cart[i].q++}else if((i=t.dataset.d)!=null){if(cart[i].q<=1)return rmRow(t,i);cart[i].q--}else if((i=t.dataset.r)!=null)return rmRow(t,i);
  else if((i=(t.closest('[data-ne]')||{}).dataset?.ne)!=null){cart.forEach(x=>delete x.ne);cart[i].ne=1;drawCart();const a=$(`[data-nt="${i}"]`);if(a){a.focus();a.setSelectionRange(a.value.length,a.value.length)}return}
  else if((i=t.dataset.nd)!=null){delete cart[i].ne}
  else return;const was=t.dataset.u!=null?1:(t.dataset.d!=null?-1:0),qi=t.dataset.u??t.dataset.d;save();drawCart();if(was)bump(document.querySelector('#cl li.ci:nth-child('+(+qi+1)+') .qty span'),was,e)});

/* small interactions: number slide, undo after removing, hold to change quantity */
function bump(el,dir,e){if(!el||!el.animate||(e&&e.detail===0))return;el.animate(RM?[{opacity:0},{opacity:1}]:[{transform:'translateY('+(dir>0?8:-8)+'px)',opacity:0},{transform:'none',opacity:1}],{duration:RM?100:160,easing:'cubic-bezier(.23,1,.32,1)'})}
let UNDO=null,urt=0;
function undoRun(){const U=UNDO;if(!U||U.hov||U.foc)return;U.t0=performance.now();clearTimeout(U.tm);U.tm=setTimeout(undoHide,U.left)}
function undoPause(){const U=UNDO;if(!U)return;clearTimeout(U.tm);if(U.t0){U.left=Math.max(1000,U.left-(performance.now()-U.t0));U.t0=0}}
function undoHide(){if(UNDO){clearTimeout(UNDO.tm);UNDO=null}clearTimeout(urt);$('#utoast').classList.add('hide')}
function undoPos(){const u=$('#utoast'),cb=document.querySelector('dialog[open] #cbar');if(cb&&cb.offsetWidth&&u.parentNode&&u.parentNode.tagName==='DIALOG')u.style.setProperty('bottom',Math.round(innerHeight-cb.getBoundingClientRect().top+10)+'px','important');else u.style.removeProperty('bottom')}
function offerRestore(msg,label,fn){const u=$('#utoast');if(UNDO)clearTimeout(UNDO.tm);clearTimeout(urt);UNDO={fn,left:7000,hov:0,foc:0,tm:0,t0:0};
  const dl=document.querySelector('dialog[open]');(dl||document.body).appendChild(u);undoPos();u.textContent='';
  const m=document.createElement('span');m.className='um';const b=document.createElement('button');b.type='button';b.className='ub';b.textContent='Undo';b.setAttribute('aria-label',label);u.append(m,b);
  u.classList.remove('hide');requestAnimationFrame(()=>{m.textContent=msg});undoRun()}
function offerUndo(item,at){const u=$('#utoast');if(UNDO)clearTimeout(UNDO.tm);clearTimeout(urt);UNDO={item,at,left:6000,hov:0,foc:0,tm:0,t0:0};
  const dl=document.querySelector('dialog[open]');(dl||document.body).appendChild(u);undoPos();u.textContent='';
  const m=document.createElement('span');m.className='um';const b=document.createElement('button');b.type='button';b.className='ub';b.textContent='Undo';b.setAttribute('aria-label','Undo: put back '+item.n);u.append(m,b);
  u.classList.remove('hide');requestAnimationFrame(()=>{m.textContent='Removed '+item.n});undoRun()}
{const u=$('#utoast');
  u.addEventListener('mouseenter',()=>{if(UNDO){UNDO.hov=1;undoPause()}});u.addEventListener('mouseleave',()=>{if(UNDO){UNDO.hov=0;undoRun()}});
  u.addEventListener('focusin',()=>{if(UNDO){UNDO.foc=1;undoPause()}});u.addEventListener('focusout',()=>{if(UNDO){UNDO.foc=0;undoRun()}});
  u.addEventListener('click',e=>{if(!e.target.closest('.ub')||!UNDO)return;if(UNDO.fn){const f=UNDO.fn;clearTimeout(UNDO.tm);UNDO=null;NOASK++;try{f()}finally{NOASK--}const m=u.querySelector('.um');if(m)m.textContent='Your old list is back';const b=u.querySelector('.ub');if(b)b.remove();clearTimeout(urt);urt=setTimeout(()=>u.classList.add('hide'),1600);return}const {item,at}=UNDO;clearTimeout(UNDO.tm);UNDO=null;
    const ex=cart.find(x=>x.n===item.n),it=ITEMS[item.n];
    if(ex){ex.q=Math.min(ex.q+item.q,(it&&it.max)||999);if(!ex.t&&item.t)ex.t=item.t}else cart.splice(Math.min(at,cart.length),0,{...item});
    NOASK++;save();NOASK--;if($('#cart').open)drawCart();
    const m=u.querySelector('.um');if(m)m.textContent='Restored '+item.n;const b=u.querySelector('.ub');if(b)b.remove();clearTimeout(urt);urt=setTimeout(()=>u.classList.add('hide'),1600)});
  document.addEventListener('close',()=>{if(UNDO||!u.classList.contains('hide')){document.body.appendChild(u);u.style.removeProperty('bottom')}},true)}
(function(){const HOLD=400,SLOW=120,FAST=60,FASTAT=1500,SEL='[data-plus],[data-minus],#cl [data-u],#cl [data-d]';let H=null,swallow=0,swt=0;
  const key=b=>b.dataset.plus!=null?'p:'+b.dataset.plus:b.dataset.minus!=null?'m:'+b.dataset.minus:b.dataset.u!=null?'u:'+b.dataset.u:'d:'+b.dataset.d;
  function step(h){const a=h.k[0],id=h.k.slice(2);
    if(a==='p'){const it=ITEMS[id],f=cart.find(x=>x.n===id);if(!it||!f)return false;add(id);const g=cart.find(x=>x.n===id);if(it.max&&g&&g.q>=it.max){toast(it.max===1?`${id} is already in your list`:`We have ${it.max} of these. All ${it.max} are in your list`);return false}return true}
    if(a==='m'){const f=cart.find(x=>x.n===id);if(!f||f.q<=1)return false;f.q--;save();return f.q>1}
    const x=cart[id];if(!x)return false;const it=ITEMS[x.n];
    if(a==='u'){if(it.max&&x.q>=it.max){toast(`We have ${it.max} of these`);return false}x.q++;save();if(it.max&&x.q>=it.max){toast(`We have ${it.max} of these`);return false}return true}
    if(x.q<=1)return false;x.q--;save();return x.q>1}
  function tick(){if(!H)return;if(!step(H)){clearTimeout(H.tm);H.halted=1;return}H.tm=setTimeout(tick,performance.now()-H.t0>=FASTAT?FAST:SLOW)}
  function fire(){if(!H)return;H.fired=1;swallow=1;if(H.k[0]==='u'||H.k[0]==='d'){try{$('#cl').setPointerCapture(H.pid)}catch(e){}}tick()}
  function stop(){if(!H)return;clearTimeout(H.tm);const was=H.fired;try{$('#cl').releasePointerCapture(H.pid)}catch(e){}H=null;if(was){swallow=1;clearTimeout(swt);swt=setTimeout(()=>swallow=0,350)}else swallow=0}
  document.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button!==0)return;const b=e.target.closest&&e.target.closest(SEL);if(!b||b.disabled)return;stop();swallow=0;H={k:key(b),pid:e.pointerId,t0:performance.now(),fired:0,tm:0};H.tm=setTimeout(fire,HOLD)},true);
  document.addEventListener('pointermove',e=>{if(!H||e.pointerId!==H.pid)return;const el=document.elementFromPoint(e.clientX,e.clientY),b=el&&el.closest&&el.closest(SEL);if(!b||key(b)!==H.k)stop()},true);
  for(const ev of['pointerup','pointercancel'])window.addEventListener(ev,()=>stop(),true);
  window.addEventListener('blur',stop);document.addEventListener('visibilitychange',stop);document.addEventListener('scroll',stop,{capture:true,passive:true});document.documentElement.addEventListener('pointerleave',stop);
  document.addEventListener('contextmenu',e=>{if(e.target.closest&&e.target.closest(SEL))e.preventDefault()});
  window.addEventListener('click',e=>{if(swallow&&e.detail!==0){e.stopImmediatePropagation();e.preventDefault();swallow=0}},true)})();
$('#cl').addEventListener('input',e=>{const i=e.target.dataset.nt;if(i!=null){cart[i].t=e.target.value.slice(0,200);store.set('ah_cart',cart.map(({ne,...x})=>x))}});
$('#cl').addEventListener('keydown',e=>{const i=e.target.dataset.nt;if(i!=null&&e.key==='Enter'&&!e.shiftKey){e.preventDefault();delete cart[i].ne;cart[i].t=(cart[i].t||'').trim();save();drawCart()}});
$('#cl').addEventListener('focusout',e=>{const i=e.target.dataset.nt;if(i!=null&&!(e.relatedTarget&&e.relatedTarget.dataset&&e.relatedTarget.dataset.nd!=null)){setTimeout(()=>{if(cart[i]&&cart[i].ne&&document.activeElement!==e.target){delete cart[i].ne;cart[i].t=(cart[i].t||'').trim();save();drawCart()}},150)}});
$('#cl').addEventListener('change',e=>{const i=e.target.dataset.o;if(i!=null){cart[i].o=+e.target.value;save();drawCart()}});
function flash(b,ok,msg){const t=b.dataset.t||(b.dataset.t=b.textContent);b.textContent=''+msg;b.classList.toggle('done',ok);b.classList.toggle('fail',!ok);setStatus(ok,msg);clearTimeout(b._t);b._t=setTimeout(()=>{b.textContent=t;b.classList.remove('done','fail')},2600)}
function setStatus(ok,msg){const e=$('#sendst');e.textContent=''+msg+(ok&&cart.length&&!/share link/i.test(msg)?' · Your reference: '+refCode():'');e.className='sendst '+(ok?'ok':'bad')}
$('#copyl').addEventListener('click',async e=>{const B=e.currentTarget;if(!ready())return;logReq('Copy list');const ok=await copy(listText());flash(B,ok,ok?'List and link copied':'Could not copy')});
function msgURL(){const base=C.messenger+(C.messenger.includes('?')?'&':'?')+'text=';let t=listText();
  if((base+encodeURIComponent(t)).length>2000){const {g,cr,ex}=parts();t=['Hi Arrowhead! Quote request from '+v('#f_name')+' ('+v('#f_tel')+')'+(v('#f_date')?', '+v('#f_date'):'')+', '+days()+' day(s).',...g,...cr,...ex].join('\\n');
    while((base+encodeURIComponent(t)).length>2000)t=t.slice(0,t.lastIndexOf('\\n'));t+='\\n(Full list copied, please paste below)'}
  return base+encodeURIComponent(t)}
$('#sendm').addEventListener('click',async e=>{const B=e.currentTarget;if(!ready())return;const p=logReq('Messenger');await copy(listText());flash(B,true,'Opening Messenger with your list. Just tap send');goChat(p,1200,msgURL)});
const hc=n=>{let h=5381;for(const ch of n)h=((h<<5)+h+ch.charCodeAt(0))>>>0;return h.toString(36).slice(-5)};
function shareURL(){const parts=cart.map(x=>hc(x.n)+(x.q>1||x.o?'*'+x.q:'')+(x.o?'-'+x.o:''));const d=days();
  return location.origin+location.pathname+'#l='+parts.join('.')+(d>1?'~'+d:'')}
function estimate(){const w=window.open('','_blank');if(!w)return toast('Allow pop-ups to download the estimate');
  const d=days(),stu=$('#f_student').checked;let rows='',eq=0,cr=0,ex=0;
  for(const x of cart){const it=ITEMS[x.n];if(!it)continue;const o=it.opts[x.o]||it.opts[0];const nm=x.n+(it.kind==='matrix'?' ('+o.l+')':'');const line=o.p*x.q;
    if(it.kind==='crew')cr+=line;else if(it.kind==='exp')ex+=line;else eq+=line;
    rows+=`<tr><td>${esc(nm)}${x.t&&x.t.trim()?`<br><span class=mute>Note: ${esc(x.t.trim())}</span>`:''}</td><td class=n>${x.q}</td><td class=n>${o.p?peso(o.p):'On request'}</td><td class=n>${o.p?peso(line):''}</td></tr>`}
  drawCrew();if(CREW.length){rows+=`<tr class=grp><td colspan=4><b>Tentative crew</b> <span class=mute>(we assign the crew; final crew is confirmed in your quote)</span></td></tr>`;for(const c of CREW){const p=(ITEMS[c.n].opts[0]||{}).p||0;cr+=p*c.q;rows+=`<tr><td>${esc(c.n)}</td><td class=n>${c.q}</td><td class=n>${peso(p)}</td><td class=n>${peso(p*c.q)}</td></tr>`}}
  const C=calc();
  const lg=(document.querySelector('.plate img')||{}).src||'',ref=cart.length?refCode():'',dt=new Date().toLocaleDateString('en-PH',{year:'numeric',month:'long',day:'numeric'});
  const meta=[[ 'Prepared for',esc(v('#f_name'))],['Production',esc(v('#f_prod'))],['Shoot date',esc(v('#f_date'))],['Shoot days',String(d)],['Shoot location',esc(v('#f_loc'))],['Notes',esc(v('#f_note'))]].filter(m=>m[1]).map(m=>`<div${m[0]==='Notes'?' class=wide':''}><span>${m[0]}</span><b>${m[1]}</b></div>`).join('');
  w.document.write(`<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Arrowhead estimate${ref?' '+ref:''}</title><style>
@page{size:A4;margin:16mm 14mm}*{box-sizing:border-box}
body{font:13px/1.5 "Avenir Next",Avenir,"Helvetica Neue",Arial,sans-serif;color:#161614;max-width:780px;margin:32px auto;padding:0 24px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:24px;padding-bottom:18px;border-bottom:2px solid #161614}
.brand{display:flex;gap:14px;align-items:center}.brand img{width:56px;height:56px;object-fit:contain;background:#0d0d0c;border-radius:6px;padding:7px}.brand b{display:block;font-size:15px;line-height:1.25}.brand span{display:block;color:#66655f;font-size:12px}
.doc{text-align:right}.doc h1{margin:0;font-size:22px;font-weight:600;letter-spacing:-.01em}.doc span{display:block;color:#66655f;font-size:12px;margin-top:2px}
.meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px 24px;padding:18px 0;border-bottom:1px solid #d8d6cf}.meta span{display:block;color:#66655f;font-size:11.5px}.meta b{font-weight:600;font-size:13.5px}.meta .wide{grid-column:1/-1}.meta .wide b{font-weight:400;white-space:pre-wrap;overflow-wrap:anywhere}
table.items{width:100%;border-collapse:collapse;margin-top:6px}table.items thead{display:table-header-group}
.items th{font-size:11.5px;font-weight:600;color:#66655f;text-align:left;padding:14px 6px 8px;border-bottom:1px solid #161614}
.items td{padding:9px 6px;border-bottom:1px solid #e6e4de;vertical-align:top}.items tr{break-inside:avoid}.items tr.grp td{background:#f3f2ee;border-bottom:1px solid #e6e4de;padding:8px 6px;font-size:12px}
.n{text-align:right;white-space:nowrap}.mute{color:#66655f}.items td .mute{font-size:11.5px}
.sum{margin:22px 0 0 auto;width:min(330px,100%);break-inside:avoid}.sum div{display:flex;justify-content:space-between;gap:16px;padding:6px 0;border-bottom:1px solid #e6e4de}
.sum .exn{font-size:12px;color:#66655f}.sum .tot{border-bottom:0;border-top:2px solid #161614;margin-top:6px;padding-top:12px;font-size:17px;font-weight:700}
.goflag{margin-top:14px;padding:10px 14px;border:1px solid #161614;border-radius:4px;font-size:12.5px;break-inside:avoid}.note{margin-top:26px;padding:14px 16px;background:#f3f2ee;border-radius:4px;color:#3d3c38;font-size:12px;break-inside:avoid}.note b{color:#161614}
.foot{margin-top:28px;padding-top:12px;border-top:1px solid #d8d6cf;color:#66655f;font-size:11.5px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.pb{margin:24px 0 0;padding:12px 22px;font:inherit;font-weight:600;background:#161614;color:#fff;border:0;border-radius:3px;cursor:pointer}
@media print{.pb{display:none}body{margin:0;padding:0;max-width:none}}</style></head><body>
  <div class=top><div class=brand>${lg?`<img src="${lg}" alt="">`:''}<div><b>Arrowhead Cinepoint</b><span>Audio Visual Rental</span><span>B7 L30, Topaz Street, Soldier Hills III, Caloocan City, Philippines</span><span>0916 687 6334 · adam@arrowheadcinepoint.com</span></div></div>
  <div class=doc><h1>Rental estimate</h1><span>${dt}</span>${ref?`<span>Reference ${ref}</span>`:''}</div></div>
  ${meta?`<div class=meta>${meta}</div>`:''}
  ${goOn()?`<div class=goflag><b>Equipment only requested.</b>&#32;${GOTXT}</div>`:''}
  <table class=items><thead><tr><th>Item</th><th class=n>Qty</th><th class=n>Rate per day</th><th class=n>Amount per day</th></tr></thead><tbody>${rows}</tbody></table>
  <div class=sum>${sumRows(C).map(r=>`<div${r[2]?' class=tot':r[3]?' class=exn':''}><span>${r[0]}</span><span>${r[1]}</span></div>`).join('')}${C.ex.length?`<div class=exn><span>Expendables,&#32;billed as used</span><span>not in total</span></div>`:''}</div>
  ${(()=>{const ck=chkAll(C);return ck.length?`<table class=items chkt><thead><tr><th colspan=2>For Arrowhead to check,&#32;not priced</th></tr></thead><tbody>${ck.map(x=>`<tr><td>${esc(x.t)}</td><td class=n><span class=mute>${esc(x.w||'')}</span></td></tr>`).join('')}</tbody></table>`:''})()}
  <div class=note><b>This is an estimate, not a quote.</b> It shows list rates per 14-hour shoot day, in Philippine Peso, so you can plan a budget. Arrowhead will confirm availability and send your final quote, which is usually lower because package discounts are applied. Subject to our rental terms.</div>
  <div class=foot><span>Arrowhead Cinepoint Audio Visual Rental</span><span>arrowheadcinepoint.com</span></div>
  <button class=pb onclick="print()">Save as PDF / Print</button><script>setTimeout(()=>print(),500)<\\/script></body></html>`);w.document.close()}
$('#estb').addEventListener('click',()=>{if(!cart.length)return toast('Add some gear first');estimate()});
function syncSend(){const B=$('#submitb');if(!B)return;const np=$('#newproj');if(np)np.classList.toggle('hide',!SENT);if(!SENT)return;const ch=sigNow()!==SENT.sig;
  if(ch){B.disabled=false;B.classList.remove('sent');B.textContent='Send updated request';$('#sendh').textContent='Your list changed. Send the update?';$('#sentnote').classList.add('hide')}
  else{B.disabled=true;B.classList.add('sent');B.textContent=SENT.rev>1?'Updated request sent':'Request sent';$('#sendh').textContent=B.textContent;$('#sentnote').classList.remove('hide');$('#sendopts').classList.remove('hide')}}
function resetSendUI(){clearFail();CHK=[];chkSave();SENT=null;try{localStorage.removeItem('ah_sent');localStorage.removeItem('ah_last');localStorage.removeItem('ah_proj')}catch(e){}const B=$('#submitb');B.disabled=false;B.classList.remove('sent');B.textContent='Send request';$('#sendopts').classList.add('hide');$('#sendopts').classList.remove('ok');$('#sendm').classList.remove('ghost');$('#sentnote').classList.add('hide');$('#sendh').textContent='Last step: how do you want to send it?';$('#sendst').textContent='';$('#sendst').className='sendst';const np=$('#newproj');if(np)np.classList.add('hide')}
/* clear the dates (and optionally billing) so a new project never inherits the last one */
function clearDatesBilling(){for(const f of ['f_inv','f_bill','f_baddr','f_tin']){const e=document.getElementById(f);if(e.type==='checkbox')e.checked=false;else e.value='';form[f]=e.type==='checkbox'?false:''}
  form.f_ranges=[];form.f_date='';form.f_days='1';$('#f_date').value='';$('#f_days').value=1;$('#drs').innerHTML='';drRow();drSync();toggles()}
function newProject(keepCart){NOASK++;try{newProject0(keepCart)}finally{NOASK--}}
function newProject0(keepCart){const prev={chk:CHK.slice(),cart:cart.map(({ne,...x})=>({...x})),form:JSON.parse(JSON.stringify(form)),sent:SENT,terms:$('#f_terms').checked};
  const keep={};for(const f of ['f_name','f_tel','f_email'])keep[f]=document.getElementById(f).value;
  if(!keepCart)cart=[];save();for(const f of fields){const e=document.getElementById(f);if(e.type==='checkbox')e.checked=false;else if(!(f in keep))e.value=''}
  for(const f of fields)form[f]=f in keep?keep[f]:(document.getElementById(f).type==='checkbox'?false:'');delete form.f_ranges;
  STUBOX=false;$('#f_terms').checked=false;$('#f_hp').value='';clearDatesBilling();if(typeof tqReset==='function')tqReset();store.set('ah_form',form);toggles();resetSendUI();drawCart();
  if(keepCart)return;offerRestore('New project started. Your contact details are kept','Undo: bring back the last project',()=>{cart=cleanCart(prev.cart);form=prev.form;for(const f of fields){const e=document.getElementById(f);if(e.type==='checkbox')e.checked=!!form[f];else e.value=form[f]==null?'':form[f]}store.set('ah_form',form);$('#drs').innerHTML='';const R=Array.isArray(form.f_ranges)?form.f_ranges:[];if(R.length)R.forEach(x=>drRow(x[0],x[1]));else drRow();drSync();$('#f_terms').checked=prev.terms;SENT=prev.sent;if(SENT)store.set('ah_sent',SENT);CHK=prev.chk||[];chkSave();save();toggles();drawCart();syncSend()})}
document.addEventListener('click',e=>{if(e.target.closest('#newproj'))newProject()});
/* "New project or update?" after a request was sent and the client opens a starter list, or empties the list and adds new gear */
let ASKING=0,ASKFN=null;
function askProject(fn){if(!SENT)return;if(fn)ASKFN=fn;if(ASKING)return;ASKING=1;const d=$('#npq');$('#npqr').textContent=SENT.ref;$('#npqr2').textContent=SENT.ref;try{d.showModal()}catch(e){d.setAttribute('open','')}$('#npqn').focus()}
$('#npqn').addEventListener('click',()=>{ASKING=0;ASKFN=null;$('#npq').close();newProject(true);toast('New project started. Your contact details are kept',4000)});
$('#npqu').addEventListener('click',()=>{ASKING=0;const f=ASKFN;ASKFN=null;if(SENT){SENT.emptied=0;store.set('ah_sent',SENT)}$('#npq').close();syncSend();if(f)f()});
$('#npq').addEventListener('cancel',e=>e.preventDefault());
$('#cart').addEventListener('input',()=>syncSend());$('#cart').addEventListener('change',()=>syncSend());syncSend();
function markSent(){$('#sendh').textContent=SENT&&SENT.rev>1?'Updated request sent':'Request sent';$('#sendopts').classList.add('ok');$('#sendm').classList.add('ghost');$('#sentnote').classList.remove('hide');const B=$('#submitb');B.textContent=SENT&&SENT.rev>1?'Updated request sent':'Request sent';B.classList.add('sent');B.disabled=true;$('#newproj').classList.remove('hide');const o=$('#sendopts');o.classList.remove('hide');o.scrollIntoView({behavior:'smooth',block:'nearest'})}
$('#submitb').addEventListener('click',async()=>{if(!ready())return;const B=$('#submitb'),o=$('#sendopts');
  if(!REQ){o.classList.remove('hide');o.scrollIntoView({behavior:'smooth',block:'nearest'});return}
  B.disabled=true;B.textContent='Sending\u2026';$('#sendst').className='sendst';$('#sendst').textContent='';
  const ok=await logReq('Website');
  if(ok===false){B.disabled=false;B.textContent=SENT?'Send updated request':'Send request';o.classList.remove('hide');$('#sendh').textContent='Not sent yet';return}
  setStatus(true,'Request sent');markSent()});
if($('#linkl'))$('#linkl').addEventListener('click',async e=>{const b=e.currentTarget;if(!cart.length)return toast('Add some gear first');const u=shareURL();if(navigator.share&&/Mobi/i.test(navigator.userAgent)){try{await navigator.share({title:'Arrowhead gear list',url:u});return}catch(e){}}{const ok=await copy(u);flash(b,ok,ok?'Share link copied':'Could not copy the link')}});
const BADLINK='This list link did not work. Please ask for a new one',had=()=>listed().length>0;
const sharedMsg=(old,lost)=>'Shared list loaded'+(old?' in place of your old one':'')+(lost?`. ${lost} ${lost===1?'item is':'items are'} no longer on our rate card`:'')+'. Add your details, then send your request';
function loadShared(){if(/^#l(ist)?=/.test(location.hash))setTimeout(()=>{if(/^#l(ist)?=/.test(location.hash)){history.replaceState(null,'',location.pathname);toast(BADLINK,5000)}},0);
  const s2=location.hash.match(/^#l=([\\w.*~-]+)/);
  if(s2){const map={};for(const n in ITEMS)map[hc(n)]=n;const [lst,d]=s2[1].split('~');
    const codes=lst.split('.').filter(Boolean),got=codes.map(t=>{const m=t.match(/^(\\w+)(?:\\*(\\d+))?(?:-(\\d+))?$/);return m&&map[m[1]]?{n:map[m[1]],q:Math.max(1,+m[2]||1),o:+m[3]||0}:null}).filter(Boolean);
    if(!got.length)return;const old=had(),st=/!stu?$/.test(location.hash),stu=/!stu$/.test(location.hash),prev=st&&old?cart.map(({ne,...x})=>({...x})):null;cart=cleanCart(got);STUBOX=stu;
    if(d>0&&d<=61){$('#f_days').value=d;form.f_days=d;store.set('ah_form',form)}
    save();history.replaceState(null,'',location.pathname);drawCart();openDlg($('#cart'));
    if(st){const msg=()=>{if(prev)offerRestore('Replaced your old list','Undo: put your old list back',()=>{cart=cleanCart(prev);save();drawCart()});else toast('Starter list loaded',4000)};if(SENT)askProject(msg);else msg()}else toast(sharedMsg(old,codes.length-got.length),5000);return}
  const m=location.hash.match(/^#list=([\\w-]+)/);if(!m)return;
  try{const j=JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g,'+').replace(/_/g,'/')))));
    const all=j.c||[],got=all.filter(x=>ITEMS[x[0]]).map(x=>({n:x[0],o:x[1],q:x[2]}));if(!got.length)return;const old=had();cart=cleanCart(got);
    for(const [k,val] of Object.entries(j.f||{})){const e=document.getElementById(k);if(e&&fields.includes(k)){e.value=val;form[k]=val}}
    store.set('ah_form',form);save();toggles();history.replaceState(null,'',location.pathname);drawCart();openDlg($('#cart'));toast(sharedMsg(old,all.length-got.length),5000)}catch(e){}}
for(const [id,u] of [['sendv',t=>'viber://forward?text='+encodeURIComponent(t)],['sendw',t=>'https://wa.me/'+C.whatsapp+'?text='+encodeURIComponent(t)]]){const b=document.getElementById(id);if(b)b.addEventListener('click',()=>{if(!ready())return;const p=logReq(id==='sendv'?'Viber':'WhatsApp');flash(b,true,'Opening '+(id==='sendv'?'Viber':'WhatsApp')+' with your list');goChat(p,900,()=>u(listText()))})}

/* ---------- photo dialog ---------- */
const pd=$('#pd');let pdk='';
function openP(k){const it=ITEMS[k];if(!it)return;pdk=k;const o=it.opts[0];
  $('#pdi').src=it.ph?it.ph.f:'';$('#pdi').alt=k;$('.pimg').classList.toggle('hide',!it.ph);$('#pdn').textContent=k;
  $('#pdp').textContent=it.kind==='matrix'?it.opts.map(p=>p.l+': '+peso(p.p)).join(' · ')+' per day':(o.p?peso(o.p)+' '+it.unit:'');
  $('#pds').textContent=it.spec||'';$('#pdc').textContent=it.inc?(it.kind==='crew'?it.inc:"Includes: "+it.inc):'';$('#pdo').textContent=it.op?'Goes out with: '+it.op:'';$('#pdl').href='gear/'+sid(k)+'.html';$('#pdl').classList.toggle('hide',it.kind==='crew');openDlg(pd)}
$('#pda').addEventListener('click',()=>{add(pdk);pd.close()});
document.addEventListener('click',e=>{
  const a=e.target.closest('[data-add]');if(a){add(a.dataset.add);return}
  const pl=e.target.closest('[data-plus]');if(pl){add(pl.dataset.plus);bump(pl.closest('.adw')&&pl.closest('.adw').querySelector('.q'),1,e);return}
  const mi=e.target.closest('[data-minus]');if(mi){const n=mi.dataset.minus,f=cart.find(x=>x.n===n);if(f){if(f.q<=1){const at=cart.indexOf(f),snap={...f};delete snap.ne;cart.splice(at,1);save();offerUndo(snap,at)}else{f.q--;save();bump(mi.closest('.adw')&&mi.closest('.adw').querySelector('.q'),-1,e)}}return}
  if(e.target.closest('[data-close]')){e.target.closest('dialog').close();return}
  if(e.target.tagName==='DIALOG'){e.target.close();return}
  const tr=e.target.closest('tr.has');if(tr&&(e.target.closest('.th')||e.target.closest('.nm b')||e.target.closest('.more')))openP(tr.dataset.k)});

%%TOOLS%%
/* ---------- data: built-in, then live from the rate sheet ---------- */
let filterInit=filter;
render(parse(ROWS));loadShared();
(function(){let hv=null;try{hv=sessionStorage.getItem('tq_handoff');sessionStorage.removeItem('tq_handoff')}catch(e){}
if(hv)setTimeout(()=>{openPaste();$('#pastet').value=hv.slice(0,60000);if(!$('#pmatch').disabled)$('#pmatch').click()},150)})();
(function(){let sv=null;try{sv=sessionStorage.getItem('tq_state');sessionStorage.removeItem('tq_state')}catch(e){}
if(sv)setTimeout(()=>{try{const o=restoreTQ(JSON.parse(sv));if(o){TQ=o;RUN++;$('#padd').click();setTimeout(()=>{if(cart.length&&$('#cart').open)cstep(2)},60)}}catch(e){}},150)})();
(function(){const h=location.hash;let m;if(m=h.match(/^#c=([\\w,-]+)/)){history.replaceState(null,'',location.pathname);{const f=m[1].split(',').filter(x=>document.getElementById(x)?.classList.contains('sec')).join(',');if(f)setTimeout(()=>setFilter(f),50);else toast('We could not find that category. Here is all our gear',4000)}}else if(m=h.match(/^#add=(\\w+)/)){const map={};for(const n in ITEMS)map[hc(n)]=n;history.replaceState(null,'',location.pathname);if(map[m[1]]){add(map[m[1]]);drawCart();openDlg($('#cart'))}}else if(h==='#reorder'){history.replaceState(null,'',location.pathname);setTimeout(()=>{const b=document.querySelector('[data-hist="0"]');if(b)b.click()},350)}else if(h==='#paste'){history.replaceState(null,'',location.pathname);setTimeout(()=>openPaste(),100)}else if(m=h.match(/^#q=(.+)/)){history.replaceState(null,'',location.pathname);let q=m[1];try{q=decodeURIComponent(q)}catch(e){q=q.replace(/%/g,' ')}$('#q').value=q;run()}})();
function csv(t){const out=[];let row=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}else if(c==='"')q=true;else if(c===','){row.push(f);f=''}else if(c==='\\n'){row.push(f);out.push(row);row=[];f=''}else if(c!=='\\r')f+=c}if(f||row.length){row.push(f);out.push(row)}return out}
getFeed(0).then(t=>{
  const rows=csv(t);const m=parse(rows);
  const nItems=m.sections.reduce((a,s)=>a+s.blocks.reduce((b,x)=>b+x.rows.filter(r=>r.c).length,0),0);
  if(m.sections.length<8||nItems<80||/#REF!|#N\\/A|Loading/.test(t.slice(0,4000)))return;
  {const seen=new Set();if(m.sections.some(s=>s.blocks.some(b=>b.rows.some(r=>r.c&&(seen.has(r.c[0])||!seen.add(r.c[0]))))))return}
  if(JSON.stringify(rows)===JSON.stringify(ROWS))return;
  ROWS=rows;render(m);
}).catch(()=>{});
}
</script>
</body></html>'''

TERMS = HEAD + '''<style>
.doc{max-width:1600px}.doc>*{max-width:648px}
.doc h2{font-size:20px;font-weight:600;margin:32px 0 8px}
.doc p,.doc li{font-size:15px}
.doc ul{padding-left:20px;margin:0 0 8px}.doc li{margin:4px 0}
.back{display:inline-block;margin-top:24px;font-weight:500}
.small{color:var(--mute);font-size:13px}
</style></head><body>
<header class="plate"><div class="wrap hd"><img src="%%LOGO%%" alt="Arrowhead Cinepoint logo"><div><h1>Rental terms &amp; student rates</h1><p>Arrowhead Cinepoint Audio Visual Rental · North Caloocan, Metro Manila</p></div></div></header>
<main class="wrap doc">
<a class="back" href="gear.html">← Back to gear &amp; rates</a>
<p class="small">A summary of our rental agreement. The signed rental agreement and billing statement for your job are what apply to that job.</p>

<div class="paper">
<h2>Rates and shoot days</h2>
<ul>
<li>Rates on the rate card are per shoot day, in Philippine Peso.</li>
<li>A working day is 14 hours, from call time to wrap, including setup and pack-up.</li>
<li>Each shoot day is charged at the day rate, so a 4-day shoot is 4 times the day rate. Any discount will be shown in your quote. Package pricing is available on request.</li>
<li>Students from any school get 50% off equipment rental with a valid school ID. <a href="#students">How it works</a>.</li>
<li>Your quote is based on your final gear list, shoot days and location. Confirmations by message are binding.</li>
</ul>

<h2>Operators and crew</h2>
<ul>
<li>All equipment goes out with an Arrowhead operator, unless agreed otherwise for special shoot cases.</li>
<li>Overtime beyond 14 hours is ₱200 per person per hour, billed per started hour.</li>
<li>Our crew need 8 straight hours of rest between shifts. Any shortfall in rest is billed as overtime.</li>
<li>Jobs outside Metro Manila add ₱500 per crew member per day.</li>
<li>Production provides transport, generator fuel, meals and, where needed, accommodation for our crew, plus a safe and accessible work area.</li>
</ul>

<h2>Payment</h2>
<ul>
<li>100% of the total is due on or before the payment due date. Full payment or verified proof of transfer is needed before release, unless agreed otherwise in writing.</li>
<li>There is a 3-day grace period. After it, a 2% monthly finance fee, computed daily, applies from the original due date. Repeated late payment ends credit terms.</li>
<li>No post-dated cheques. A cheque must clear before release. A returned cheque costs ₱1,500 plus bank charges.</li>
<li>If we have to collect an overdue amount, attorney's fees of 25% of the amount due, plus costs, are added.</li>
<li>A BIR-registered invoice is issued once payment clears. Our bank details are on your billing statement.</li>
</ul>

<h2>Release and use</h2>
<ul>
<li>Before release, we may ask for a valid ID, a security deposit or proof of insurance. Your details are used only for verification, billing and equipment recovery, in line with the Data Privacy Act.</li>
<li>Equipment is for the stated production only, used by competent operators. Without our written consent it may not be sub-rented, lent, moved to another production or taken outside the Philippines.</li>
</ul>

<h2>Late return</h2>
<ul>
<li>Equipment returned after the agreed time is charged the full daily rate for each day or part-day it is late.</li>
<li>Equipment not returned within 24 hours of our written demand, or within 3 days of the return date without written agreement, is treated as lost.</li>
</ul>

<h2>Loss and damage</h2>
<ul>
<li>From release until return, the renter is responsible for the equipment and liable for any loss, theft or damage, except damage caused solely by our crew.</li>
<li>Repairable damage is charged at repair cost. Loss, theft or damage beyond repair is charged at the current cost of a new equivalent. The daily rate is also charged for each day the item is out of service, up to 30 days.</li>
<li>Report theft or loss to us immediately, and to the police within 24 hours.</li>
<li>We inspect returned equipment within 48 hours. Damage found then is charged to the renter.</li>
<li>If our crew's safety advice on weather, rigging or site conditions is ignored, the renter is fully liable for any resulting loss or damage.</li>
</ul>

<h2>If equipment fails</h2>
<ul>
<li>All equipment is tested before release. If an item fails, we repair or replace it, or refund that item's rental for the affected days.</li>
<li>We are not liable for lost footage or data, delays, lost shoot days or other indirect loss. Our total liability is capped at the rental fee for the booking. Please back up your media.</li>
</ul>

<h2>Cancellation and rescheduling</h2>
<ul>
<li>24 to 72 hours before call time: 30% of the total.</li>
<li>Less than 24 hours before call time: 50%.</li>
<li>After dispatch, or a no-show: 100%.</li>
<li>One reschedule is allowed with at least 48 hours' notice. Otherwise, a reschedule counts as a cancellation.</li>
</ul>

<h2 id="students">Student rates</h2>
<ul>
<li>Students from any school get <b>50% off equipment rental</b>, for school projects, thesis films and student shorts.</li>
<li>Tick <b>"I'm a student"</b> in your gear list, then show a valid school ID when we confirm your booking.</li>
<li>The discount is on equipment. Crew, overtime and expendables are at regular rates.</li>
</ul>

<h2>Pick-up and expendables</h2>
<ul>
<li>We are based in North Caloocan, at the northern edge of Metro Manila. Please allow extra travel time for pick-up and return. We are pick-up only. You can book your own courier to collect and return the gear. Transport is not included in our rates.</li>
<li>Expendables such as tape and haze liquid are billed for what is used on the day.</li>
</ul>

<h2 id="privacy">Privacy notice</h2>
<p>Arrowhead Cinepoint Audio Visual Rental follows the Data Privacy Act of 2012 (Republic Act No. 10173).</p>
<ul>
<li><b>What we collect.</b> When you send a list from this site: your name, contact number, email, production, shoot dates and location, your gear list and notes. For students, your school. If you ask for a BIR sales invoice, we also collect your company name, company address and TIN. We do not collect payment card details on this site.</li>
<li><b>Once you confirm a booking.</b> We ask for your payment method and any billing details we still need.</li>
<li><b>Saved on your device.</b> Your gear list and the details you type are saved in your browser so you can reorder faster. Clear this site's data in your browser to remove them.</li>
<li><b>Why.</b> To prepare your quote, rental agreement and billing statement, check gear availability, assign crew, contact you about your booking, and issue official receipts and BIR forms.</li>
<li><b>Matching service.</b> When you paste a list, we may use our matching service to read lines we don't recognize. Only those lines are sent to it. Please leave out personal details.</li>\n<li><b>Visit statistics.</b> We count page views with Cloudflare Web Analytics. It sets no cookies and does not track you across sites.</li>\n<li><b>Who sees it.</b> Only the Arrowhead team handling your booking (owner, operations and equipment custodian). It is stored in our own booking system and in our Google Workspace files and email. We do not sell or share it with anyone else, except our accountant or the government when the law requires it.</li>
<li><b>How long.</b> For as long as your booking and billing are open, then only as long as tax and accounting rules require.</li>
<li><b>Your rights.</b> You can ask what we hold about you, ask us to correct it, or ask us to delete it when we no longer need it for your booking or the law. You can also file a complaint with the National Privacy Commission.</li>
<li><b>Contact.</b> Our data protection contact is Adam Dumaguin, owner, at Arrowhead Cinepoint Audio Visual Rental, B7 L30, Topaz Street, Soldier Hills III, Caloocan City, Philippines. Email <a href="mailto:adam@arrowheadcinepoint.com">adam@arrowheadcinepoint.com</a>, or message us on <a href="%%MSG%%">Messenger</a>, Viber or WhatsApp at 0916 687 6334.</li>
</ul>

<h2>Questions</h2>
<p>Message us on <a href="%%MSG%%">Messenger</a>, Viber or WhatsApp at 0916 687 6334.</p>
</div>
<a class="back" href="gear.html">← Back to gear &amp; rates</a>
</main>
%%FOOT%%
</body></html>'''

STUDENTS = HEAD + '''<style>
.doc{max-width:1600px}.doc>*{max-width:648px}.doc h2{font-size:20px;font-weight:600;margin:30px 0 8px}.doc p,.doc li{font-size:15px}.doc ul,.doc ol{padding-left:20px}.doc li{margin:5px 0}
.big{font-size:clamp(28px,5vw,44px);font-weight:600;margin:26px 0 4px;line-height:1.1}.back{display:inline-block;margin-top:24px;font-weight:500}
</style></head><body>
<header class="plate"><div class="wrap hd"><img src="%%LOGO%%" alt="Arrowhead Cinepoint logo"><div><h1>Student rates</h1><p>Arrowhead Cinepoint Audio Visual Rental · North Caloocan, Metro Manila</p></div></div></header>
<main class="wrap doc">
<a class="back" href="gear.html">← Back to gear &amp; rates</a>
<p class="big">50% off equipment rental</p>
<p>For students from any school, for school projects, thesis films and student shorts.</p>
<h2>How it works</h2>
<ol>
<li>Build your gear list on the <a href="gear.html">gear &amp; rates page</a> and tick <b>"I'm a student"</b> in your list. The list shows your student rate.</li>
<li>Add your details and send your request.</li>
<li>Show a valid school ID when we confirm your booking.</li>
</ol>
<h2>Good to know</h2>
<ul>
<li>The 50% discount is on equipment rental. Crew, overtime and expendables are at regular rates.</li>
<li>All equipment goes out with an Arrowhead operator, unless agreed otherwise.</li>
<li>Our usual <a href="terms.html">rental terms</a> apply, including payment before release.</li>
</ul>
<h2>Questions?</h2>
<p>Message us on <a href="%%MSG%%">Messenger</a>, Viber or WhatsApp at 0916 687 6334. We are happy to help you plan your shoot.</p>
<a class="back" href="gear.html">← Back to gear &amp; rates</a>
</main>
%%FOOT%%
</body></html>'''

FAQS = [
 ("What is a tech req, and how do I send mine?", 'A tech req (technical requirements) is the gear list your DP, gaffer or producer prepares for a shoot. Send yours as it is: tap <b>Paste tech req</b> on the <a href="gear.html">gear &amp; rates page</a>, paste it from Messenger, Viber, email or a doc, and we match each line to our gear and rates. You can edit the list before you send it.'),
 ("How do I get a quote?", 'Add the gear you need on the <a href="gear.html">gear &amp; rates page</a> with the + Add button, open <b>My list</b>, fill in your details, then tap <b>Send request</b>. Send your request on the site. You can also message us on Messenger. We reply with your quote.'),
 ("Why is my quote lower than the list rate?", "The rate card shows our list rates. Your quote applies package discounts, so it usually comes in lower."),
 ("Does the equipment come with an operator?", "Yes. All equipment goes out with an Arrowhead operator, unless agreed otherwise for special shoot cases. Operator and crew day rates are in the Crew section of the rate card."),
 ("What counts as a shoot day?", "A shoot day is 14 hours, from call time to wrap, including setup and pack-up. Overtime beyond 14 hours is ₱200 per person per hour, billed per started hour."),
 ("Does the quantity on the rate card mean it is free on my date?", "No. The quantity is how many we have in total. We confirm availability for your dates when we reply to your list."),
 ("Where are you, and do you deliver?", "We are based in North Caloocan, at the northern edge of Metro Manila. We are pick-up only. You can pick up from us, or book your own courier to collect and return the gear."),
 ("Do I choose the crew?", "No. We assign the crew from your gear list. Your list shows a tentative crew so you can see the cost, and we confirm the final crew in your quote. Gear like the Ronin 2, car mounts, playback, Maxi stand, jib, dolly and generators always goes out with its operator."),
 ("Do you work outside Metro Manila?", "Yes. Jobs outside Metro Manila add ₱500 per crew member per day."),
 ("Do students get a discount?", 'Yes. Students from any school get 50% off equipment rental with a valid school ID. Tick <b>"I\'m a student"</b> in your list. <a href="terms.html#students">More on student rates</a>.'),
 ("How do I pay?", "100% of the total is due on or before the payment due date, and full payment or proof of transfer is needed before release unless agreed in writing. We take bank transfer, and cheques must clear before release (no post-dated cheques). A BIR-registered invoice is issued once payment clears."),
 ("What do you need from me before release?", "We may ask for a valid ID, a security deposit or proof of insurance. Your details are used only for verification, billing and equipment recovery."),
 ("What if I need to cancel or reschedule?", "Cancelling 24 to 72 hours before call time costs 30% of the total, less than 24 hours 50%, and after dispatch or a no-show 100%. One reschedule is allowed with at least 48 hours' notice."),
 ("What if equipment fails or gets damaged?", 'All equipment is tested before release. If an item fails, we repair or replace it, or refund that item for the affected days. Loss or damage during the rental is charged to the renter. See the <a href="terms.html">rental terms</a> for details.'),
 ("Are expendables included?", "No. Expendables like tape and haze liquid are billed for what is used on the day."),
]
FAQ_G = [('Quotes and rates', [0, 1, 2, 5, 9]), ('Shoot days and crew', [4, 3, 7, 8]), ('Booking and payment', [10, 11, 12]), ('Gear and pick-up', [6, 13, 14])]
assert sorted(i for _, g in FAQ_G for i in g) == list(range(len(FAQS)))   # every question sits in one group
FAQ_HTML = HEAD + """<style>
.doc{max-width:1600px}.doc>*{max-width:648px}.back{display:inline-block;margin-top:24px;font-weight:500}
.faq details{border-bottom:1px solid var(--line);padding:4px 0}.faq summary{cursor:pointer;font-weight:600;font-size:16px;padding:14px 28px 14px 0;list-style:none;position:relative}
.faq summary::-webkit-details-marker{display:none}.faq summary::after{content:'+';position:absolute;right:4px;top:12px;font-size:20px;font-weight:500;color:var(--mute)}
.faq summary::after{transition:transform .2s cubic-bezier(.2,.8,.2,1)}.faq details[open]:not(.shut) summary::after{transform:rotate(225deg)}.faq p{margin:0 0 16px;font-size:15px;color:var(--ink)}
</style></head><body>
<header class="plate"><div class="wrap hd"><img src="%%LOGO%%" alt="Arrowhead Cinepoint logo"><div><h1>Frequently asked questions</h1><p>Arrowhead Cinepoint Audio Visual Rental · North Caloocan, Metro Manila</p></div></div></header>
<main class="wrap doc"><a class="back" href="gear.html">← Back to gear &amp; rates</a>
<div class="faqg"><div class="faq">""" + "".join(f'<section><h2>{t}</h2>' + "".join(f"<details><summary>{FAQS[i][0]}</summary><p>{FAQS[i][1]}</p></details>" for i in g) + '</section>' for t, g in FAQ_G) + """</div>
<aside class="ask"><h2>Still have a question?</h2><p>Message us, or reach us on Viber or WhatsApp at 0916 687 6334.</p><a class="btn" href="%%MSG%%">Message us on Messenger</a></aside></div>
<a class="back" href="gear.html">← Back to gear &amp; rates</a></main>
%%FOOT%%
</body></html>"""

def xlinks(cls):
    o = ''
    if CONTACT['viber']: o += f'<a class="{cls}" href="viber://chat?number=%2B{CONTACT["viber"]}">Viber</a>'
    if CONTACT['whatsapp']: o += f'<a class="{cls}" href="https://wa.me/{CONTACT["whatsapp"]}">WhatsApp</a>'
    if CONTACT['phone']: o += f'<a class="{cls}" href="tel:{CONTACT["phone"].replace(" ", "")}">Call {CONTACT["phone"]}</a>'
    return o
xsend = ''
# Viber and WhatsApp stay as contact links only; checkout focuses on the Messenger page.

def _menu_cats():
    out = []
    for r in ROWS:
        t = (r[0] if r else '').strip()
        if t and re.fullmatch(r"[A-Z][A-Z ,&']+", t) and not any(r[1:]) and t != 'HOW TO READ THIS LIST':
            nm = re.sub(r'\b\w', lambda m: m.group(0).upper(), t.lower()).replace(' And ', ' and ')
            out.append((re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', nm.lower())).strip('-'), nm))
    return out
GUIDES = [('camera-rental-manila.html', 'Camera rental'), ('cinema-lens-rental-philippines.html', 'Lens rental'), ('lighting-equipment-rental-manila.html', 'Lighting rental'),
          ('grip-equipment-rental-philippines.html', 'Grip rental'), ('gimbal-rental-manila.html', 'Gimbal rental'), ('video-village-rental-manila.html', 'Video village'),
          ('camera-crew-rental-philippines.html', 'Crew')]
def nav_html(path, work=False):
    """Header + menu drawer, the same on every page. work=True adds the Work link (home page only)."""
    p = '../' * path.count('/')
    cur = 'terms' if path.startswith('terms') else 'faq' if path.startswith('faq') else 'gear' if path.startswith('gear') else ''
    ca = lambda k: ' aria-current="page"' if k == cur else ''
    items = ([('#work', 'Work', '')] if work else []) + [(p + 'gear.html', 'Gear and rates', 'gear'), (p + 'terms.html', 'Terms and student rates', 'terms'), (p + 'faq.html', 'FAQ', 'faq'), ('%%MSG%%', 'Message us', '')]
    desk = ''.join(f'<a href="{h}"{ca(k) if k else ""}>{t}</a>' for h, t, k in items)
    _paste = '<a href="' + ('#tech-req' if work else p + 'gear.html#paste') + '" data-paste="1">Paste your tech req</a>'
    _li = lambda h, t, k: f'<a href="{h}"{ca(k) if k else ""}>{t}</a>'
    # phone menu: Gear and rates first, then the tech req paste, then the rest
    drw = ''.join(_li(*i) for i in items if i[2] == 'gear') + _paste + ''.join(_li(*i) for i in items if i[2] != 'gear')
    return (f'<header class="ah"><div class="wrap"><a class="home" href="{p or "./"}"><img src="%%LOGO%%" alt="" width="34" height="31"><span>Arrowhead Cinepoint</span></a>'
            f'<nav aria-label="Main">{desk}</nav><button class="mbtn" id="mb" aria-expanded="false" aria-controls="dr">Menu</button></div></header>'
            f'<div class="scrim" id="sc"></div><div class="drawer" id="dr" role="dialog" aria-modal="true" aria-label="Menu"><button class="mbtn x" id="mx">Close</button>{drw}</div>{MENU_JS}')
MENU_JS = """<script>(function(){var d=document.getElementById('dr'),s=document.getElementById('sc'),b=document.getElementById('mb');if(!d||!b)return;
function o(v){d.classList.toggle('open',v);s.classList.toggle('open',v);b.setAttribute('aria-expanded',v);if(v)d.querySelector('a').focus();else b.focus()}
b.onclick=function(){o(true)};document.getElementById('mx').onclick=function(){o(false)};s.onclick=function(){o(false)};
[].forEach.call(d.querySelectorAll('a'),function(a){a.addEventListener('click',function(e){if(a.dataset.paste){var t=document.getElementById('tqt');if(typeof openPaste==='function'){e.preventDefault();openPaste()}else if(t){e.preventDefault();t.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});setTimeout(function(){t.focus({preventScroll:true})},450)}}d.classList.remove('open');s.classList.remove('open');b.setAttribute('aria-expanded',false)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.classList.contains('open'))o(false)})})()</script>"""
def foot_html(path, note=''):
    """Footer, the same on every page. note goes on the first line (the gear page puts the rate card's footer text there)."""
    p = '../' * path.count('/')
    g = ''.join(f'<a href="{p}{u}">{t}</a>' for u, t in GUIDES)
    fb = html.escape(CONTACT['facebook'], quote=True)
    biz = ('<address class="biz" style="flex-basis:100%"><b>Arrowhead Cinepoint Audio Visual Rental</b><br>B7 L30, Topaz Street, Soldier Hills III, Caloocan City, Philippines<br>'
           'Call or text <a href="tel:+639166876334">0916 687 6334</a><br><a href="mailto:adam@arrowheadcinepoint.com">adam@arrowheadcinepoint.com</a>'
           + (f'<br><span id="foot" class="m">{note}</span>' if note else '') + '</address>')
    return (f'<footer class="af"><div class="wrap">{biz}'
            f'<nav class="fr" aria-label="Rental guides"><span class="m">Rental guides</span>{g}</nav>'
            f'<nav class="fr" aria-label="Site"><a href="{p}gear.html">Gear and rates</a><a href="{p}terms.html">Rental terms</a><a href="{p}terms.html#privacy">Privacy</a><a href="{p}faq.html">FAQ</a>'
            f'<a href="%%MSG%%">Messenger</a><a href="{fb}" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/arrowhead.cinepoint/" target="_blank" rel="noopener">Instagram</a></nav>'
            f'<small class="dev2">© 2026 Arrowhead Cinepoint Audio Visual Rental. All rights reserved. Website developed by Adam Dumaguin in New Zealand, 2026</small></div></footer>')
MOTION_JS = "<script>(function(){\nvar rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;\n// photos fade in as they load\nvar sel='.th img,.ci img,.card img,.cat2 img,.pic img,.wkp img,#pdi';\nfunction mark(i){if(i.complete&&i.naturalWidth)i.classList.add('ld')}\nfunction fs(i){return i.getBoundingClientRect().top<innerHeight}\nfunction prep(root){if(rm)return;(root||document).querySelectorAll(sel).forEach(function(i){if(!i.classList.contains('fi')&&!fs(i)){i.classList.add('fi');mark(i)}})}\ndocument.addEventListener('load',function(e){var t=e.target;if(t&&t.tagName==='IMG')t.classList.add('ld')},true);\nprep();new MutationObserver(function(m){m.forEach(function(r){r.addedNodes.forEach(function(n){if(n.nodeType===1){if(n.matches&&n.matches(sel)&&!n.classList.contains('fi')){if(!fs(n)){n.classList.add('fi');mark(n)}}else prep(n)}})})}).observe(document.body,{childList:true,subtree:true});\n// sections fade up on scroll (home and gear detail pages); anything already on the first screen is shown at once and never hidden\nif(!rm&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});\ndocument.querySelectorAll('main .sec2, .item').forEach(function(el){if(el.getBoundingClientRect().top<innerHeight)return;el.classList.add('rv');io.observe(el)})}\n// dialogs animate out before closing\nif(!rm&&window.HTMLDialogElement){var C=HTMLDialogElement.prototype.close;HTMLDialogElement.prototype.close=function(v){var d=this;if(!d.open||d.classList.contains('closing'))return C.call(d,v);d.classList.add('closing');setTimeout(function(){d.classList.remove('closing');C.call(d,v)},150)}}\n// details open and close animate (height only); taps during an animation reverse it\nif(!rm&&Element.prototype.animate){document.addEventListener('click',function(e){\nvar s=e.target.closest&&e.target.closest('summary');if(!s)return;\nvar d=s.parentElement;if(!d||d.tagName!=='DETAILS')return;\ne.preventDefault();\nvar st=d.offsetHeight,want=d._an?!d._want:!d.open;d._want=want;\nif(d._an){d._an.onfinish=d._an.oncancel=null;d._an.cancel()}\nd.open=false;var shut=d.offsetHeight;\nd.open=true;var full=d.offsetHeight;\nd.classList.toggle('shut',!want);d.style.overflow='hidden';\nvar a=d._an=d.animate(\n[{height:st+'px'},{height:(want?full:shut)+'px'}],\n{duration:want?220:180,easing:'cubic-bezier(.23,1,.32,1)'});\na.onfinish=function(){d._an=null;d.style.overflow='';\nd.open=want;d.classList.remove('shut')}\n})}\n})();</script>"
DEF_DESC = 'Camera, lens, lighting, grip and crew rental in Metro Manila. See day rates, build your gear list and get a quote from Arrowhead Cinepoint, North Caloocan.'
def fill(t, title, desc=DEF_DESC, path='', motion=True):
    if 'class="ah"' not in t: t = t.replace('<body>', '<body>' + nav_html(path), 1)
    t = t.replace('%%FOOTG%%', foot_html(path, 'Rates in Philippine Peso.')).replace('%%FOOT%%', foot_html(path)).replace('%%SKIN%%', open(D + 'skin.css').read())
    i = t.rfind('</body>')
    if i >= 0 and motion and MOTION_JS not in t: t = t[:i] + MOTION_JS + t[i:]
    desc, title = (html.escape(html.unescape(x), quote=False).replace('"', '&quot;') for x in (desc, title))   # names can hold quote marks
    return (t.replace('%%DESC%%', desc).replace('%%CANON%%', SITE + path).replace('%%TITLE%%', title).replace('%%SITE%%', SITE).replace('%%LOGO%%', LOGO)
             .replace('%%FONTP%%', '../' * path.count('/')).replace('%%MSG%%', CONTACT['messenger']).replace('%%UPDATED%%', UPDATED)
             .replace('%%XLINKS%%', xlinks('')).replace('%%XBTNS%%', xlinks('btn ghost')).replace('%%XSEND%%', xsend)
             .replace('%%FEED%%', FEED_ID)
             .replace('%%CONTACT%%', json.dumps(CONTACT))
             .replace('%%PH%%', json.dumps(PH, ensure_ascii=False).replace('</', '<\\/'))
             .replace('%%TOOLS%%', ''.join(open(D + f).read() + '\n' for f in ('matcher_web.js', 'paste_web.js', 'tools_js.txt'))).replace('%%ROWS%%', json.dumps(ROWS, ensure_ascii=False).replace('</', '<\\/')))

open(D + 'web/gear.html', 'w').write(fill(INDEX, 'Film equipment rental rates · Arrowhead Cinepoint', 'Day rates for cameras, cinema lens sets, LED lighting, grip, car rigs and crew. Build your list and get a quote from Arrowhead Cinepoint, Metro Manila.', 'gear.html'))
open(D + 'web/faq.html', 'w').write(fill(FAQ_HTML, 'FAQ · Arrowhead Cinepoint', 'Answers about renting gear from Arrowhead Cinepoint: quotes, payment, pick-up, crew, student rates and more.', 'faq.html'))
open(D + 'web/terms.html', 'w').write(fill(TERMS, 'Rental terms and student rates · Arrowhead Cinepoint', 'Rental terms of Arrowhead Cinepoint Audio Visual Rental, plus 50% student rates on equipment with a valid school ID.', 'terms.html'))
open(D + 'web/students.html', 'w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Student rates</title><meta http-equiv="refresh" content="0; url=terms.html#students"><link rel="canonical" href="terms.html#students"></head><body><a href="terms.html#students">Student rates</a></body></html>')
print('ok', len(PH), len(ROWS))
