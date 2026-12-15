# Throughput model (15 Dec 2026, on-demand RTX 5090 on vast.ai)

> Estimates. Inputs below were measured on 2 smoke runs and 35 test shots; the daily numbers are extrapolations, not benchmarks of a full batch.

## Measured inputs
| item | value | source |
|---|---|---|
| UGC shot render (158 fr, 608x1056, pi-H3 2-step) | 35-50 s GPU, use 42 s | today's 30 shots |
| joget clip render (345 fr, 576x1024 TARA) | ~305 s GPU | today's 4 joget renders |
| rent -> UGC render-ready | 223 s (fast host), 409 s (slow host) | smoke <id> / <id> |
| joget add-on install | 79-81 s | both smokes |
| QA on the pod (OWLv2 on GPU, cold incl. model load) | 20 s per clip, a few s warm | smoke <id> |
| QA on the box CPU (old way) | ~35 s per clip, 6 cores busy | v1/v2 dry runs |
| RIFE 60 fps on the pod (tiny clip) | 23 s; full-res shot estimated 30-40 s | smoke <id> |
| NVENC re-encode on the pod | 3 s | smoke <id> |
| on-demand RTX 5090 price | $0.788/h (dph incl. storage) | both smokes |
| QA fail rate (v2 thresholds) | 11/39 takes = 28% -> ~25% extra renders | qa/dryrun-v2-* |

## GPU time per finished video (one pod)
- UGC (6 shots): 7 renders (shot 1 = 2 seeds) x 1.25 retry factor x 42 s = 370 s, + RIFE 6 x 35 s = 210 s, + assembly/NVENC ~15 s
  -> **~10 min GPU -> ~6 UGC videos per pod-hour**. QA, RIFE and assembly overlap renders (2 jobs always queued), so the GPU
  never waits for the box.
- joget: 2 seeds x 305 s x 1.25 + RIFE ~60 s + NVENC -> **~14 min -> ~4.3 joget clips per pod-hour**.
- Mix 80% UGC / 20% joget: ~10.8 min per video -> **~5.6 videos per pod-hour -> ~$0.14 GPU per video**.
- Per-pod overhead per session: 5-11 min setup (~$0.07-0.15); teardown is immediate.

## Cost and wall time per day (80/20 mix)
| videos/day | pod-hours | GPU cost | + setup | total/day | wall time |
|---|---|---|---|---|---|
| 50 | ~9 | ~$7.1 | 4 pods ~$0.4 | **~$7.5** | ~2.3 h on 4 pods |
| 100 | ~18 | ~$14.2 | 8 pods ~$0.8 | **~$15** | ~2.3 h on 8 pods |
| 200 | ~36 | ~$28.4 | 12 pods ~$1.2 | **~$30** | ~3 h on 12 pods |
Knobs: hook_seeds 1 saves ~1/7 of UGC renders; qa_retries 1 caps the worst case; joget is ~1.4x the GPU of UGC per video.
A 50-video day needs roughly $7-8 of vast.ai credit; 100/day needs roughly $450/month. ALL NUMBERS ARE ESTIMATES from a few measured smoke runs, not a guarantee.

## Bottlenecks left (not the GPU)
1. **vast.ai credit and supply**: N simultaneous on-demand 5090 offers under max_price; hosts differ up to ~4x in speed
   (the 2nd smoke host rendered the tiny clip in 96 s vs 20 s). TODO: auto re-rent a shard whose first render is >2x slower.
2. **ElevenLabs quota**: each UGC video = 1 TTS take (~500 characters) + 1 Scribe check. 80 UGC/day ~ 40k characters/day
   ~ 1.2M/month -> needs a plan with that many characters (check the current tier with bin/doctor.sh).
3. **Human review**: QA flags ~25-30% of takes and retries automatically; anything still failing after the retries is
   marked needs_review in qa/decisions.jsonl. QA misses some defects (it caught 7/7 known-bad today, but false alarms
   from straps seen from the front and zoom-outs exist), so a 10-20 s spot check per final is still advisable.
4. **Uploading/posting**: TikTok/Shopee/Shorts uploads are not automated here; 100 posts/day is a human or a scheduler job.
   Platforms may down-rank near-duplicate videos: 5 script angles x 5 locations x 5 outfits per product repeat quickly.
5. **New products**: each needs product.json (price, features, forbidden claims, clean photo) and, for a new category,
   an angles file. New characters/locations are one-off library work (generateImage), not per video.
6. **Box**: only downloads finals (~15 MB each) and runs prep (TTS/STT/ffmpeg cuts, seconds per video): not a bottleneck.
