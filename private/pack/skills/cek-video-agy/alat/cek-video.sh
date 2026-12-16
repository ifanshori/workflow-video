#!/bin/bash
# cek-video.sh: nilai SATU klip video AI lewat Gemini di Antigravity CLI (agy), dua kali tonton:
#   A. kecepatan asli + suara  -> omongan, alur cerita, shot/kamera, kesan AI slop
#   B. diperlambat 4x tanpa suara, detik asli tercetak di gambar -> anatomi, latar, gerak
# Hasil: folder cek-<nama>/ di samping video: a-cerita.md, b-anatomi.md, hasil.json (gabungan), lembar.jpg (cek silang).
#
# Pakai:  bash cek-video.sh <video.mp4> <maksud.txt>
#   maksud.txt = yang DIMINTA untuk klip itu: isi prompt/naskahnya, atau tulisan biasa (adegan, urutan aksi, dialog persis
#                beserta detiknya, bingkai, apa yang memang disengaja). Tanpa ini Gemini menebak, dan tebakannya tidak berguna.
# Pilihan lewat variabel: AGY=/jalur/agy  MODEL=gemini-4-argon-high  LAMBAT=4  BATAS=900 (detik per tonton)
set -euo pipefail
[ $# -ge 2 ] || { echo "pakai: bash cek-video.sh <video.mp4> <maksud.txt>"; exit 1; }
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
V="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; M="$2"
[ -f "$V" ] || { echo "GAGAL: video tidak ada: $V"; exit 1; }
[ -f "$M" ] || { echo "GAGAL: berkas maksud tidak ada: $M"; exit 1; }
AGY=${AGY:-agy}; MODEL=${MODEL:-gemini-4-argon-high}; LAMBAT=${LAMBAT:-4}; BATAS=${BATAS:-900}
command -v "$AGY" >/dev/null || { echo "GAGAL: agy tidak ditemukan. Pasang Antigravity CLI lalu login (lihat SKILL.md §1)"; exit 1; }
command -v ffmpeg >/dev/null || { echo "GAGAL: ffmpeg tidak ada"; exit 1; }
D="$(dirname "$V")"; N="$(basename "${V%.*}")"; K="$D/cek-$N"
[ -e "$K" ] && K="$K-$(date +%H%M%S)"      # hasil lama tidak ditimpa
mkdir -p "$K"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")

# B: salinan diperlambat, tanpa suara. Detik ASLI dicetak di pojok (agy mencuplik ±1 frame/detik; 4x lebih lambat = ±4 frame
# per detik video asli, cukup untuk jari yang melebur sesaat). Kalau ffmpeg-mu tidak punya drawtext, dibuat tanpa cetakan.
CAT="Detik asli tercetak di pojok kiri atas gambar (format jam:menit:detik.milidetik); pakai detik ASLI itu di jawabanmu, bukan detik pemutaran."
if ! ffmpeg -v error -y -i "$V" -an -vf "drawtext=text='%{pts\:hms}':x=12:y=12:fontsize=h/28:fontcolor=white:box=1:boxcolor=black@0.6,setpts=${LAMBAT}*PTS" \
     -r 24 -c:v libx264 -crf 20 -pix_fmt yuv420p "$K/lambat.mp4" 2>"$K/ffmpeg.log"; then
  ffmpeg -v error -y -i "$V" -an -vf "setpts=${LAMBAT}*PTS" -r 24 -c:v libx264 -crf 20 -pix_fmt yuv420p "$K/lambat.mp4"
  CAT="Detik asli TIDAK tercetak: bagi detik pemutaran dengan ${LAMBAT} dan tulis detik asli itu di jawabanmu."
fi
# lembar 8 frame untuk cek silang oleh agen sendiri (Gemini bisa salah; temuan berat dicek di frame aslinya)
ffmpeg -v error -y -i "$V" -vf "fps=8/${DUR},scale=240:-2,tile=8x1" -frames:v 1 "$K/lembar.jpg" 2>/dev/null || true

isi() {  # isi <templat> <video> <catatan-detik> -> prompt
  python3 - "$1" "$2" "$M" "$DUR" "$3" <<'PY'
import sys, pathlib
t, video, maksud, dur, cat = sys.argv[1:6]
s = pathlib.Path(t).read_text(encoding="utf-8")
s = s.replace("{{VIDEO}}", video).replace("{{DURASI}}", f"{float(dur):.1f}").replace("{{CATATAN_DETIK}}", cat)
s = s.replace("{{MAKSUD}}", pathlib.Path(maksud).read_text(encoding="utf-8").strip())
print(s)
PY
}
tonton() {  # tonton <templat> <video> <keluar.md> <catatan>
  local p; p=$(isi "$1" "$2" "$4")
  echo "  agy menonton $(basename "$2") ($MODEL) ..."
  "$AGY" -p "$p" --add-dir "$(dirname "$2")" --model "$MODEL" --dangerously-skip-permissions --output-format text \
         --print-timeout "${BATAS}s" > "$3" 2>"$3.log" || { echo "GAGAL: agy galat (lihat $3.log). Kuota habis? login?"; exit 1; }
  [ -s "$3" ] || { echo "GAGAL: jawaban agy kosong (lihat $3.log)"; exit 1; }
}
tonton "$SKILL/templat/tanya-cerita-omongan-shot.txt" "$V" "$K/a-cerita.md" ""
tonton "$SKILL/templat/tanya-anatomi-slop.txt" "$K/lambat.mp4" "$K/b-anatomi.md" "$CAT"

python3 - "$K" <<'PY'
import json, re, sys, pathlib
K = pathlib.Path(sys.argv[1]); semua = {"lolos": True, "temuan": [], "ringkas": []}
for nama in ("a-cerita.md", "b-anatomi.md"):
    t = (K / nama).read_text(encoding="utf-8")
    m = re.findall(r"```json\s*(\{.*?\})\s*```", t, re.S) or re.findall(r"(\{\s*\"lolos\".*\})", t, re.S)
    if not m:
        print(f"PERINGATAN: {nama} tanpa blok JSON; baca jawabannya langsung"); semua["lolos"] = None; continue
    try:
        j = json.loads(m[-1])
    except json.JSONDecodeError as e:
        print(f"PERINGATAN: JSON {nama} rusak ({e}); baca jawabannya langsung"); semua["lolos"] = None; continue
    if j.get("lolos") is False and semua["lolos"] is not None: semua["lolos"] = False
    semua["temuan"] += [dict(x, tonton=nama[0].upper()) for x in j.get("temuan", [])]
    semua["ringkas"].append(f"{nama[0].upper()}: {j.get('ringkas', '')}")
(K / "hasil.json").write_text(json.dumps(semua, ensure_ascii=False, indent=1), encoding="utf-8")
urut = {"berat": 0, "sedang": 1, "ringan": 2}
print("HASIL:", {True: "LOLOS", False: "PERLU DIPERBAIKI", None: "TIDAK PASTI (baca jawabannya)"}[semua["lolos"]])
for x in sorted(semua["temuan"], key=lambda x: urut.get(x.get("parah"), 3)):
    print(f"  [{x.get('parah','?'):6s}] {x.get('detik','?'):>7s}  {x.get('hal','?'):8s} {x.get('apa','')}  (tonton {x['tonton']})")
for r in semua["ringkas"]: print("  " + r)
PY
echo "Berkas: $K  (a-cerita.md, b-anatomi.md, hasil.json, lembar.jpg)"
