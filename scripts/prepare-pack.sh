#!/bin/bash
# prepare-pack.sh: build the private working copy .pack/ (git-ignored) from the paid recipe pack (bundled in private/ in this private repo).
#   export PACK_DIR=/path/to/Paket-Komplit-OpikPun-AI-v2.6.4      # unzipped folder (or the .zip)
#   export PACK_OVERLAY=/path/to/affiliate-private-overlay.tgz     # optional: private patches/templates/library images (see docs/PACK-OVERLAY.md)
#   bash scripts/prepare-pack.sh
# Also installs ALL recipes of BOTH engines (cepat-pi-h3, kualitas-prism) into .pack/<engine>/<recipe>/ plus .pack/skills/,
# .pack/BACA-DULU.txt and .pack/NOTICE.txt (pristine pack copies, not patched). Only .pack/ugc and .pack/joget are used by bin/batch.sh.
# Idempotent: code files in .pack/ are rebuilt from the pristine pack each time; runtime dirs (state/, mentah/, ...) are kept.
set -euo pipefail
cd "$(dirname "$0")/.."; ROOT=$(pwd)
say() { echo "[prepare-pack] $*"; }
die() { echo "[prepare-pack] ERROR: $*" >&2; exit 1; }
[ -z "${PACK_DIR:-}" ] && [ -e private/Paket-Komplit-OpikPun-AI-v2.6.4.zip ] && PACK_DIR=private/Paket-Komplit-OpikPun-AI-v2.6.4.zip
[ -z "${PACK_OVERLAY:-}" ] && [ -e private/affiliate-private-overlay.tgz ] && PACK_OVERLAY=private/affiliate-private-overlay.tgz
[ -n "${PACK_DIR:-}" ] || die "PACK_DIR is not set. The paid recipe pack is not in this repo: export PACK_DIR=<your unzipped pack folder or .zip> (docs/SETUP-AGENT.md step 5)."
[ -e "$PACK_DIR" ] || die "PACK_DIR=$PACK_DIR does not exist."
PY=python3; [ -x .venv/bin/python ] && PY=.venv/bin/python
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT

say "1/5 unpacking the pack's embedded tool files (cepat-pi-h3 engine: 6-ugc + 4-joget for the batch pipeline)"
say "    + installing the whole pack (both engines x 7 recipes, skills, BACA-DULU, NOTICE) into .pack/"
$PY scripts/unpack_pack.py "$PACK_DIR" "$T/w" --all "$ROOT/.pack" || die "could not install the full pack into .pack/"

OV=""
if [ -n "${PACK_OVERLAY:-}" ]; then OV=$PACK_OVERLAY; elif [ -e private-overlay ]; then OV=private-overlay; elif ls ./affiliate-private-overlay*.tgz >/dev/null 2>&1; then OV=$(ls ./affiliate-private-overlay*.tgz | head -1); fi
if [ -n "$OV" ]; then
  if [ -d "$OV" ]; then OVD=$OV; else mkdir -p "$T/ov"; tar -C "$T/ov" -xzf "$OV"; OVD=$T/ov; fi
  say "2/5 applying private overlay from $OV"
  for rec in ugc joget; do
    [ -f "$OVD/pack-$rec.patch" ] && { patch -p1 -s -d "$T/w/$rec" < "$OVD/pack-$rec.patch" || die "overlay patch for $rec does not apply (different pack version?)"; say "   patched $rec"; }
  done
  if [ -d "$OVD/prompts" ]; then mkdir -p lib/prompts; cp "$OVD"/prompts/*.tmpl lib/prompts/ 2>/dev/null && say "   prompt templates installed into lib/prompts/ (git-ignored)"; fi
  if [ -f "$OVD/lib-assets.tgz" ]; then tar -C "$ROOT" -xzf "$OVD/lib-assets.tgz" && say "   library images/ambience installed into lib/ (git-ignored)"; fi
else
  say "2/5 NO private overlay found: the pack stays unpatched; bin/doctor.sh will FAIL until the overlay is applied or re-created (docs/PACK-OVERLAY.md)"
fi

say "3/5 installing own tools (tools/*.sh) next to the pack scripts"
for rec in ugc joget; do mkdir -p "$T/w/$rec/alat" "$T/w/$rec/state"; cp tools/*.sh "$T/w/$rec/alat/"; done

say "4/5 writing .pack/"
mkdir -p .pack/ugc .pack/joget
cp -a "$T/w/ugc/." .pack/ugc/; cp -a "$T/w/joget/." .pack/joget/
chmod +x .pack/*/alat/*.sh .pack/*/alat/*.py 2>/dev/null || true
chmod +x .pack/*/*/alat/*.sh .pack/*/*/alat/*.py .pack/skills/*/alat/*.sh 2>/dev/null || true

say "5/5 fonts (Lato, SIL OFL) for burned-in captions"
mkdir -p .pack/ugc/fonts
for f in Lato-Bold.ttf Lato-Black.ttf; do
  [ -s ".pack/ugc/fonts/$f" ] || curl -fsSL -o ".pack/ugc/fonts/$f" "https://raw.githubusercontent.com/google/fonts/main/ofl/lato/$f" || say "WARNING: could not download $f (put any Lato *.ttf into .pack/ugc/fonts/)"
done
mkdir -p .pack/joget/fonts; cp -n .pack/ugc/fonts/*.ttf .pack/joget/fonts/ 2>/dev/null || true
say "done. Check: bin/doctor.sh"
