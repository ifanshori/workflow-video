#!/usr/bin/env python3
"""qa.py: automatic QA for rendered clips (UGC pi-H3 shots and joget TARA clips). CPU only, runs on the box.

  qa.py clip <clip.mp4> [--prompt p.txt] [--kunci k.wav] [--kind ugc|joget] [--json out.json]
  qa.py antrean <antrean.txt> [--root ugc] [--only u1s3,u1s5]        # UGC queue format (nama seed prompt kunci refs...)
  qa.py final <final.mp4>                                             # loudness + frozen check of an assembled video

Checks (each -> ok / warn / fail + reason):
  product   : the grey bag is detected (OWLv2 zero-shot, CPU) in every sampled frame and its box does not shrink
              to < 45% of its first-frames size (bag vanishing / turning into a pouch)
  worn      : if the prompt says the bag is worn on her back, fail when the bag box sits centred on her torso
              (face centre within 0.6 face-widths of the bag centre) in >= half the frames = worn/held in front
  background: colour-histogram drift of the border band (top 14%, sides 10%, bottom 8%) vs frame 0, plus luminance shift
  objects   : foreign objects in hands (OWLv2 queries: lollipop, yellow object, phone, cup, bottle, microphone) best effort
  lipsync   : (ugc + kunci) mouth-region motion vs audio energy: correlation and motion during silence
  frozen    : runs of >= 12 near-identical consecutive frames
Score = 100 - penalties; pass = no 'fail'. Thresholds were calibrated on the 15 Dec 2026 test clips (docs/IMPROVEMENTS-LOG.md).
"""
import argparse, json, os, re, subprocess, sys, pathlib
import numpy as np, cv2

# v2 thresholds (calibrated 15 Dec 2026 on today's 35 UGC + 4 joget takes, see docs/IMPROVEMENTS-LOG.md):
#  - border drift 0.25-0.6 is normal for handheld UGC -> only >0.70 or a luminance jump >35 fails (joget-2 bg switch = 0.86/147)
#  - lip-sync correlation is noisy on 6 s clips -> warn only (ranking signal for the 2-seed pick)
#  - props: OWL scores 0.28-0.35 hit room clutter (cups in the background) -> fail only >=0.40, warn >=0.28
#  - bag shrink measured vs the clip median, ignoring the lead-in frame 0
#  - joget: a front-facing dancer shows the straps centred on the torso -> worn check is warn only
T = dict(bag_min=0.30, bag_shrink=0.55, front_frac=0.5, front_dx=0.6, bg_fail=0.70, bg_warn=0.45, lum_fail=35.0,
         obj_fail=0.40, obj_warn=0.28, lip_corr=0.10, lip_sil=1.0, frozen_run=12)
OBJ_Q = ["a lollipop", "a yellow object", "a mobile phone", "a cup", "a bottle", "a microphone"]
_owl = None

def owl():
    global _owl
    if _owl is None:
        import torch
        from transformers import Owlv2Processor, Owlv2ForObjectDetection
        torch.set_num_threads(os.cpu_count() or 4)
        M = "google/owlv2-base-patch16-ensemble"
        dev = "cuda" if torch.cuda.is_available() else "cpu"   # on the pod: GPU instead of CPU (~2 s/frame)
        _owl = (Owlv2Processor.from_pretrained(M), Owlv2ForObjectDetection.from_pretrained(M).eval().to(dev), torch)
    return _owl

def detect(frame, queries):
    from PIL import Image
    proc, model, torch = owl()
    im = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)); W, H = im.size; S = max(W, H)
    inp = proc(text=[queries], images=im, return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model(**inp)
        out = type(out)(**{k: (v.float().cpu() if hasattr(v, "cpu") else v) for k, v in out.items()})
    r = proc.post_process_grounded_object_detection(out, threshold=0.08, target_sizes=torch.tensor([[S, S]]))[0]
    best = {}
    for s, l, b in zip(r["scores"], r["labels"], r["boxes"]):
        l = int(l); s = float(s)
        if s > best.get(l, (0,))[0]:
            x0, y0, x1, y1 = [float(v) for v in b]
            best[l] = (s, (x0 / W, y0 / H, x1 / W, y1 / H))
    return best

_face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
def face(gray):
    fs = _face.detectMultiScale(gray, 1.1, 5, minSize=(max(40, gray.shape[1] // 14),) * 2)
    if len(fs) == 0: return None
    x, y, w, h = max(fs, key=lambda r: r[2]); W = gray.shape[1]; H = gray.shape[0]
    return (x / W, y / H, w / W, h / H)

def read_all(path, max_w=360):
    c = cv2.VideoCapture(path); fps = c.get(cv2.CAP_PROP_FPS) or 24; fr = []
    while True:
        ok, f = c.read()
        if not ok: break
        fr.append(f)
    return fr, fps

def wants_back(prompt):
    if not prompt: return False
    p = open(prompt).read()
    m = re.search(r"At the first frame[^.]*\.", p)
    s = m.group(0) if m else p
    return bool(re.search(r"wearing <Subject 2>|wears the .*backpack|on her back|on both shoulders", s))

def bg_drift(frames):
    def band(f):
        h, w = f.shape[:2]; m = np.zeros((h, w), np.uint8)
        m[: int(h * .14)] = 1; m[:, : int(w * .10)] = 1; m[:, int(w * .90):] = 1; m[int(h * .92):] = 1
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1, 2], m, [12, 6, 6], [0, 180, 0, 256, 0, 256]); cv2.normalize(hist, hist)
        return hist, float(cv2.mean(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), m)[0])
    idx = np.linspace(0, len(frames) - 1, 24).astype(int)
    h0, l0 = band(frames[0]); d = []; dl = []
    for i in idx:
        h, l = band(frames[i]); d.append(cv2.compareHist(h0, h, cv2.HISTCMP_BHATTACHARYYA)); dl.append(abs(l - l0))
    return float(max(d)), float(max(dl)), int(idx[int(np.argmax(d))])

def frozen(frames):
    run = best = 0; prev = None
    for f in frames:
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (90, 160)).astype(np.float32)
        if prev is not None and np.abs(g - prev).mean() < 0.25: run += 1; best = max(best, run)
        else: run = 0
        prev = g
    return best

