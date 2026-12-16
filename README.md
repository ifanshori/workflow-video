# workflow-video: affiliate product-video pipeline (vast.ai RTX 5090 + ComfyUI + ElevenLabs)

Agent-friendly pipeline that mass-produces vertical 9:16 affiliate/product videos (YouTube Shorts, TikTok Shop, Shopee, Instagram Reels):
UGC "talking review" videos (lip-synced, ElevenLabs voice) and silent trend-dance product clips. Built to run **headless on a fresh
Linux box** driven by a coding/ops agent, renting RTX 5090 pods on vast.ai only for as long as needed.

> **Important:** this repo is **PRIVATE**. It bundles the **paid, personal-use-only pack** ("Paket Komplit OpikPun AI v2.6.4") and our private
> overlay in `private/` (zip + browsable copy in `private/pack/`) so setup on another machine is end-to-end. Never make this repo public,
> fork it publicly, or share `private/`. See [NOTICE](NOTICE), [private/README.md](private/README.md) and [docs/PACK-OVERLAY.md](docs/PACK-OVERLAY.md).

## Features
- **One command per batch:** `bin/batch.sh batch/example.yaml --pods N`: prep (script, TTS, timings) -> rent N pods -> render -> QA -> auto-retry -> RIFE 60 fps + NVENC assembly **on the pod** -> download finals -> delete pods.
- **Parallel multi-pod sharding** (longest-job-first), resumable state per shard, hard cost caps (95 % of `cost_cap_usd`), watchdog that deletes idle pods, `--tahap teardown` emergency command.
- **Automatic QA** (`qa/qa.py`): OWLv2 zero-shot detector (product present / worn on back / props), face position, background drift, frozen frames, lip-sync, loudness. Flags known-bad takes and re-renders with new seeds. Heuristic, ~73 % precision on our test set: still spot-check finals.
- **2-seed hook shots:** the opening shot is rendered with 2 seeds and the best QA score wins.
- **Library reuse, no per-video image generation:** characters, outfits, locations (`lib/`) rotate automatically (`ugc_auto: N`, `joget_auto: N` in the manifest).
- **Product-driven scripts:** `products/<slug>/product.json` + script angles in `lib/scripts/`; forbidden-claims filter; no fake "buyer review" framing.
- **Pinned, reproducible pod stack:** `config/pins.json` (ComfyUI v0.46.0, node commits, Hugging Face revisions); optional prebuilt image (`docker/`, private registry only).
- **No AI label / watermark / "MiniMax H3" text is burned into videos.** Add the platform AI-disclosure toggle/caption yourself (required by most platforms).

## Architecture
~~~
box (this repo)                                   vast.ai pods (1..N, RTX 5090, on-demand)
 bin/batch.sh -> bin/batch.py                      ComfyUI v0.46 headless (MiniMax H3 ref2va int8 + pi-H3 2-step)
   plan.py   manifest+product+lib -> prompts       QA (OWLv2, GPU)  ->  RIFE 60 fps  ->  rakit.py (ffmpeg, NVENC)
   ElevenLabs TTS/STT (takes, word timings)  ssh tunnel (localhost:8188+k)   finals (~15 MB) downloaded to batch/<name>/final/
   .pack/  (YOUR private working copy of the paid pack: vast.py, jaga-pod.py, pasang-pod.sh, ...)
   tools/  own helpers: jaga.sh (watchdog launcher), tunel.sh (ssh tunnel), tahan.sh (max 30 min hold)
~~~
Per pod: rent -> watchdog -> install stack (~3.5-6.5 min) -> render queue (2 jobs kept queued) -> QA/RIFE/assembly on the pod -> teardown (always, in `finally`).

## Cost / throughput (ESTIMATES: a few smoke runs + extrapolation, see [docs/THROUGHPUT.md](docs/THROUGHPUT.md))
| item | estimate |
|---|---|
| rent -> render-ready | ~3.7 min (fast host) to ~6.8 min (slow host) |
| UGC shot render (158 frames) | ~35-50 s GPU on a 5090 |
| finished video | ~5-6 videos per pod-hour -> **~$0.14 GPU per video** |
| 50 / 100 / 200 videos per day | ~$7.5 / ~$15 / ~$30 (4 / 8 / 12 pods, 2-3 h wall time) |
Not included in the numbers: ElevenLabs characters, failed hosts, human review. No full-resolution end-to-end batch has been benchmarked yet.

## Requirements
- Linux box with Python 3.10+, ffmpeg (libass), ssh, aria2, git (`bash scripts/bootstrap.sh` installs them on Debian/Ubuntu)
- vast.ai account with credit + API key (`VAST_API_KEY`), ElevenLabs API key (`ELEVENLABS_API_KEY`), both as **env secrets**
- The OpikPun pack + private overlay (already in `private/`; `PACK_DIR`/`PACK_OVERLAY` only to use another copy), see docs
- Your own product photo and a character/location library ([docs/LIBRARY.md](docs/LIBRARY.md))

