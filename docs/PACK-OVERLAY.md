# Recipe pack, private overlay and prompt templates

> **This repo is PRIVATE** and bundles the licensed pack and the private overlay in `private/` (`prepare-pack.sh` uses them automatically).
> The text below was written for the earlier public version; the license rules still apply: never make this repo public or share `private/`.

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

This pipeline orchestrates tool scripts that belong to the paid **"Paket Komplit OpikPun AI v2.6.4"** (personal-use license, not redistributable).
Therefore this public repo contains **none** of: the pack's recipes/guides, ComfyUI graphs, its scripts, its prompt templates, or our patched
versions of its scripts. What you need on every new machine:

| need | where it comes from |
|---|---|
| the pristine pack | YOUR purchased copy -> `PACK_DIR` (unzipped folder or .zip) |
| patches to 4 pack scripts (+ joget copies) and 2 text templates | the **private overlay** `affiliate-private-overlay.tgz` (`PACK_OVERLAY`), OR re-create them from the spec below |
| 2 prompt templates (`lib/prompts/ugc-shot.tmpl`, `joget.tmpl`) | private overlay, or write your own: `lib/prompts/README.md` |
| library images / ambience audio | private overlay, or generate your own: `docs/LIBRARY.md` |

## Make the private overlay (once, on the machine that already works)
~~~bash
PACK_DIR=/path/to/pristine/pack PATCHED_ROOT=/path/to/old/pipeline bash scripts/make-private-overlay.sh ~/affiliate-private-overlay.tgz
~~~
It diffs the patched `ugc/alat`, `ugc/templat`, `joget/...` against the pristine pack, bundles the prompt templates and library images, and writes a
mode-600 tarball **outside the repo**. Move it between your own machines privately (scp, private cloud storage). **Never commit or publish it.**

## Use it on a new machine
`export PACK_DIR=...; export PACK_OVERLAY=~/affiliate-private-overlay.tgz; bash scripts/prepare-pack.sh` -> builds `.pack/ugc` and `.pack/joget`
(git-ignored) = pristine pack files + patches + our `tools/*.sh` + Lato fonts. `bin/doctor.sh` then verifies the patched features.

## No overlay? Re-create the patches from this spec
batch.py relies on these behaviours (verified by `bin/doctor.sh` / `check_pack()` in `bin/batch.py`). Implement them in your own copy of the pack scripts.

**`alat/vast.py` (ugc and joget)**
- `--gpu "RTX 5090"` default; refuse anything below an RTX 5090; `--gpu auto` ranks all >= 5090 by estimated cost per video. `--bid` for interruptible offers (default on-demand).
- `sewa --ya --maks <$/h> --max-horas <h>`: hard hour limit; writes `state/pod-<id>.json` ({id, mulai, max_jam, bid, harga_jam, gpu}); refuses if the account's credit < price x max hours; refuses if a pod with the same label already exists.
- `POD_SLOT=k` -> label `<label>-k`; `POD_HOST` -> ssh alias written by `tunggu` into ~/.ssh/config as a marked block (one block per alias).
- Filters: verified, reliability >= 0.98, inet down >= 1000 Mbps (`--min-mbps`), CUDA >= 13, not China; image `vastai/comfy:v0.46.0-cuda-13.2-py312` (or `POD_IMAGE`).
- Commands used: `cek, kunci-ssh, cari, sewa, tunggu <id>, daftar, hapus <id> --ya`. `daftar` prints lines starting `id_pod <id> ...  <status>` (batch.py greps `running`).
**`alat/jaga-pod.py`** watchdog: deletes the pod after N idle minutes (`--diam`, default 15); hard limit `--max-horas` (read from `state/pod-<id>.json`, default 3 h) deletes even while rendering; deletes interruptible pods stopped by the host for > `--mati-menit` (10); honours `jaga.tahan` only if it holds a unix expiry in the future that is <= 30 min after the file was written (`tools/tahan.sh` writes it); `--url` and `--ssh` for the slot's tunnel/alias.
**`alat/pasang-pod.sh`** (ugc): clone every ComfyUI node at the commits in `config/pins.json`, upgrade ComfyUI to the pinned v0.46.0 commit, models from the pinned Hugging Face revisions via aria2c x16; env switches `MODELS=0` (skip models), `BUILD=1` (no supervisor restart), `FACEREFINE=1` (optional, off by default); prints `PASANG-SELESAI` at the end (batch.py waits for that line); keeps a pip freeze.
**`alat/pasca.py`** (ugc and joget): accept `--ssh lokal` = run on the pod itself (local bash/cp instead of ssh/scp) so RIFE runs on the pod.
**templates**: the burned-in caption template (`templat/teks.ass`) must contain no "AI"/model-name text; the caption/info texts must not use buyer-review framing.

## Earlier notes (from the public version)

Do not add pack files, patches containing pack lines, pack prompt text, generated media or product photos to this repo. `.gitignore` blocks the usual paths; the secret scan does not detect license problems, so check manually.
