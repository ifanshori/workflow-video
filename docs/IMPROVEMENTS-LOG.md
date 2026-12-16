# Improvements log (engineering log, 15 Dec 2026)

> Historical log written while building this pipeline in a private working folder. File names such as vast.py, jaga-pod.py, pasang-pod.sh,
> pasca.py, rakit.py, kirim.py ... belong to the paid recipe pack and are NOT in this repo (see PACK-OVERLAY.md); entries about patching them
> describe behaviour that the private overlay must provide. Pod ids, credit balances and dates are working-log data. All timings are
> measurements on specific hosts; treat cost/throughput numbers as estimates.

Started 2026-12-15 19:45 WIB. Each step is resumable; status markers: [x] done, [ ] todo.

## Environment facts (19:47)
- No docker/podman/buildah on the box; gh CLI present but NOT logged in. No Docker Hub/GHCR credentials.
- => Hosting a prebuilt image needs a registry account/token (see item 1).
- Local QA deps installed in <repo>/.venv (opencv-python-headless 5.1, numpy, pyyaml, scikit-image, yt-dlp).

## Item 1 — fast pod setup
- Measured from today's real sessions (state files + pasang logs):
  - pod <id>: rented 17:54:41 WIB -> PASANG-SELESAI 17:59:06 = **4 min 25 s** (UGC stack, 34.7 GB models)
  - pod <id>: rented 18:04:59 WIB -> PASANG-SELESAI 18:09:23 = **4 min 24 s**
  - joget add-on install on the same pod: ~1 min (19:08 -> 19:09:37)
  - The "20–30 min" figure came from the original recipe (unpinned nodes + slow downloads). With pinned nodes, aria2c x16 and
    the vastai/comfy:v0.46.0 image, setup is already ~4.5 min, i.e. the ~5 min goal is met without a custom image.

## Item 4 — QA (in progress 20:00)
- SIFT/ORB matching against the clean product photo was too weak on renders (4–20 matches, 0–9 inliers): rejected.
- Chosen: OWLv2 zero-shot detector (google/owlv2-base-patch16-ensemble, CPU torch 2.15 in .venv, ~2 s/frame) for bag/props,
  Haar face for face position, ffmpeg/OpenCV for background drift, frozen frames, lipsync and loudness. Tool: qa/qa.py

## Item 2 — safe hold (done 20:10)
- [x] jaga-pod.py: `jaga.tahan` now only holds while its content (unix expiry) is in the future and <= 30 min after it was written;
  empty/legacy/expired files are deleted and ignored (tested: 10 min ok; 60 min, empty, expired -> rejected+deleted). 
- [x] alat/tahan.sh <menit>|lepas (cap 30). Copied to joget/alat too.

## Item 5 — library + product-driven plan (done 20:05)
- [x] lib/characters/{sasa,mei}/character.json + face/body/still images from today's kit (Sasa: 5 outfits; voice Adista eleven_v4).
- [x] lib/locations/<id>/{location.json, plat.png, ambience.mp3} for 5 UGC locations + 2 joget locations (with lessons: dark guide -> dark location).
- [x] lib/prompts/actions.json: 14 action blocks (hold_up, open_main, front_pocket, worn_back = back three-quarters to camera, ...),
      with lessons (no "toward the phone", end still holding the product, empty hands in the body picture).