## Quickstart
~~~bash
git clone https://github.com/ifanshori/workflow-video.git && cd workflow-video
bash scripts/bootstrap.sh                       # tools + .venv (idempotent)
export VAST_API_KEY=...  ELEVENLABS_API_KEY=... # as agent/box SECRETS, never in files
bash scripts/prepare-pack.sh                    # builds .pack/ (git-ignored) from private/: ugc + joget + ALL recipes
bin/doctor.sh                                   # everything green?
bin/batch.sh batch/example.yaml --pods 1 --dry  # free plan + shard preview
bin/batch.sh batch/example.yaml --pods 1        # PAID: small first run, then scale --pods
bin/batch.sh batch/example.yaml --pods 1 --tahap teardown   # emergency: delete pods
~~~
Full step-by-step guide (Bahasa Indonesia, with a prompt you can paste to another agent): [docs/SETUP-AGENT.md](docs/SETUP-AGENT.md).

## Isi paket OpikPun (lengkap)

**Isi paket lengkap di repo ini** (zip `private/Paket-Komplit-OpikPun-AI-v2.6.4.zip` + versi terbuka/bisa dibaca di `private/pack/`):
dua mesin (`cepat-pi-h3` = pi-H3 2 langkah, `kualitas-prism` = PRISM 8 langkah), masing-masing 7 resep, plus `skills/`, `BACA-DULU.txt`, `NOTICE.txt`.

| resep | isi |
|---|---|
| `1-komika` | komika/stand-up AI satu tokoh, bibir terkunci ke suara (+ ebook PDF) |
| `2-drama` | drama pendek berdialog dua tokoh ala FTV (+ FaceRefine) |
| `3-dracin` | trailer/episode drama Cina dengan jurus, efek, narator, musik |
| `4-joget` | video try-on joget affiliate |
| `5-lipsync` | video lipsync lagu |
| `6-ugc` | video review produk ala UGC, 4 shot berdialog |
| `7-sejarah` | Shorts sejarah dan profil tokoh |
| `skills/` | gambar-codex, nano-banana, cek-video-agy |

`bash scripts/prepare-pack.sh` memasang semuanya ke `.pack/` (di-gitignore):
- `.pack/ugc/` dan `.pack/joget/` = cepat-pi-h3 6-ugc / 4-joget + private overlay + `tools/*.sh` + font. **Hanya dua folder ini yang dipakai pipeline batch otomatis** (`bin/batch.sh`).
- `.pack/cepat-pi-h3/<resep>/` dan `.pack/kualitas-prism/<resep>/` = berkas resep (panduan .md, `contoh/`, PDF) + alat/templat yang tertanam di panduan. Salinan asli paket (tidak di-patch), dipasang sebagai resep/panduan untuk dijalankan manual sesuai panduannya.
- `.pack/skills/`, `.pack/BACA-DULU.txt`, `.pack/NOTICE.txt`.

## Repo layout
`bin/` batch.sh, batch.py, plan.py, doctor.sh | `qa/` qa.py | `tools/` jaga.sh, tunel.sh, tahan.sh | `scripts/` bootstrap.sh, prepare-pack.sh, make-private-overlay.sh, unpack_pack.py |
`config/pins.json` | `docker/` | `private/` (licensed pack zip + `private/pack/` unzipped + overlay; never publish) | `lib/` (characters, locations as JSON; prompts/actions.json; scripts; trends) | `batch/` example manifests | `products/example/` | `docs/`

## Safety
Secrets only via env vars (never printed or written; `.gitignore` blocks `.env`, keys, state, media). Paid steps are explicit: renting pods (vast.ai) and TTS/STT (ElevenLabs). The watchdog and `cost_cap_usd` limit spend, but always check `vast.py daftar` is empty after a session.

## Bahasa Indonesia (singkat)
Pipeline untuk membuat video affiliate vertikal (UGC review + joget produk) secara massal dengan GPU RTX 5090 sewaan vast.ai dan suara ElevenLabs, dijalankan oleh agent. Satu perintah `bin/batch.sh` mengurus sewa GPU, render, QA otomatis, rakit video (NVENC), lalu menghapus GPU. Tidak ada label/watermark AI di dalam video: tambahkan label AI di caption/pengaturan platform sendiri. **Repo ini PRIVAT** dan sudah berisi paket resep OpikPun berbayar lengkap (lisensi pribadi) di `private/`. Jangan pernah jadikan public. Panduan lengkap: [docs/SETUP-AGENT.md](docs/SETUP-AGENT.md). Angka biaya/kecepatan adalah perkiraan.

## License
MIT for our code ([LICENSE](LICENSE)); the pack, model weights and third-party services are not covered ([NOTICE](NOTICE)).
