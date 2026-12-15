#!/bin/bash
# make-private-overlay.sh: run ONCE on the machine that already has the patched pipeline (the original box).
# Creates a PRIVATE tarball with everything that must not be public: patches against YOUR pristine copy of the paid pack,
# the private prompt templates, and the library images/ambience audio. Carry that tarball to other agents yourself
# (private storage / scp). NEVER commit it or upload it to a public place: it contains material derived from the paid pack.
#   PACK_DIR=<pristine pack> PATCHED_ROOT=<old pipeline folder with ugc/ joget/ lib/> bash scripts/make-private-overlay.sh [out.tgz]
set -euo pipefail
cd "$(dirname "$0")/.."; REPO=$(pwd)
: "${PACK_DIR:?set PACK_DIR to the pristine pack}"; : "${PATCHED_ROOT:?set PATCHED_ROOT to the folder holding the patched ugc/ and joget/}"
OUT=${1:-$HOME/affiliate-private-overlay.tgz}
case "$(readlink -f "$OUT")" in "$REPO"/*) echo "refusing to write the overlay inside the repo: $OUT" >&2; exit 1;; esac
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; mkdir -p "$T/pristine" "$T/ov/prompts"
python3 scripts/unpack_pack.py "$PACK_DIR" "$T/pristine" >/dev/null
for rec in ugc joget; do
  : > "$T/ov/pack-$rec.patch"
  for sub in alat templat; do
    [ -d "$T/pristine/$rec/$sub" ] || continue
    (cd "$T/pristine/$rec" && find "$sub" -type f | sort) | while read -r rel; do
      new="$PATCHED_ROOT/$rec/$rel"
      [ -f "$new" ] || continue
      cmp -s "$T/pristine/$rec/$rel" "$new" || diff -u --label "a/$rel" --label "b/$rel" "$T/pristine/$rec/$rel" "$new" >> "$T/ov/pack-$rec.patch" || true
    done
  done
  echo "pack-$rec.patch: $(grep -c '^+++ ' "$T/ov/pack-$rec.patch") file(s) patched"
done
cp "$PATCHED_ROOT"/lib/prompts/*.tmpl "$T/ov/prompts/"
(cd "$PATCHED_ROOT" && find lib/characters lib/locations -type f \( -name '*.png' -o -name '*.mp3' \) -print0 | tar --null -czf "$T/ov/lib-assets.tgz" -T -)
tar -C "$T/ov" -czf "$OUT" . && chmod 600 "$OUT"
echo "private overlay written: $OUT ($(du -h "$OUT" | cut -f1)). Keep it PRIVATE."
