#!/usr/bin/env python3
"""batch.py v2 (mass production): one manifest -> N parallel RTX 5090 pods, everything heavy on the pods.

  bin/batch.sh batch/<x>.yaml --dry [--pods 4]      # free: plan, queue and shard assignment
  bin/batch.sh batch/<x>.yaml --sampai prep          # local prep only (TTS/STT for missing takes = paid ElevenLabs), no GPU
  bin/batch.sh batch/<x>.yaml --pods 4               # prep once, then 4 shards in parallel, each its own pod/watchdog/cap
  bin/batch.sh batch/<x>.yaml --pods 4 --tahap teardown   # emergency: delete every shard's pod
  bin/batch.sh batch/<x>.yaml --smoke                # rent, install UGC+joget, tiny render, delete (measures setup)

Per shard (POD_SLOT=k, ssh alias pod<k>, tunnel port 8188+k, label <vast label>-<k>, cost cap = cost_cap_usd / pods):
  rent -> watchdog -> UGC install (remote tools/QA venv set up in parallel) -> renders (2 jobs kept in the ComfyUI queue)
  -> QA ON THE POD (OWLv2 on GPU) -> pick/retry -> RIFE + assembly (rakit.py, NVENC) ON THE POD as soon as a video's shots
  are chosen -> box downloads only finals -> joget install -> joget renders/QA/RIFE/NVENC on the pod -> teardown (finally).
Resumable: batch/<name>/state[-k].json; shard assignment is deterministic, re-run the same command to continue.
"""
import argparse, concurrent.futures as cf, json, math, os, re, shutil, subprocess, sys, threading, time, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as P

ROOT = pathlib.Path(os.environ.get("AFFILIATE_ROOT") or pathlib.Path(__file__).resolve().parent.parent)
# The licensed recipe pack is NOT part of this repo: scripts/prepare-pack.sh builds a private working copy in .pack/ (git-ignored).
PACK_WORK = ROOT / ".pack"; UGC = PACK_WORK / "ugc"; JOG = PACK_WORK / "joget"
SYS = "python3"; VPY = str(ROOT / ".venv/bin/python") if (ROOT / ".venv/bin/python").exists() else sys.executable
YTDLP = str(ROOT / ".venv/bin/yt-dlp") if (ROOT / ".venv/bin/yt-dlp").exists() else (shutil.which("yt-dlp") or "yt-dlp")
PACK_FILES = {   # file -> text that must occur in it (proves the personal overlay was applied)
    UGC / "alat/vast.py": "--max-horas", UGC / "alat/jaga-pod.py": "max-horas", UGC / "alat/pasang-pod.sh": "MODELS",
    UGC / "alat/pasca.py": "lokal", UGC / "alat/rakit.py": None, UGC / "alat/kirim.py": None, UGC / "alat/ambil.py": None,
    UGC / "alat/suara.py": None, UGC / "alat/potong-kunci.py": None, UGC / "alat/jaga.sh": None, UGC / "alat/tunel.sh": None,
    UGC / "templat/teks.ass": None, JOG / "alat/vast.py": "--max-horas", JOG / "alat/pasang-pod.sh": None, JOG / "alat/pasca.py": "lokal",
    JOG / "alat/siapkan-penuntun.sh": None, JOG / "alat/kirim-tara.py": None}

def check_pack(strict=True):
    """Fail early (or warn when strict=False) with a clear message when the personal recipe pack is not prepared."""
    bad = []
    for f, needle in PACK_FILES.items():
        if not f.exists(): bad.append(f"missing  {f.relative_to(ROOT)}")
        elif needle and needle not in f.read_text(errors="ignore"): bad.append(f"not patched (no '{needle}')  {f.relative_to(ROOT)}")
    if bad:
        msg = ("RECIPE PACK NOT READY (the paid 'Paket Komplit OpikPun AI v2.6.4' is not distributed with this repo):\n  " + "\n  ".join(bad[:8])
               + (f"\n  ... +{len(bad)-8} more" if len(bad) > 8 else "")
               + "\n  -> export PACK_DIR=<folder with 6-ugc/ and 4-joget/>; bash scripts/prepare-pack.sh   (see docs/SETUP-AGENT.md, docs/PACK-OVERLAY.md)")
        if strict: sys.exit(msg)
        print("WARNING: " + msg, file=sys.stderr)
SLOT = os.environ.get("POD_SLOT", ""); HOST = os.environ.get("POD_HOST", "pod")
PORT = 8188 + int(SLOT or 0); URL = f"http://127.0.0.1:{PORT}"
R = "/root/aff"; CPY = "/venv/main/bin/python"; QPY = "/root/qa-venv/bin/python"; COMFY = "/workspace/ComfyUI"
LOG = None; _lk = threading.Lock()

def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}]{'[' + SLOT + ']' if SLOT else ''} {msg}"
    with _lk:
        print(line, flush=True)
        if LOG: open(LOG, "a").write(line + "\n")

