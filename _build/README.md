# Site build scripts

Used by .github/workflows/rebuild.yml to rebuild the gear pages from the rate card. Not part of the public site.

## matcher_web.js
Generated from the Arrowhead Dispatch matcher (matcher.js + matcher-app.js). Do not hand-edit; regenerate it when Dispatch changes. Never put answer keys or client lists in this repo.

## Home thumbnails
gen_home.py makes small copies of photos with Pillow into photos/t128 and photos/t560 on each build (falls back to the original).
