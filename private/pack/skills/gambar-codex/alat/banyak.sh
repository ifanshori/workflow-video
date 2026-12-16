#!/bin/bash
# Jalankan banyak set sekaligus.
#
#   banyak.sh <daftar.tsv> [paralel=4]
#
# daftar.tsv: satu baris per set:  <folder-keluar><TAB><berkas-prompt>
# Set yang foldernya sudah berisi PNG dilewati, jadi aman diulang sesudah gagal.
# Ringkasan per set ditulis ke <folder>/.hasil dan dicetak di akhir.
set -uo pipefail
LIST="${1:?daftar.tsv}"; PAR="${2:-4}"
HERE="$(cd "$(dirname "$0")" && pwd)"

run() {
  local out="$1" prompt="$2"
  mkdir -p "$out"
  if ls "$out"/*.png >/dev/null 2>&1; then echo "LEWAT (sudah ada) $out"; return; fi
  "$HERE/gambar.sh" "$out" "$prompt" > "$out/.hasil" 2>&1
  tail -1 "$out/.hasil"
}

while IFS=$'\t' read -r out prompt; do
  [ -z "${out:-}" ] && continue
  while [ "$(jobs -rp | wc -l | tr -d ' ')" -ge "$PAR" ]; do sleep 2; done
  run "$out" "$prompt" &
done < <(tr -d '\r' < "$LIST")
wait