def run(cmd, cwd=UGC, check=True, timeout=None, quiet=False, inp=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, shell=isinstance(cmd, str), input=inp)
    if not quiet and r.returncode != 0:
        log(f"cmd rc={r.returncode}: {(cmd if isinstance(cmd, str) else ' '.join(map(str, cmd)))[:200]}\n{(r.stdout + r.stderr)[-800:]}")
    if check and r.returncode != 0: raise RuntimeError(f"gagal: {str(cmd)[:200]}")
    return r

def ssh(cmd, check=True, timeout=None, quiet=False):
    return run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", HOST, cmd], check=check, timeout=timeout, quiet=quiet)

def scp_to(src, dst): run(["scp", "-q", "-o", "BatchMode=yes", "-r", str(src), f"{HOST}:{dst}"])
def scp_from(src, dst): run(["scp", "-q", "-o", "BatchMode=yes", f"{HOST}:{src}", str(dst)])

class State:
    def __init__(self, p): self.p = p; self.d = json.load(open(p)) if p.exists() else {"shots": {}, "joget": {}, "pod": None}; self.lk = threading.Lock()
    def save(self):
        with self.lk: tmp = str(self.p) + ".tmp"; json.dump(self.d, open(tmp, "w"), indent=1); os.replace(tmp, self.p)

def suara_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("suara", UGC / "alat/suara.py"); su = importlib.util.module_from_spec(spec); spec.loader.exec_module(su)
    return su

# ---------------- prep (local) ----------------
def kunci_from_take(v):
    """Scribe word timings -> one lock track per shot (kunci-<shot>.wav, 158 frames, 0.30 s lead-in)."""
    if all(os.path.exists(s["kunci"]) for s in v["shots"]): return
    take = v["take"]; tr = json.load(open(re.sub(r"\.mp3$", ".transkrip.json", take)))
    alias = {"rapih": "rapi", "enggak": "nggak", "tetap": "tetep", "kelihatan": "keliatan", "nilon": "nylon"}
    W = [(re.sub(r"[^a-z0-9]", "", w["text"].lower()), w["start"], w["end"]) for w in tr["words"] if w.get("type", "word") == "word"]
    W = [(alias.get(a, a), s, e) for a, s, e in W]
    su = suara_mod(); idx = 0; shots = v["shots"]
    for li, s in enumerate(shots):
        sw = su.kata(s["say"]); nexp = len(sw)
        if li == len(shots) - 1: end = len(W) - 1
        else:
            c = [j for j in range(idx, len(W)) if W[j][0] == sw[-1]]
            if c: end = min(c, key=lambda j: abs((j - idx + 1) - nexp))
            else:
                nf = su.kata(shots[li + 1]["say"])[0]; c2 = [j for j in range(idx + 1, len(W)) if W[j][0] == nf]
                if not c2: raise RuntimeError(f"batas kalimat {s['id']} tidak ketemu di transkrip")
                end = min(c2, key=lambda j: abs((j - idx) - nexp)) - 1
        seg = W[idx:end + 1]; idx = end + 1
        pieces = []; cur = [seg[0][1], seg[0][2]]
        for w in seg[1:]:
            if w[1] - cur[1] > 0.30: pieces.append(cur); cur = [w[1], w[2]]
            else: cur[1] = w[2]
        pieces.append(cur); pieces[0][0] = max(0, pieces[0][0] - 0.04); pieces[-1][1] += 0.10
        dur = sum(b - a for a, b in pieces) + 0.22 * (len(pieces) - 1)
        if dur > 158 / 24 - 0.35: raise RuntimeError(f"{s['id']} terlalu panjang ({dur:.2f} dtk): pendekkan kalimatnya")
        args = ["hening:0.30"]
        for pi, (a, b) in enumerate(pieces):
            if pi: args.append("hening:0.22")
            args.append(f"take:{a:.2f}:{b:.2f}")
        if not os.path.exists(s["kunci"]): run([SYS, "alat/potong-kunci.py", "buat", take, s["kunci"], *args])

def bicara(path):
    e = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=n=-45dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]; starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", e)]
    return [round(ends[0] if ends else 0.3, 3), round(starts[-1] if starts else 6.5, 3)]

