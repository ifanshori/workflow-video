#!/bin/bash
# doctor.sh: FREE, read-only environment check. Never prints secret values (only "set"/"missing").
#   bin/doctor.sh            offline checks: pack, env vars, ssh key, tools, python deps
#   bin/doctor.sh --online   also read-only API checks (vast.ai credit + instance list, ElevenLabs quota). Costs nothing.
cd "$(dirname "$0")/.." || exit 1
FAIL=0; WARN=0
ok()   { echo "  OK    $*"; }
bad()  { echo "  FAIL  $*"; FAIL=$((FAIL+1)); }
warn() { echo "  WARN  $*"; WARN=$((WARN+1)); }
if [ -x .venv/bin/python ]; then PY=.venv/bin/python; else PY=python3; fi

echo "[recipe pack]  (paid pack, NOT in this repo: see docs/PACK-OVERLAY.md)"
if [ -n "$PACK_DIR" ] && [ -e "$PACK_DIR" ]; then ok "PACK_DIR is set and exists"; elif [ -e private/Paket-Komplit-OpikPun-AI-v2.6.4.zip ]; then ok "pack found in private/ (used by prepare-pack.sh)"; else warn "PACK_DIR not set or not found (only needed to (re)build .pack/)"; fi
need=(ugc/alat/vast.py ugc/alat/jaga-pod.py ugc/alat/pasang-pod.sh ugc/alat/pasca.py ugc/alat/rakit.py ugc/alat/kirim.py ugc/alat/ambil.py
      ugc/alat/suara.py ugc/alat/potong-kunci.py ugc/alat/jaga.sh ugc/alat/tunel.sh ugc/alat/tahan.sh ugc/templat/teks.ass
      joget/alat/vast.py joget/alat/pasang-pod.sh joget/alat/pasca.py joget/alat/siapkan-penuntun.sh joget/alat/kirim-tara.py)
miss=0; for f in "${need[@]}"; do [ -f ".pack/$f" ] || { miss=$((miss+1)); echo "        missing .pack/$f"; }; done
[ $miss = 0 ] && ok "working copy .pack/ complete (${#need[@]} files)" || bad "$miss file(s) missing in .pack/ -> run: bash scripts/prepare-pack.sh"
ls .pack/ugc/fonts/*.ttf >/dev/null 2>&1 && ok "fonts (Lato)" || bad ".pack/ugc/fonts/*.ttf missing -> bash scripts/prepare-pack.sh"
for pair in "ugc/alat/vast.py:--max-horas" "ugc/alat/jaga-pod.py:max-horas" "ugc/alat/pasang-pod.sh:MODELS" "ugc/alat/pasca.py:lokal" "joget/alat/vast.py:--max-horas" "joget/alat/pasca.py:lokal"; do
  f=${pair%%:*}; n=${pair#*:}
  if [ -f ".pack/$f" ]; then grep -q -- "$n" ".pack/$f" && ok "overlay feature '$n' in $f" || bad "$f not patched (no '$n'): apply the private overlay, see docs/PACK-OVERLAY.md"; fi
done
for t in ugc-shot.tmpl joget.tmpl; do
  if [ -f "lib/prompts/$t" ] || { [ -n "$PROMPT_TEMPLATES_DIR" ] && [ -f "$PROMPT_TEMPLATES_DIR/$t" ]; }; then ok "prompt template $t"; else bad "prompt template $t missing (private file, see lib/prompts/README.md)"; fi
done
n_img=$(find lib/characters lib/locations -name '*.png' 2>/dev/null | wc -l)
[ "$n_img" -gt 0 ] && ok "library images: $n_img png" || warn "library has no images yet (character faces/outfits, location plates): see docs/LIBRARY.md"

echo "[env]  (values are never printed)"
for v in VAST_API_KEY ELEVENLABS_API_KEY; do
  if [ -n "$(printenv $v)" ]; then ok "$v is set"; else bad "$v is not set (save it as an env secret, never in a file)"; fi
done
[ -f .env ] && warn ".env file exists in the repo dir: it is git-ignored, but prefer real env secrets"
[ -f ~/.vast_api_key ] && warn "~/.vast_api_key exists: vast.py reads it before the env var; keep it private (chmod 600)"

echo "[ssh]"
if [ -f ~/.ssh/id_ed25519.pub ] || [ -f ~/.ssh/id_rsa.pub ]; then ok "ssh public key present (register once: python3 .pack/ugc/alat/vast.py kunci-ssh)"; else bad "no ssh key: ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519"; fi

echo "[tools]"
for c in python3 ffmpeg ffprobe ssh scp curl git tar patch unzip; do command -v $c >/dev/null && ok $c || bad "$c not installed (bash scripts/bootstrap.sh)"; done
for c in aria2c rsync vastai; do command -v $c >/dev/null && ok $c || warn "$c not installed (bash scripts/bootstrap.sh)"; done
ffmpeg -hide_banner -filters 2>/dev/null | grep -qE " ass " && ok "ffmpeg has libass (subtitles)" || bad "ffmpeg without libass"
[ -x .venv/bin/python ] && ok ".venv present" || bad ".venv missing (bash scripts/bootstrap.sh)"
$PY -c "import yaml, numpy, cv2, PIL" 2>/dev/null && ok "python deps (yaml, numpy, cv2, PIL)" || bad "python deps missing (bash scripts/bootstrap.sh)"
$PY -c "import torch, transformers" 2>/dev/null && ok "local QA fallback (torch+transformers)" || warn "torch/transformers not installed: QA runs on the pod anyway; the local fallback needs 'bash scripts/bootstrap.sh --with-qa'"

if [ "$1" = "--online" ]; then
  echo "[vast.ai] (read-only)"
  if [ -f .pack/ugc/alat/vast.py ]; then (cd .pack/ugc && python3 alat/vast.py cek; python3 alat/vast.py daftar); else bad "vast.py not available"; fi
  echo "[ElevenLabs] (read-only)"
  python3 - <<'PYEOF'
import os, json, urllib.request, time
K = os.environ.get("ELEVENLABS_API_KEY", "")
def g(p):
    return json.loads(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io" + p, headers={"xi-api-key": K}), timeout=30).read().decode())
try:
    s = g("/v1/user/subscription")
    print("  tier", s.get("tier"), "| used", s.get("character_count"), "/", s.get("character_limit"), "| reset", time.strftime("%Y-%m-%d", time.gmtime(s.get("next_character_count_reset_unix", 0))))
    ids = {m["model_id"] for m in g("/v1/models")}
    for m in ("eleven_v3", "eleven_v4", "eleven_v4_turbo"): print("  model", m, "available" if m in ids else "NOT available")
except Exception as e:
    print("  FAIL ElevenLabs check:", type(e).__name__)
PYEOF
else
  echo "[online checks skipped] run: bin/doctor.sh --online"
fi
echo; echo "doctor: $FAIL FAIL, $WARN WARN"; [ $FAIL = 0 ]
