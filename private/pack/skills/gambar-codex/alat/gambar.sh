#!/bin/bash
# Bikin gambar lewat Codex CLI dengan model gpt-6.2-sol: SELALU model yang diminta, tidak pernah Astra.
#
#   gambar.sh <folder-keluar> <berkas-prompt | "prompt langsung">
#   CODEX_IMAGE_MODEL=gpt-6-sol gambar.sh ...   # kalau sengaja mau model lain
#
# Prompt boleh meminta beberapa gambar sekaligus (mis. lima foto dari rumah yang
# sama): Codex menamai berkasnya sesuai yang diminta di prompt. Sesudah jalan,
# skrip ini MEMERIKSA:
#   1. log sesi Codex: kalau ada model lain selain $MODEL yang terpakai → galat;
#   2. tiap PNG di folder keluar harus identik dengan gambar yang dibuat SESI INI
#      (~/.codex/generated_images/<sesi>/). Terukur 24 Sep 2026: dua set jalan
#      bersamaan, gerbang villa berisi foto gerobak bakso dari sesi sebelah.
set -uo pipefail
MODEL="${CODEX_IMAGE_MODEL:-gpt-6.2-sol}"
OUT="${1:?folder keluar}"; SRC="${2:?prompt}"
mkdir -p "$OUT"
OUT_ABS="$(cd "$OUT" && pwd)"
if [ -f "$SRC" ]; then PROMPT=$(cat "$SRC"); else PROMPT="$SRC"; fi

RULES="Use your image generation tool. Save every image you make into the current directory as PNG, using exactly the file names requested below (if none are requested, name them 1.png, 2.png, ...). Do not edit, crop, or post-process the images. Do not create any other files. Do not do anything else.

"
MULAI="$OUT/.mulai-$$"; : > "$MULAI"
# PNG yang sudah ada sebelum jalan (acuan-*.png dll.): tidak ikut diperiksa asal-usulnya.
LAMA=$(for f in "$OUT"/*.png; do [ -f "$f" ] && echo "$(basename "$f") $({ md5 -q "$f" 2>/dev/null || md5sum "$f" | cut -d" " -f1; })"; done)
LOG="$OUT/.codex-$(date +%s).log"
codex exec -m "$MODEL" --skip-git-repo-check -s workspace-write -C "$OUT" "$RULES$PROMPT" </dev/null >"$LOG" 2>&1
RC=$?

# Sesi: dari log; kalau barisnya tidak ada, dari berkas rollout yang dibuat sesudah
# skrip mulai dan menyebut folder keluar ini (dulu melapor GAGAL padahal gambarnya benar).
SID=$(grep -m1 -oE 'session id: [0-9a-f-]+' "$LOG" | awk '{print $3}')
if [ -n "$SID" ]; then
  ROLL=$(grep -rl "$SID" ~/.codex/sessions 2>/dev/null | head -1)
else
  ROLL=$(find ~/.codex/sessions -name 'rollout-*.jsonl' -newer "$MULAI" -print0 2>/dev/null | xargs -0 grep -l "$OUT_ABS" 2>/dev/null | head -1)
  SID=$(basename "${ROLL:-x}" .jsonl | grep -oE '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')
fi
rm -f "$MULAI"
if [ -z "$SID" ] || [ -z "$ROLL" ]; then echo "GAGAL: sesi Codex tidak ketemu (rc=$RC). Log: $LOG"; exit 2; fi

USED=$(grep -oE '"model":"[^"]+"' "$ROLL" | sort -u | sed 's/"model":"//;s/"//' | tr '\n' ' ')
if [ "$(echo $USED)" != "$MODEL" ]; then
  echo "GAGAL: model yang terpakai [$USED], bukan $MODEL. Gambar tidak dipercaya. Log: $LOG"; exit 3
fi

# Jaga-jaga: kalau Codex lupa menyalin, ambil dari folder gambarnya sendiri.
GEN=~/.codex/generated_images/$SID
if [ -d "$GEN" ] && [ -z "$(ls "$OUT"/*.png 2>/dev/null)" ]; then
  i=1; for f in $(ls -tr "$GEN"/*.png); do cp "$f" "$OUT/$i.png"; i=$((i+1)); done
fi

# Tiap PNG yang baru atau berubah harus berasal dari sesi ini.
if [ -d "$GEN" ]; then
  SAH=$(for f in "$GEN"/*.png; do { md5 -q "$f" 2>/dev/null || md5sum "$f" | cut -d" " -f1; }; done 2>/dev/null)
  ASING=""
  for f in "$OUT"/*.png; do
    [ -f "$f" ] || continue
    h=$({ md5 -q "$f" 2>/dev/null || md5sum "$f" | cut -d" " -f1; })
    echo "$LAMA" | grep -qx "$(basename "$f") $h" && continue
    echo "$SAH" | grep -qx "$h" || ASING="$ASING $(basename "$f")"
  done
  if [ -n "$ASING" ]; then
    echo "GAGAL: berkas ini TIDAK dibuat sesi $SID (tertukar dari sesi lain):$ASING. Log: $LOG"; exit 4
  fi
fi

N=$(ls "$OUT"/*.png 2>/dev/null | wc -l | tr -d ' ')
echo "OK model=$MODEL sesi=$SID gambar=$N folder=$OUT"
exit 0
