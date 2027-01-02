"""Rebuild arrowheadcinepoint.com from the live rate card.

Run by .github/workflows/rebuild.yml. Fetches the public price list from Arrowhead Dispatch (Google "web" tab as fallback),
and if the rate card changed (or FORCE=1), regenerates every page and copies
the output to the site root. Photos are read from, and preview cards written to,
the site's photos/ folder.
"""
import csv, io, json, os, shutil, subprocess, sys, urllib.request

B = os.path.dirname(os.path.abspath(__file__))          # _build/
ROOT = os.path.dirname(B)                                 # site root
# The price list now comes from Arrowhead Dispatch (the app is the master of the rate card).
# The Google sheet stays as a fallback while it is kept as a backup.
FEEDS = ['https://ops.arrowheadcinepoint.com/rates.csv',
         'https://docs.google.com/spreadsheets/d/1HCFDMZSZoKRnO9D4_hnoIUbN78VPEn457L9GnopXOQg/gviz/tq?tqx=out:csv&headers=0&sheet=web']

def good(rows):
    return len(rows) >= 50 and any('RATE CARD' in ' '.join(r).upper() for r in rows[:5])

rows = None
if os.environ.get('FEED_FILE'):
    rows = list(csv.reader(io.StringIO(open(os.environ['FEED_FILE']).read())))
else:
    for url in FEEDS:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 arrowhead-rebuild'})
            got = list(csv.reader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode('utf-8'))))
        except Exception as e:
            print('Could not read %s: %s' % (url, e)); continue
        if good(got):
            print('Prices from %s' % url); rows = got; break
        print('%s did not look like the price list, trying the next source.' % url)
if not rows or not good(rows):
    sys.exit('No price list could be read; keeping the last good prices, not rebuilding.')
# Wording kept on the website whichever source the price list came from (Dispatch is the master and is not changed from here)
_FIX = [('Overtime is \u20b1200 per hour,', 'Overtime is \u20b1200 per person per hour,'),
        ('add your dates, then send it to our Messenger page.', 'add your dates, then tap Send request.')]
def _fx(t):
    for a, b in _FIX: t = t.replace(a, b)
    return t
rows = [[_fx(c) for c in r] for r in rows]
fp = os.path.join(B, 'feed.json')
old = json.load(open(fp)) if os.path.exists(fp) else None
if old == rows and os.environ.get('FORCE') != '1':
    print('Rate card unchanged.'); sys.exit(0)
# Two items with the same name would share one price on the site, so stop and say which ones
_n = [r[0].strip() for r in rows if len(r) > 4 and r[0].strip() and any('₱' in c for c in r[2:6])]
_dup = sorted({x for x in _n if _n.count(x) > 1})
if _dup:
    sys.exit('Not updated: the rate card has more than one item named ' + ', '.join('"%s"' % x for x in _dup) + '. Give each item its own name.')
json.dump(rows, open(fp, 'w'), ensure_ascii=False)

web = os.path.join(B, 'web')
if os.path.islink(web) or os.path.isfile(web): os.remove(web)
shutil.rmtree(web, ignore_errors=True)
os.makedirs(os.path.join(web, 'gear'))
os.symlink(os.path.join(ROOT, 'photos'), os.path.join(web, 'photos'))
for f in ('og-pick-gear-online.png', 'favicon.png', 'apple-touch-icon.png'):
    if os.path.exists(os.path.join(ROOT, f)): shutil.copy(os.path.join(ROOT, f), web)
subprocess.check_call([sys.executable, os.path.join(B, 'gen_home.py')], env=dict(os.environ, AH_DIR=B + '/'))

# Minify inline scripts and styles (whitespace and comments only; nothing is renamed). Any page that fails keeps its readable version.
sys.path.insert(0, B)
try:
    import re, rjsmin, rcssmin
    def _js(m):
        if re.search(r'type\s*=\s*["\'](?!text/javascript|module)', m.group(1)) or ' src=' in m.group(1): return m.group(0)
        return '<script%s>%s</script>' % (m.group(1), rjsmin.jsmin(m.group(2)))
    for dp, dn, fn in os.walk(web):
        if os.path.islink(dp): continue
        for f in fn:
            if not f.endswith('.html'): continue
            p = os.path.join(dp, f)
            try:
                t = open(p, encoding='utf-8').read()
                t = re.sub(r'<script([^>]*)>(.*?)</script>', _js, t, flags=re.S)
                t = re.sub(r'<style([^>]*)>(.*?)</style>', lambda m: '<style%s>%s</style>' % (m.group(1), rcssmin.cssmin(m.group(2))), t, flags=re.S)
                open(p, 'w', encoding='utf-8').write(t)
            except Exception as e:
                print('Not minified %s: %s' % (f, e))
except ImportError as e:
    print('Minifier missing, publishing readable pages:', e)

n = 0
for dp, dn, fn in os.walk(web):
    if os.path.islink(dp): continue
    dn[:] = [d for d in dn if not os.path.islink(os.path.join(dp, d))]
    for f in fn:
        src = os.path.join(dp, f); rel = os.path.relpath(src, web)
        if f.endswith(('.html', '.xml', '.txt')) or f == 'tq-live.js':
            dst = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(src, dst); n += 1
# remove gear pages for items no longer on the rate card
gone = set(os.listdir(os.path.join(ROOT, 'gear'))) - set(os.listdir(os.path.join(web, 'gear')))
for f in gone:
    if f.endswith('.html'): os.remove(os.path.join(ROOT, 'gear', f)); print('Removed gear/' + f)
shutil.rmtree(web, ignore_errors=True)
print('Rebuilt %d pages.' % n)