def audio_env(kunci, n, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", kunci, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; hop = int(16000 / fps)
    e = np.array([np.sqrt((x[i * hop:(i + 1) * hop] ** 2).mean()) if (i + 1) * hop <= len(x) else 0 for i in range(n)])
    return e

def lipsync(frames, fps, kunci):
    mot = []; prev = None; boxes = []
    for f in frames:
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); fb = face(g)
        if fb: boxes.append(fb)
        fb = boxes[-1] if boxes else None
        if fb is None: mot.append(np.nan); prev = None; continue
        H, W = g.shape; x, y, w, h = fb
        m = g[int((y + h * .62) * H):int((y + h * 1.0) * H), int((x + w * .2) * W):int((x + w * .8) * W)]
        m = cv2.resize(m, (48, 24)).astype(np.float32) if m.size else None
        mot.append(np.abs(m - prev).mean() if (m is not None and prev is not None) else np.nan); prev = m
    mot = np.array(mot); e = audio_env(kunci, len(frames), fps)
    ok = ~np.isnan(mot)
    if ok.sum() < len(frames) * 0.5: return None
    mv = mot[ok]; ev = e[ok]
    speech = ev > max(ev.max() * 0.08, 1e-4)
    k = np.ones(5) / 5; mvs = np.convolve(np.nan_to_num(mot), k, "same")[ok]; evs = np.convolve(e, k, "same")[ok]
    corr = float(np.corrcoef(mvs, evs)[0, 1]) if mvs.std() > 0 and evs.std() > 0 else 0.0
    # silence = after the last speech frame + 0.25 s (lips should be closed); ignore the lead-in
    last = np.where(speech)[0].max() if speech.any() else len(mv) - 1
    sil = mv[last + int(fps * .25):]; spk = mv[speech]
    ratio = float(np.median(sil) / (np.median(spk) + 1e-6)) if len(sil) > 5 and len(spk) > 5 else 0.0
    return corr, ratio