- [x] lib/prompts/ugc-shot.tmpl, lib/prompts/joget.tmpl (adds "hands stay open and empty", "setting stays the same first to last frame").
- [x] lib/scripts/angles-soft-bag.json (5 angles: kuliah, kerja, ootd, isi_tas, value; {price_spoken}/{f.feature} placeholders).
- [x] lib/trends.json (You're Under Arrest: source, crop, segments, sound search).
- [x] products/example/product.json (name, price, features, photos, subject/retention lines, forbidden claims, caption tags).
- [x] bin/plan.py manifest.yaml [--prompts]: writes batch/<name>/plan.json, dialog-*.json, scripts.md, joget prompts; UGC prompts once
      kunci timings exist. Checks forbidden claims, negative words, missing images. Tested on batch/example.yaml (30 shots, 2 joget).

## Item 1 — measured smoke test via bin/batch.sh --smoke (done 20:10)
- [x] ugc/alat/pasang-pod.sh: MODELS=0 (skip models) and BUILD=1 (no supervisor restart) switches, so the same script builds the image.
       Default behaviour unchanged (smoke test below used the patched script).
- [x] docker/Dockerfile (vastai/comfy:v0.46.0-cuda-13.2-py312 + every pinned UGC node + pip, no models), docker/onstart.sh,
      .github/workflows/build-image.yml (push to ghcr.io/<owner>/affiliate-comfy:ugc-latest). Joget nodes stay an add-on because
      the joget pins (Molmo2 839bf51, VHS 4d907be) override the UGC pins; order stays UGC -> joget.
- [ ] NOT built/pushed: no docker on the box, gh not logged in, no registry token. Needs ONE of: (a) a GitHub repo for this folder +
      Actions enabled (GITHUB_TOKEN with packages:write is enough, image public or a GHCR read token for vast), or (b) a Docker Hub
      account + access token (DOCKERHUB_USERNAME/DOCKERHUB_TOKEN). Use: POD_IMAGE=ghcr.io/<owner>/affiliate-comfy:ugc-latest (vast.py reads it).
- Smoke run, pod <id> (on-demand RTX 5090, $0.788/h), 20:03:26 -> 20:09:48 WIB:
  - rent -> SSH ready: 99 s; UGC install: 124 s; **rent -> UGC render-ready: 223 s (3 min 43 s)**
  - tiny UGC render (--mp 0.1, 158 frames): OK, 20 s GPU
  - joget add-on install: 79 s; **rent -> UGC+joget ready: 327 s (5 min 27 s)**
  - tiny UGC render again AFTER joget pins: OK (24 s GPU) -> UGC still works after the joget install
  - teardown by batch.py: deleted, instance list empty, watchdog + tunnel stopped. Cost ~$0.08 .
- Expected gain from the prebuilt image: ~1-1.5 min (node clone + pip); model download (34.7 GB, aria2c x16 in parallel) is the
  floor, so ~2.5-3 min to UGC-ready with the image. Not measured (no registry).

## Item 2 — one-command batch (done 20:05)
- [x] bin/batch.sh manifest.yaml -> bin/batch.py. Stages: prep (TTS/STT only for missing takes, kunci tracks from Scribe timings,
      prompts, rakit files, joget guide) -> rent (on-demand default, max_price, hard hours = cost_cap/price) + watchdog -> UGC install ->
      UGC queue (render, QA in a background thread, pick/retry, pasca+rakit in a second thread as soon as a video's shots are chosen)
      -> joget install -> joget render+QA+pasca (silent 1080x1920) -> teardown in finally (delete x3, verify list, stop watchdog/tunnel).
- Resumable: state in batch/<name>/state.json; every step skips existing outputs; re-running the same command continues.
- Cost guard: stops at 95% of cost_cap_usd (spend = time since rent x hourly price) + watchdog hard stop + idle 15 min delete.
- Safe hold: alat/tahan.sh <menit> (<=30, expires). Old jaga.tahan files are ignored.
- --dry tested on batch/example.yaml (30 UGC shots + 2 joget, no paid calls). --smoke tested on a real pod (above).

## Item 3 — two-seed hook shots (done, inside batch.py)
- Manifest: hook_shots: [1], hook_seeds: 2 -> shot 1 of every UGC video and every joget clip render 2 seeds; QA picks the passing
  take with the highest score, tie -> higher lip-sync correlation. Choices + reasons -> batch/<name>/qa/decisions.jsonl.
- No vision-LLM judge available (no Gemini/OpenAI key; bot decision model is text-only) -> heuristic QA scores only.

## Item 4 — QA v1 dry run (20:10)
- v1 flagged all 7 known-bad takes (u1s3, u1s5, u3s1, u3s5, joget-1, joget-1b, joget-2) and 25 others (32 flags; 8 true incl. u5s4) -> precision 8/32 = 25%.
  Main false alarms: handheld border drift (0.25-0.6), noisy lip-sync corr, cups in the background (0.28-0.34), bag-shrink at frame 0,
  joget straps seen from the front. u1s3 was flagged for a phone (0.41), not for the bag change at the end.
- Found a real, previously unnoticed defect: **u5s4 bag worn on the FRONT** although the prompt asks for the back (verified on a frame).
- v2 thresholds (see qa.py header) -> results below.

## Steering 20:17 — mass production (done 20:40)
- [x] (a) bin/batch.sh <manifest> --pods N: prep once on the box, then N shard processes (POD_SLOT=k): own pod (label
      video-recipes-ai-k), ssh alias pod<k>, tunnel port 8188+k, watchdog (state/jaga-k.pid), state-k.json, log batch-k.log,
      cost cap = cost_cap_usd / N. Deterministic longest-job-first sharding; re-run the same command to resume.
      --tahap teardown with --pods N deletes every shard's pod. vast.py / jaga.sh / jaga-pod.py / tunel.sh take POD_SLOT/POD_HOST
      (no slot = old behaviour). 
- [x] (b) QA runs ON THE POD (qa-venv with system torch + opencv<5, OWLv2 on CUDA); box CPU QA is only the fallback.
      Sampling stays 8 frames per clip (~1.2 fps).
- [x] (c) pasca.py --ssh lokal runs RIFE on the pod itself; rakit.py runs on the pod with ENC=auto (NVENC); static ffmpeg is
      fetched only if the pod's ffmpeg lacks libass. The box downloads only finals. Renders keep 2 jobs in the ComfyUI queue.
- [x] (d) ugc_auto: N / joget_auto: N in the manifest expand videos from the library (angles x rotating locations/outfits,
      stills x trend segments); no image generation per video. Example: batch/mass.yaml (40 UGC + 10 joget, 4 pods).
- [x] (e) docs/THROUGHPUT.md.
- Smoke #2 (slot 1, pod <id>, 20:22-20:34 WIB, ~$0.12 est.): slot label/ssh alias/port 8189/watchdog OK; on-pod remote
  setup 185 s (parallel with install); rent -> UGC-ready 409 s (slow host); tiny render 96 s (vs 20 s on smoke #1 host);
  on-pod QA 20 s cold -> PASS; on-pod RIFE 23 s -> 393 frames; NVENC OK; libass OK; joget add-on 81 s; UGC OK after joget;
  deleted, list empty. vast billed more than the time estimate (phase total ~$0.33 for both smokes).
- Not exercised end to end: a full-resolution run of run_queue/post_ugc (would be video production). First real batch
  should start with --pods 1 on 2-3 videos and be watched.

## Item 4 — QA v2 result (20:34)
- Known-bad set (u1s3, u1s5, u3s1, u3s5, joget-1, joget-1b, joget-2): **7/7 flagged** (u1s3 now for the bag changing at
  the end, plus the phone).
- All flags: 11 of 39 takes. True = 7 known + u5s4 (bag worn front, verified on a frame) = 8 -> **precision 8/11 = 73%**
  (v1: 8/32 = 25%). False alarms: u2s1, u4s3 (camera pulls back, bag looks smaller), u1s5-v2 (straps seen from the front).
- Tried v3 (bag size relative to face): fixed u4s3 but lost the u1s3 bag reason -> reverted to v2. Not polished further (per steering).