def write_rakit(v, B):
    D = 6.55; bic = json.load(open(B / "suara/bicara.json")); loc = v["loc"]
    def t(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
    hdr = open(UGC / "templat/teks.ass").read().split("[Events]")[0] + "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    ev = []; shots = []
    for i, s in enumerate(v["shots"]):
        off = i * D; t0, t1 = bic[s["id"]]; a, c = (s["sub"].split("|") + [""])[:2]
        mid = t0 + (t1 - t0) * (len(a) / max(1, len(a) + len(c)))
        ev.append(f"Dialogue: 1,{t(off+t0)},{t(off+mid)},Sub,,0,0,0,,{a}")
        if c: ev.append(f"Dialogue: 1,{t(off+mid)},{t(off+min(t1+0.25, D-0.02))},Sub,,0,0,0,,{c}")
        sh = {"klip": str(B / "pasca" / f"{s['id']}-60.mp4"), "kunci": s["kunci"],
              "ambience": str(ROOT / "lib/locations" / v["location"] / loc.get("ambience_file", "ambience.mp3"))}
        if "aecho" in loc: sh["aecho"] = loc["aecho"]
        else: sh["ruang"] = loc.get("ruang", "kamar")
        shots.append(sh)
    (B / "rakit" / f"teks-{v['id']}.ass").write_text(hdr + "\n".join(ev) + "\n")
    json.dump({"keluar": str(B / "final" / f"{v['id']}.mp4"), "ambang": -40, "teks": str(B / "rakit" / f"teks-{v['id']}.ass"),
               "fonts": str(UGC / "fonts"), "grade": True, "goyang": True, "shot": shots}, open(B / "rakit" / f"rakit-{v['id']}.json", "w"), indent=1)

def prep(pl, B, dry):
    if pl["missing_images"] and dry:
        log("WARNING (dry run continues): library/product images missing -> a real run stops here:\n  " + "\n  ".join(pl["missing_images"][:6]) + (f"\n  ... +{len(pl['missing_images'])-6} more" if len(pl["missing_images"]) > 6 else ""))
    elif pl["missing_images"]:
        sys.exit("GAMBAR BELUM ADA (buat dulu dengan generateImage, lihat lib/characters/*/character.json):\n  " + "\n  ".join(pl["missing_images"]))
    for v in pl["ugc"]:
        if not os.path.exists(v["take"]):
            if dry: log(f"[dry] TTS take {v['id']} (berbayar ElevenLabs)"); continue
            log(f"TTS take {v['id']}"); run([SYS, "alat/suara.py", "take", v["dialog"], v["take"]])
        if not os.path.exists(re.sub(r"\.mp3$", ".transkrip.json", v["take"])):
            if dry: log(f"[dry] STT cek {v['id']}"); continue
            r = run([SYS, "alat/suara.py", "cek", v["dialog"], v["take"]])
            log(f"cek kata {v['id']}: " + " ".join(l.strip() for l in r.stdout.splitlines() if "->" in l)[:300])
        kunci_from_take(v)
    if dry: return
    bp = B / "suara/bicara.json"; bic = json.load(open(bp)) if bp.exists() else {}
    for v in pl["ugc"]:
        for s in v["shots"]:
            if s["id"] not in bic: bic[s["id"]] = bicara(s["kunci"])
    json.dump(bic, open(bp, "w"), indent=1)
    m = pl["manifest"]
    P.write_prompts(pl, json.load(open(ROOT / m["product"])), json.load(open(ROOT / "lib/characters" / m["character"] / "character.json")), B)
    for v in pl["ugc"]: write_rakit(v, B)
    for j in pl["joget"]:
        if os.path.exists(j["guide"]): continue
        src = ROOT / "work/penuntun" / (re.sub(r"\W", "_", j["source"].split("v=")[-1]) + ".mp4")
        if not src.exists():
            run([YTDLP, "--no-warnings", "-q", "-f", "bv*[height<=1080]/bv*", "-o", str(src), j["source"]], cwd=ROOT)
        run(["bash", "alat/siapkan-penuntun.sh", str(src), j["guide"] + ".tmp.mp4", j["crop"], str(j["start"])], cwd=JOG)
        run(["ffmpeg", "-v", "error", "-y", "-i", j["guide"] + ".tmp.mp4", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-shortest", j["guide"]])
        os.remove(j["guide"] + ".tmp.mp4")
    log("prep selesai: prompt, trek kunci, rakit, penuntun siap")

# ---------------- sharding ----------------
SEC_SHOT = 45; SEC_JOGET = 305
def shard_plan(pl, n):
    """Longest-processing-time packing: UGC videos (shots x 45 s, hook seeds count) and joget clips (seeds x 305 s)."""
    jobs = [("ugc", v["id"], sum(len(s["seeds"]) for s in v["shots"]) * SEC_SHOT) for v in pl["ugc"]]
    jobs += [("joget", j["id"], len(j["seeds"]) * SEC_JOGET + 60) for j in pl["joget"]]
    jobs.sort(key=lambda x: (-x[2], x[1])); load = [0.0] * n; out = [[] for _ in range(n)]
    for kind, i, w in jobs:
        k = min(range(n), key=lambda q: (load[q], q)); load[k] += w; out[k].append(i)
    return out, load

# ---------------- pod ----------------
def pod_up(m, st):
    if st.d.get("pod"):
        r = run([SYS, "alat/vast.py", "daftar"], check=False)
        if re.search(rf"id_pod {st.d['pod']} .*running", r.stdout):
            log(f"pod {st.d['pod']} masih jalan, dipakai lagi"); run(["bash", "alat/jaga.sh", "start", str(st.d["pod"])], check=False)
            run([SYS, "alat/vast.py", "tunggu", str(st.d["pod"])], timeout=600, check=False); run("bash alat/tunel.sh start", check=False)
            return st.d["pod"]
        st.d["pod"] = None; st.d["installed"] = []; st.d["remote"] = False; st.save()
    hours = max(0.5, math.floor(m["cost_cap_usd"] / m["max_price"] * 4) / 4)
    cmd = [SYS, "alat/vast.py", "sewa", "--ya", "--gpu", m["gpu"], "--maks", str(m["max_price"]), "--max-horas", str(hours)]
    if not m["on_demand"]: cmd.insert(3, "--bid")
    t0 = time.time(); r = run(cmd); pid = int(re.search(r"id_pod (\d+)", r.stdout).group(1))
    st.d.update(pod=pid, rented_at=t0, installed=[], remote=False); st.save(); log(f"DISEWA pod {pid}; batas keras {hours} jam")
    run(["bash", "alat/jaga.sh", "start", str(pid)])
    run([SYS, "alat/vast.py", "tunggu", str(pid)], timeout=1200)
    st.d["running_at"] = time.time(); st.save(); log(f"pod nyala {time.time()-t0:.0f} dtk sesudah sewa")
    return pid

def remote_setup(st):
    """Tools for on-pod QA and post: pasca.py (--ssh lokal), rakit.py (ENC=auto -> NVENC), qa.py in a venv with GPU torch."""
    if st.d.get("remote"): return
    t0 = time.time()
    ssh(f"mkdir -p {R}/alat {R}/in {R}/out {R}/bin")
    for src, dst in ((UGC / "alat/pasca.py", "alat/pasca-ugc.py"), (JOG / "alat/pasca.py", "alat/pasca-joget.py"),
                     (UGC / "alat/rakit.py", "alat/rakit.py"), (ROOT / "qa/qa.py", "alat/qa.py")):
        scp_to(src, f"{R}/{dst}")
    run(f"tar -C {UGC} -cf - fonts | ssh -o BatchMode=yes {HOST} 'tar -C {R} -xf -'")
    ssh(f"""set -e
[ -x {QPY} ] || {{ {CPY} -m venv --system-site-packages /root/qa-venv && {QPY} -m pip install -q 'opencv-python-headless<5'; }}
ffmpeg -hide_banner -filters 2>/dev/null | grep -qw ass || {{ curl -sfL https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz | tar -xJ -C /tmp && cp /tmp/ffmpeg-*-static/ffmpeg /tmp/ffmpeg-*-static/ffprobe {R}/bin/; }}
HF_HUB_DISABLE_PROGRESS_BARS=1 {QPY} -c 'from transformers import Owlv2Processor, Owlv2ForObjectDetection as O; M="google/owlv2-base-patch16-ensemble"; Owlv2Processor.from_pretrained(M); O.from_pretrained(M)' >/dev/null 2>&1
echo nvenc=$(ffmpeg -hide_banner -encoders 2>/dev/null | grep -c h264_nvenc) ass=$(PATH={R}/bin:$PATH ffmpeg -hide_banner -filters 2>/dev/null | grep -cw ass)""", timeout=900)
    st.d["remote"] = True; st.d.setdefault("timing", {})["remote_setup"] = round(time.time() - t0); st.save()
    log(f"alat QA/pasca di pod siap ({time.time()-t0:.0f} dtk)")

def install(st, which):
    if which in st.d.get("installed", []): return
    t0 = time.time(); src = (UGC if which == "ugc" else JOG) / "alat/pasang-pod.sh"; name = f"pasang-{which}"
    scp_to(src, f"/root/{name}.sh"); ssh(f"setsid nohup bash /root/{name}.sh > /root/{name}.log 2>&1 < /dev/null &")
    side = cf.ThreadPoolExecutor(1).submit(remote_setup, st) if which == "ugc" else None   # parallel with the model download
    while True:
        time.sleep(10)
        r = ssh(f"tail -n 3 /root/{name}.log", check=False, quiet=True)
        if "PASANG-SELESAI-DENGAN-GAGAL" in r.stdout: raise RuntimeError(f"{name} gagal: {r.stdout[-400:]}")
        if "PASANG-SELESAI" in r.stdout: break
        if time.time() - t0 > 1800: raise RuntimeError(f"{name} > 30 menit")
    if side: side.result()
    run("bash alat/tunel.sh stop", check=False, quiet=True); run("bash alat/tunel.sh start"); time.sleep(8)
    st.d.setdefault("installed", []).append(which); st.d.setdefault("timing", {})[name] = round(time.time() - t0); st.save()
    log(f"{name} selesai dalam {time.time()-t0:.0f} dtk")

def spend(st):
    if not st.d.get("pod"): return 0.0
    p = UGC / "state" / f"pod-{st.d['pod']}.json"
    if not p.exists(): return 0.0
    s = json.load(open(p)); return (time.time() - s["mulai"]) / 3600 * float(s["harga_jam"])

def guard(m, st):
    sp = spend(st)
    if sp >= m["cost_cap_usd"] * 0.95: raise RuntimeError(f"BATAS BIAYA: ${sp:.2f} >= 95% dari ${m['cost_cap_usd']:.2f}")

_tl = threading.Lock()
def ensure_tunnel():
    with _tl:
        r = run(f"curl -s -m 8 {URL}/queue", check=False, quiet=True)
        if "queue_running" not in r.stdout:
            log("terowongan putus, dibuka lagi"); run("bash alat/tunel.sh stop", check=False, quiet=True); run("bash alat/tunel.sh start", check=False); time.sleep(5)

def upload_inputs(pl, B, st):
    """Ship what on-pod QA and assembly need: prompts, lock tracks, ambience, subtitles, rakit json (remote paths)."""
    stg = B / f"remote{SLOT}"; shutil.rmtree(stg, ignore_errors=True); stg.mkdir(parents=True)
    def put(p, name):
        if os.path.exists(p): shutil.copy(p, stg / name)
        return f"{R}/in/{name}"
    for v in pl["ugc"]:
        for s in v["shots"]: put(s["prompt"], os.path.basename(s["prompt"])); put(s["kunci"], os.path.basename(s["kunci"]))
        rk = B / "rakit" / f"rakit-{v['id']}.json"
        if rk.exists():
            j = json.load(open(rk)); j["keluar"] = f"{R}/out/{v['id']}.mp4"; j["fonts"] = f"{R}/fonts"
            j["teks"] = put(j["teks"], os.path.basename(j["teks"]))
            for sh in j["shot"]:
                sh["klip"] = f"{R}/out/{os.path.basename(sh['klip'])}"; sh["kunci"] = f"{R}/in/{os.path.basename(sh['kunci'])}"
                sh["ambience"] = put(sh["ambience"], os.path.basename(os.path.dirname(sh["ambience"])) + "-" + os.path.basename(sh["ambience"]))
            json.dump(j, open(stg / f"rakit-{v['id']}.json", "w"), indent=1)
    for j in pl["joget"]: put(j["prompt"], os.path.basename(j["prompt"]))
    run(f"tar -C {stg} -cf - . | ssh -o BatchMode=yes {HOST} 'tar -C {R}/in -xf -'")

# ---------------- QA ----------------
def qa(B, tag, di_pod, prompt, kunci, kind, local_clip):
    out_json = B / "qa" / f"{tag}.json"
    if out_json.exists(): return json.load(open(out_json))[0]
    cmd = f"cd {R} && {QPY} alat/qa.py clip {COMFY}/{di_pod} --kind {kind} --prompt {R}/in/{os.path.basename(prompt)}"
    if kunci: cmd += f" --kunci {R}/in/{os.path.basename(kunci)}"
    r = ssh(cmd + f" --json out/qa-{tag}.json >/dev/null 2>out/qa-{tag}.err; cat out/qa-{tag}.json", check=False, quiet=True, timeout=600)
    try: res = json.loads(r.stdout)
    except Exception:
        log(f"QA di pod gagal untuk {tag}, pakai CPU box"); c = [VPY, str(ROOT / "qa/qa.py"), "clip", local_clip, "--kind", kind, "--prompt", prompt, "--json", str(out_json)]
        subprocess.run(c + (["--kunci", kunci] if kunci else []), capture_output=True); return json.load(open(out_json))[0]
    json.dump(res, open(out_json, "w"), indent=1); return res[0]

def pick(results):
    ok = [(s, q) for s, q in results if q["pass"]]
    pool = ok or results
    return max(pool, key=lambda sq: (sq[1]["score"], sq[1].get("lip", {}).get("corr", 0))), bool(ok)

# ---------------- UGC ----------------
def render_one(m, st, B, s, sd, kind="ugc"):
    """Returns the kirim json path or None. Two of these run at once so ComfyUI always has the next job queued."""
    guard(m, st); ensure_tunnel()
    tag = f"{s['id']}-{sd}"; out = B / "mentah" / f"{tag}.mp4"; js = B / "mentah" / f"{tag}.json"
    if js.exists() and out.exists(): return js
    log(f"render {tag}")
    if kind == "ugc":
        r = run([SYS, "alat/kirim.py", "--prompt", s["prompt"], "--kunci", s["kunci"], "--ref", s["plate"], "--ref", s["face"],
                 "--ref", s["body"], "--ref", s["product"], "--seed", str(sd), "--mp", "0.6", "--url", URL, "--keluar", str(out)], check=False)
    else:
        r = run([SYS, "alat/kirim-tara.py", "--guide", s["guide"], "--prompt", s["prompt"], "--ref", s["still"], "--ref", s["face"],
                 "--keluar", str(out), "--seed", str(sd), "--url", URL], cwd=JOG, check=False)
    if "JADI" not in r.stdout and kind == "ugc":
        jid = re.search(r"^kirim (\S+)\s+(\d+)", r.stdout, re.M)
        if jid: run([SYS, "alat/ambil.py", jid.group(1), str(out), jid.group(2), "--url", URL], check=False)
    return js if (js.exists() and out.exists()) else None

def post_ugc(v, B, st):
    fin = B / "final" / f"{v['id']}.mp4"
    if fin.exists(): return
    for s in v["shots"]:
        sd = st.d["shots"][s["id"]]["chosen"]; mj = B / "mentah" / f"{s['id']}-{sd}.json"
        scp_to(mj, f"{R}/in/{mj.name}")
        ok = False
        for k in range(3):
            r = ssh(f"cd {R} && [ -s out/{s['id']}-60.mp4 ] || {CPY} alat/pasca-ugc.py in/{mj.name} out/{s['id']}-60.mp4 --ssh lokal --url http://127.0.0.1:18188 --tanpa-dlss",
                    check=False, timeout=1200)
            if r.returncode == 0: ok = True; break
            time.sleep(15)
        if not ok: raise RuntimeError(f"pasca {s['id']} gagal 3x")
    ssh(f"cd {R} && PATH={R}/bin:$PATH ENC=auto {CPY} alat/rakit.py in/rakit-{v['id']}.json", timeout=1200)
    scp_from(f"{R}/out/{v['id']}.mp4", fin)
    q = subprocess.run([VPY, str(ROOT / "qa/qa.py"), "final", str(fin)], capture_output=True, text=True).stdout.strip()
    log(f"JADI {fin}  {q}")

def run_queue(m, pl, B, st, kind):
    """Generic render -> QA -> pick/retry -> post pipeline for 'ugc' shots or 'joget' clips."""
    items = {s["id"]: (v, s) for v in pl["ugc"] for s in v["shots"]} if kind == "ugc" else {j["id"]: (j, j) for j in pl["joget"]}
    recs = st.d["shots"] if kind == "ugc" else st.d["joget"]
    todo = []
    for sid, (v, s) in items.items():
        rec = recs.setdefault(sid, {"tried": {}, "chosen": None, "seeds": list(s["seeds"]), "n0": len(s["seeds"])})
        if rec["chosen"] is None: todo += [(sid, sd) for sd in rec["seeds"] if not rec["tried"].get(str(sd))]
    st.save()
    rp = cf.ThreadPoolExecutor(2); qp = cf.ThreadPoolExecutor(2); pp = cf.ThreadPoolExecutor(1)
    rf, qf, posts, fails = {}, {}, [], {}
    def ready(v): return all(recs.get(s["id"], {}).get("chosen") is not None for s in v["shots"])
    def submit_post(v):
        posts.append(pp.submit(post_ugc if kind == "ugc" else post_joget, v, B, st))
    def decide(sid):
        v, s = items[sid]; rec = recs[sid]
        if any(not rec["tried"].get(str(sd)) for sd in rec["seeds"]): return
        res = [(int(k), q) for k, q in rec["tried"].items() if q]
        (seed, q), passed = pick(res)
        if passed or len(res) >= rec.get("n0", 1) + m["qa_retries"]:
            rec["chosen"] = seed; rec["needs_review"] = not passed; st.save()
            open(B / "qa/decisions.jsonl", "a").write(json.dumps({"shot": sid, "chosen": seed, "passed": passed,
                "tried": {k: (x["score"], x["reasons"]) for k, x in rec["tried"].items() if x}}) + "\n")
            log(f"PILIH {sid} seed {seed} (skor {q['score']}{'' if passed else ', BELUM LOLOS: perlu dicek manusia'})")
            if kind == "joget" or ready(v): submit_post(v)
        else:
            ns = max(int(k) for k in rec["tried"]) + 1000; rec["seeds"].append(ns); st.save(); todo.append((sid, ns))
            log(f"QA gagal {sid}: {'; '.join(q['reasons'])[:200]} -> coba seed {ns}")
    for sid, (v, s) in items.items():
        if recs[sid]["chosen"] is None and not any(x == sid for x, _ in todo): decide(sid)
    for v in ({id(v): v for v, s in items.values()}).values():
        if (ready(v) if kind == "ugc" else recs[v["id"]]["chosen"] is not None): submit_post(v)
    while todo or rf or qf:
        while todo and len(rf) < 2:
            sid, sd = todo.pop(0); rf[rp.submit(render_one, m, st, B, items[sid][1], sd, kind)] = (sid, sd)
        done, _ = cf.wait(list(rf) + list(qf), return_when=cf.FIRST_COMPLETED)
        for f in done:
            if f in rf:
                sid, sd = rf.pop(f); js = f.result()
                if js is None:
                    fails[(sid, sd)] = fails.get((sid, sd), 0) + 1
                    if fails[(sid, sd)] >= 3: raise RuntimeError(f"render {sid} seed {sd} gagal 3x")
                    log(f"render {sid}-{sd} gagal, diantrekan lagi"); ensure_tunnel(); todo.append((sid, sd)); continue
                s = items[sid][1]; info = json.load(open(js))
                qf[qp.submit(qa, B, f"{sid}-{sd}", info["di_pod"], s["prompt"], s.get("kunci") if kind == "ugc" else None, kind,
                             str(js).replace(".json", ".mp4"))] = (sid, sd)
            else:
                sid, sd = qf.pop(f); q = f.result(); recs[sid]["tried"][str(sd)] = q; st.save()
                log(f"QA {sid}-{sd}: {'PASS' if q['pass'] else 'FAIL'} {q['score']} {'; '.join(q['reasons'])[:160]}")
                decide(sid)
    for f in posts: f.result()

def post_joget(j, B, st):
    fin = B / "final" / f"{j['id']}.mp4"
    if fin.exists(): return
    sd = st.d["joget"][j["id"]]["chosen"]; mj = B / "mentah" / f"{j['id']}-{sd}.json"; scp_to(mj, f"{R}/in/{mj.name}")
    ssh(f"cd {R} && ([ -s out/{j['id']}-60.mp4 ] || {CPY} alat/pasca-joget.py in/{mj.name} out/{j['id']}-60.mp4 --ssh lokal --url http://127.0.0.1:18188 --tanpa-dlss) && "
        f"E='-c:v libx264 -crf 17 -preset slow'; ffmpeg -hide_banner -encoders 2>/dev/null | grep -q h264_nvenc && E='-c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 17 -b:v 0'; "
        f"ffmpeg -v error -y -i out/{j['id']}-60.mp4 -vf scale=1080:1920:flags=lanczos,unsharp=5:5:0.4 -an $E -pix_fmt yuv420p -movflags +faststart -map_metadata -1 out/{j['id']}.mp4",
        timeout=1800)
    scp_from(f"{R}/out/{j['id']}.mp4", fin); log(f"JADI {fin} (senyap)")

def teardown(st):
    pid = st.d.get("pod"); r = None
    run("bash alat/tunel.sh stop", check=False, quiet=True)
    if pid:
        for k in range(3):
            run([SYS, "alat/vast.py", "hapus", str(pid), "--ya"], check=False); time.sleep(8)
            r = run([SYS, "alat/vast.py", "daftar"], check=False)
            if not re.search(rf"id_pod {pid}\b", r.stdout): break
        log("daftar instance: " + (r.stdout.strip().splitlines() or ["?"])[-1])
        st.d["deleted_at"] = time.time(); st.d["pod"] = None; st.d["installed"] = []; st.d["remote"] = False; st.save()
    if not SLOT: (UGC / "jaga.tahan").unlink(missing_ok=True)
    run("bash alat/jaga.sh stop", check=False, quiet=True)

def smoke(st):
    need = [UGC / "prompt/tas/u1s1.txt", UGC / "suara/tas/kunci-u1s1.wav", UGC / "kit/tas/plat-u1.png", UGC / "kit/tas/wajah.png", UGC / "kit/tas/badan-u1.png", UGC / "kit/tas/produk.png"]
    if [f for f in need if not f.exists()]:
        sys.exit("--smoke needs sample inputs from an earlier run inside .pack/ugc (prompt/tas, suara/tas, kit/tas). Not available on a fresh install: use a real 1-video batch instead.")
    t0 = st.d["rented_at"]; install(st, "ugc"); ready = time.time() - t0
    log(f"SIAP RENDER {ready:.0f} dtk sesudah sewa (UGC)")
    tiny = ROOT / "work/smoke"; tiny.mkdir(exist_ok=True)
    base = [SYS, "alat/kirim.py", "--prompt", str(UGC / "prompt/tas/u1s1.txt"), "--kunci", str(UGC / "suara/tas/kunci-u1s1.wav"),
            "--ref", str(UGC / "kit/tas/plat-u1.png"), "--ref", str(UGC / "kit/tas/wajah.png"), "--ref", str(UGC / "kit/tas/badan-u1.png"),
            "--ref", str(UGC / "kit/tas/produk.png"), "--seed", "1", "--mp", "0.1", "--url", URL]
    ensure_tunnel(); r = run(base + ["--keluar", str(tiny / f"smoke{SLOT}-ugc.mp4")], check=False); log("smoke UGC: " + (r.stdout.strip().splitlines() or ["?"])[-1])
    js = tiny / f"smoke{SLOT}-ugc.json"
    if js.exists():   # on-pod QA + on-pod RIFE + NVENC timing on the tiny clip
        info = json.load(open(js)); scp_to(UGC / "prompt/tas/u1s1.txt", f"{R}/in/u1s1.txt"); scp_to(UGC / "suara/tas/kunci-u1s1.wav", f"{R}/in/kunci-u1s1.wav")
        t1 = time.time(); r = ssh(f"cd {R} && {QPY} alat/qa.py clip {COMFY}/{info['di_pod']} --kind ugc --prompt in/u1s1.txt --kunci in/kunci-u1s1.wav 2>&1 | tail -2", check=False, timeout=900)
        log(f"smoke QA di pod {time.time()-t1:.0f} dtk: {r.stdout.strip()[-200:]}")
        scp_to(js, f"{R}/in/smoke.json"); t1 = time.time()
        r = ssh(f"cd {R} && {CPY} alat/pasca-ugc.py in/smoke.json out/smoke-60.mp4 --ssh lokal --url http://127.0.0.1:18188 --tanpa-dlss 2>&1 | tail -1", check=False, timeout=900)
        log(f"smoke RIFE di pod {time.time()-t1:.0f} dtk: {r.stdout.strip()[-160:]}")
        t1 = time.time()
        r = ssh(f"cd {R} && ffmpeg -v error -y -i out/smoke-60.mp4 -c:v h264_nvenc -cq 19 out/smoke-nvenc.mp4 && echo NVENC-OK; PATH={R}/bin:$PATH ffmpeg -hide_banner -filters 2>/dev/null | grep -cw ass", check=False, timeout=300)
        log(f"smoke NVENC {time.time()-t1:.0f} dtk: {r.stdout.strip()} {r.stderr.strip()[-160:]}")
    install(st, "joget"); log(f"SIAP RENDER UGC+JOGET {time.time()-t0:.0f} dtk sesudah sewa")
    ensure_tunnel(); r = run(base + ["--keluar", str(tiny / f"smoke{SLOT}-ugc-after-joget.mp4")], check=False)
    log("smoke UGC sesudah pasang joget: " + (r.stdout.strip().splitlines() or ["?"])[-1])
    st.d["smoke"] = {"ready_ugc_s": round(ready), "ready_all_s": round(time.time() - t0)}; st.save()

def run_shard(o, pl, B, m, st):
    if o.smoke: m["cost_cap_usd"] = min(1.0, m["cost_cap_usd"])
    try:
        pod_up(m, st)
        if o.smoke: return smoke(st)
        if pl["ugc"] or pl["joget"]:
            install(st, "ugc"); remote_setup(st); upload_inputs(pl, B, st)
        if pl["ugc"]: run_queue(m, pl, B, st, "ugc")
        if pl["joget"]: install(st, "joget"); run_queue(m, pl, B, st, "joget")
        log(f"SHARD SELESAI. Perkiraan biaya GPU ${spend(st):.2f}")
    finally:
        log(f"teardown (biaya GPU ~${spend(st):.2f})"); teardown(st)

def main():
    global LOG
    a = argparse.ArgumentParser(); a.add_argument("manifest"); a.add_argument("--sampai", default="semua"); a.add_argument("--tahap", default="")
    a.add_argument("--dry", action="store_true"); a.add_argument("--smoke", action="store_true")
    a.add_argument("--pods", type=int, default=1); a.add_argument("--shard", type=int, default=0)
    o = a.parse_args()
    check_pack(strict=not o.dry)
    pl = P.plan(o.manifest); m = pl["manifest"]; B = ROOT / "batch" / pl["name"]
    shards, load = shard_plan(pl, o.pods)
    if o.shard:   # child process: only this shard's videos, own state/log/pod, cap split evenly
        keep = set(shards[o.shard - 1]); pl["ugc"] = [v for v in pl["ugc"] if v["id"] in keep]; pl["joget"] = [j for j in pl["joget"] if j["id"] in keep]
        m["cost_cap_usd"] = m["cost_cap_usd"] / o.pods
    LOG = B / f"batch{'-' + SLOT if SLOT else ''}.log"; st = State(B / f"state{'-' + SLOT if SLOT else ''}.json")
    def children(extra):
        procs = []
        for k in range(1, o.pods + 1):
            env = dict(os.environ, POD_SLOT=str(k), POD_HOST=f"pod{k}")
            procs.append(subprocess.Popen([sys.executable, __file__, o.manifest, "--pods", str(o.pods), "--shard", str(k), *extra],
                                          env=env, stdout=open(B / f"shard-{k}.out", "a"), stderr=subprocess.STDOUT))
            time.sleep(6)   # stagger rentals so shards do not grab the same offer
        return [p.wait() for p in procs]
    if o.tahap == "teardown":
        if o.pods > 1 and not o.shard: children(["--tahap", "teardown"]); return
        return teardown(st)
    nshots = sum(len(v["shots"]) for v in pl["ugc"])
    log(f"batch {pl['name']}: {len(pl['ugc'])} video UGC ({nshots} shot), {len(pl['joget'])} joget; batas biaya ${m['cost_cap_usd']:.2f}"
        + (f"; {o.pods} pod" if o.pods > 1 and not o.shard else ""))
    if o.dry:
        if pl.get("missing_templates"): log("WARNING: prompt templates missing (private, see lib/prompts/README.md): " + ", ".join(pl["missing_templates"]))
        prep(pl, B, True)
        if o.pods > 1:
            for k, (ids, w) in enumerate(zip(shards, load), 1): log(f"[dry] pod{k}: {len(ids)} video, perkiraan GPU {w/60:.0f} mnt: {', '.join(ids)}")
        else:
            for v in pl["ugc"]:
                for s in v["shots"]: log(f"[dry] antre {s['id']} seeds {s['seeds']} {'(punggung)' if s['worn_back'] else ''}")
            for j in pl["joget"]: log(f"[dry] antre {j['id']} seeds {j['seeds']}")
        return
    if pl.get("missing_templates"): sys.exit("PROMPT TEMPLATES MISSING: " + ", ".join(pl["missing_templates"]) + "  (private files, see lib/prompts/README.md)")
    if not o.smoke and not o.shard: prep(pl, B, False)
    if o.sampai == "prep": return
    if o.pods > 1 and not o.shard and not o.smoke:
        rc = children([]); log(f"semua shard selesai, kode keluar {rc}; final di {B / 'final'}")
        r = run([SYS, "alat/vast.py", "daftar"], check=False); log("daftar instance: " + (r.stdout.strip().splitlines() or ['?'])[-1]); return
    run_shard(o, pl, B, m, st)

if __name__ == "__main__":
    main()