def check_clip(path, prompt=None, kunci=None, kind="ugc", nsamp=8):
    frames, fps = read_all(path); R = {"clip": path, "frames": len(frames), "checks": {}}
    C = R["checks"]
    def put(k, st, why): C[k] = {"status": st, "why": why}
    if not frames: put("read", "fail", "unreadable"); return finish(R)
    idx = np.linspace(0, len(frames) - 1, nsamp).astype(int)
    det = [detect(frames[i], ["a grey backpack"] + OBJ_Q) for i in idx]
    faces = [face(cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY)) for i in idx]
    back = wants_back(prompt); R["wants_back"] = back
    # product presence
    sc = [d.get(0, (0, None))[0] for d in det]
    area = [((b[2] - b[0]) * (b[3] - b[1])) if b else 0 for s, b in (d.get(0, (0, None)) for d in det)]
    ref = np.median([a for a in area[1:] if a > 0] or [0])
    R["metrics"] = {"idx": [int(i) for i in idx], "bag_score": [round(x, 3) for x in sc], "bag_area": [round(x, 4) for x in area]}
    miss = [int(idx[i]) for i in range(len(idx)) if sc[i] < T["bag_min"]]
    shrink = [int(idx[i]) for i in range(1, len(idx)) if ref > 0 and area[i] < T["bag_shrink"] * ref and sc[i] >= T["bag_min"]]
    lim = len(idx) // 2 if back else 0   # a bag on her back can be hidden while she faces the phone
    if len(miss) > lim: put("product", "fail", f"bag not detected at frames {miss}")
    elif shrink: put("product", "fail", f"bag box shrinks <{T['bag_shrink']:.0%} at frames {shrink} (vanishing/changing)")
    else: put("product", "ok", f"bag score min {min(sc):.2f}")
    # worn on back vs front
    if back:
        fr = tot = 0
        for d, fb in zip(det, faces):
            if 0 in d and fb and d[0][0] >= T["bag_min"]:
                b = d[0][1]; bcx = (b[0] + b[2]) / 2; fcx = fb[0] + fb[2] / 2; tot += 1
                if abs(bcx - fcx) < T["front_dx"] * fb[2] and (b[1] + b[3]) / 2 > fb[1] + fb[3]: fr += 1
        if tot and fr / tot >= T["front_frac"]: put("worn", "fail" if kind == "ugc" else "warn", f"bag centred on torso in {fr}/{tot} frames: worn/held in FRONT, prompt wants back")
        else: put("worn", "ok", f"front-like {fr}/{tot}")
    # background
    d, dl, at = bg_drift(frames); R["metrics"].update(bg=round(d, 3), lum=round(dl, 1))
    if d > T["bg_fail"] or dl > T["lum_fail"]: put("background", "fail", f"border drift {d:.2f}, luminance shift {dl:.0f} (max at frame {at})")
    elif d > T["bg_warn"]: put("background", "warn", f"border drift {d:.2f}")
    else: put("background", "ok", f"border drift {d:.2f}")
    # foreign objects
    ob = [(OBJ_Q[l - 1], s, int(idx[i])) for i, dd in enumerate(det) for l, (s, b) in dd.items() if l >= 1 and s >= T["obj_warn"]]
    R["metrics"]["objects"] = [(q, round(s, 3), f) for q, s, f in ob]
    st = "fail" if any(s >= T["obj_fail"] for q, s, f in ob) else ("warn" if ob else "ok")
    put("objects", st, ("; ".join(f"{q} {s:.2f}@{f}" for q, s, f in ob)) if ob else "none")
    # lipsync
    if kind == "ugc" and kunci and os.path.exists(kunci):
        ls = lipsync(frames, fps, kunci)
        if ls is None: put("lipsync", "warn", "face not found in enough frames")
        else:
            corr, ratio = ls; R["lip"] = {"corr": round(corr, 3), "silence_ratio": round(ratio, 2)}
            put("lipsync", ("warn" if corr < T["lip_corr"] or ratio > T["lip_sil"] else "ok"), f"corr {corr:.2f}, mouth motion in silence {ratio:.2f}x speech")
    fz = frozen(frames)
    put("frozen", "fail" if fz >= T["frozen_run"] else "ok", f"longest near-identical run {fz} frames")
    return finish(R)

def finish(R):
    pen = {"fail": 30, "warn": 8, "ok": 0}
    R["score"] = max(0, 100 - sum(pen[c["status"]] for c in R["checks"].values()))
    R["pass"] = all(c["status"] != "fail" for c in R["checks"].values())
    R["reasons"] = [f"{k}: {c['why']}" for k, c in R["checks"].items() if c["status"] != "ok"]
    return R

def final(path):
    e = subprocess.run(["ffmpeg", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e); lufs = float(m[-1]) if m else None
    frames, _ = read_all(path); fz = frozen(frames[::2])
    R = {"clip": path, "checks": {"loudness": {"status": "ok" if lufs is not None and abs(lufs + 16) <= 1.5 else "fail", "why": f"{lufs} LUFS"},
                                  "frozen": {"status": "ok" if fz < 12 else "fail", "why": f"run {fz}"}}}
    return finish(R)

def main():
    a = argparse.ArgumentParser(); a.add_argument("mode"); a.add_argument("target")
    a.add_argument("--prompt"); a.add_argument("--kunci"); a.add_argument("--kind", default="ugc"); a.add_argument("--json")
    a.add_argument("--root", default="."); a.add_argument("--only", default="")
    o = a.parse_args(); out = []
    if o.mode == "clip":
        out.append(check_clip(o.target, o.prompt, o.kunci, o.kind))
    elif o.mode == "final":
        out.append(final(o.target))
    elif o.mode == "antrean":
        only = set(filter(None, o.only.split(",")))
        for ln in open(o.target):
            p = ln.split()
            if len(p) < 4 or p[0].startswith("#") or (only and p[0] not in only): continue
            clip = os.path.join(o.root, "mentah", p[0] + ".mp4")
            if os.path.exists(clip): out.append(check_clip(clip, os.path.join(o.root, p[2]), os.path.join(o.root, p[3]), "ugc"))
    for R in out:
        print(f"{'PASS' if R['pass'] else 'FAIL'} {R['score']:3d} {os.path.basename(R['clip'])}  " + (" | ".join(R["reasons"]) or "-"), flush=True)
    if o.json: json.dump(out, open(o.json, "w"), indent=1)
    sys.exit(0 if all(R["pass"] for R in out) else 1)

if __name__ == "__main__":
    main()
