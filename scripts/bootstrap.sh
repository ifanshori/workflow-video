#!/bin/bash
# bootstrap.sh: idempotent install of everything this repo needs on a fresh Linux box (Debian/Ubuntu apt; other distros: install the same tools by hand).
#   bash scripts/bootstrap.sh              base: ffmpeg (libass), aria2, rsync, patch, unzip, openssh-client, python venv + deps, vastai CLI
#   bash scripts/bootstrap.sh --with-qa    also torch(CPU)+transformers for the local QA fallback (QA normally runs on the GPU pod; ~1 GB)
# Safe to re-run. Installs nothing paid, calls no API, reads/writes no secrets.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
WITH_QA=0; [ "${1:-}" = "--with-qa" ] && WITH_QA=1
say() { echo "[bootstrap] $*"; }
SUDO=""; [ "$(id -u)" != 0 ] && command -v sudo >/dev/null && SUDO="sudo -n"

# 1. system packages
PKGS="ffmpeg aria2 rsync patch unzip curl git openssh-client python3 python3-venv python3-pip"
if command -v apt-get >/dev/null; then
  missing=""; for p in $PKGS; do dpkg -s "$p" >/dev/null 2>&1 || missing="$missing $p"; done
  if [ -n "$missing" ]; then
    say "apt: installing:$missing"
    $SUDO apt-get update -qq && DEBIAN_FRONTEND=noninteractive $SUDO apt-get install -y -qq $missing || say "WARNING: apt install failed (need root/sudo?). Install by hand:$missing"
  else say "apt packages already present"; fi
else
  say "no apt-get: install by hand: ffmpeg(with libass) aria2 rsync patch unzip curl git openssh-client python3 python3-venv"
fi

# 2. python venv + deps
if [ ! -x .venv/bin/python ]; then say "creating .venv"; python3 -m venv .venv || { say "ERROR: python3 -m venv failed (apt install python3-venv)"; exit 1; }; fi
.venv/bin/python -m pip install -q --upgrade pip
.venv/bin/python -m pip install -q -r requirements.txt && say "python deps OK" || { say "ERROR: pip install failed"; exit 1; }
if [ $WITH_QA = 1 ]; then
  .venv/bin/python -m pip install -q -r requirements-qa.txt && say "QA deps (torch cpu + transformers) OK" || say "WARNING: QA deps failed"
fi

# 3. vast.ai CLI (optional convenience; the pipeline itself talks to the REST API through the pack's vast.py)
command -v vastai >/dev/null || [ -x .venv/bin/vastai ] || .venv/bin/python -m pip install -q vastai || say "WARNING: vastai CLI not installed (optional)"

# 4. checks
FLT=$(ffmpeg -hide_banner -filters 2>/dev/null); echo "$FLT" | grep -qE " ass " && say "ffmpeg libass OK" || say "WARNING: ffmpeg has no libass (needed for subtitles)"
command -v aria2c >/dev/null && say "aria2c OK" || say "WARNING: aria2c missing"
say "done. Next: set VAST_API_KEY / ELEVENLABS_API_KEY as env secrets, then: bash scripts/prepare-pack.sh ; bin/doctor.sh"
