#!/usr/bin/env bash
# Rebuild the README art in ../assets from these sources.
#
#   cd art && ./build.sh        (needs node, python 3, curl)
#
# Everything downloaded or generated goes to art/.cache (gitignored):
# Archivo (SIL OFL, google/fonts), the d3-geo + world-atlas packages, and the
# land grids rasterised from Natural Earth (public domain).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .cache

if [ ! -f .cache/Archivo.ttf ]; then
  curl -fsSL -o .cache/Archivo.ttf \
    "https://github.com/google/fonts/raw/main/ofl/archivo/Archivo%5Bwdth%2Cwght%5D.ttf"
fi
[ -d node_modules ] || npm install --silent --no-fund --no-audit
python -m pip install --quiet -r requirements.txt

# Orthographic view centred on 48E 8N: Europe and the Gulf sit high on the disc.
# The grid step sets the dot spacing (desktop ~4.6px, mobile ~6.5px).
node gen_land.mjs 48 8 0 0.0065 .cache/land_48_8.json
node gen_land.mjs 48 8 0 0.0072 .cache/land_48_8_m.json

python build_hero.py ../assets
python build_parts.py ../assets
