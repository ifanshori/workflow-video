#!/usr/bin/env python3
"""plan.py: turn manifest.yaml + product.json + lib/ into a batch work folder (scripts, dialog, prompts, rakit files).

  bin/plan.py manifest.yaml            # writes batch/<name>/plan.json, dialog-*.json, scripts.md (no paid calls)
  bin/plan.py manifest.yaml --prompts  # also writes prompts/rakit files once kunci tracks exist (needs suara/bicara.json)

All paths in the manifest are relative to the repo root.
"""
import json, os, re, sys, pathlib, yaml
ROOT = pathlib.Path(os.environ.get("AFFILIATE_ROOT") or pathlib.Path(__file__).resolve().parent.parent)
LIB = ROOT / "lib"
NEG = re.compile(r"\b(no|not|never|without|nothing|nobody|cinematic|moody|golden|bokeh)\b", re.I)

def load_manifest(p):
    m = yaml.safe_load(open(p))
    m.setdefault("hook_shots", [1]); m.setdefault("hook_seeds", 2); m.setdefault("qa_retries", 2)
    m.setdefault("character", "sasa"); m.setdefault("joget_character", "mei"); m.setdefault("gpu", "RTX 5090")
    m.setdefault("on_demand", True); m.setdefault("cost_cap_usd", 3.0); m.setdefault("max_price", 0.75)
    m.setdefault("angles", "lib/scripts/angles-soft-bag.json"); m.setdefault("seed_base", 4100)
    # mass production: ugc_auto: N / joget_auto: N expand into videos from the library (no new images per video):
    # angle i % A; from the 2nd round on the location and outfit rotate so repeated angles look different.
    if m.get("ugc_auto"):
        angles = [k for k, x in json.load(open(ROOT / m["angles"])).items() if isinstance(x, dict)]
        ch = json.load(open(LIB / "characters" / m["character"] / "character.json")); outs = list(ch["outfits"])
        locs = sorted(d.name for d in (LIB / "locations").iterdir() if (d / "plat.png").exists())
        m["ugc"] = list(m.get("ugc") or [])
        for i in range(int(m["ugc_auto"])):
            v = {"id": f"ugc-a{i+1}", "angle": angles[i % len(angles)]}
            r = i // len(angles)
            if r: v.update(location=locs[(i + r) % len(locs)], outfit=outs[(i + r) % len(outs)])
            m["ugc"].append(v)
    if m.get("joget_auto"):
        jc = json.load(open(LIB / "characters" / m["joget_character"] / "character.json")); stills = [k for k, x in jc["stills"].items() if isinstance(x, dict)]
        trends = json.load(open(LIB / "trends.json")); tl = m.get("joget_trends") or [k for k, x in trends.items() if isinstance(x, dict)]
        m["joget"] = list(m.get("joget") or [])
        for i in range(int(m["joget_auto"])):
            t = tl[i % len(tl)]; segs = trends[t]["segments"]
            m["joget"].append({"id": f"joget-a{i+1}", "trend": t, "still": stills[i % len(stills)], "segment": segs[(i // len(stills)) % len(segs)]})
    return m

def tmpl_path(name):
    """Prompt templates are private (derived from the paid recipe pack's prompt format): lib/prompts/<name>, or $PROMPT_TEMPLATES_DIR/<name>."""
    for d in (os.environ.get("PROMPT_TEMPLATES_DIR"), str(LIB / "prompts")):
        if d and (pathlib.Path(d) / name).exists(): return pathlib.Path(d) / name
    return None

def need_tmpl(name):
    p = tmpl_path(name)
    if not p: sys.exit(f"PROMPT TEMPLATE MISSING: {name}. It is not part of the public repo; see lib/prompts/README.md (private overlay).")
    return p.read_text()

def fill(t, prod):
    t = t.replace("{price_spoken}", prod["price_spoken"]).replace("{price_text}", prod["price_text"]).replace("{name}", prod["name"])
    return re.sub(r"\{f\.(\w+)\}", lambda mm: prod["features"][mm.group(1)], t)

def ts(x): return f"00:{x:06.3f}"

def plan(mpath, with_prompts=False):
    m = load_manifest(mpath); name = m["name"]; B = ROOT / "batch" / name
    for d in ("suara", "prompt", "mentah", "pasca", "rakit", "final", "qa", "penuntun", "kit"): (B / d).mkdir(parents=True, exist_ok=True)
    prod = json.load(open(ROOT / m["product"])); angles = json.load(open(ROOT / m["angles"]))
    actions = json.load(open(LIB / "prompts/actions.json"))
    ch = json.load(open(LIB / "characters" / m["character"] / "character.json"))
    out = {"name": name, "product": prod["slug"], "ugc": [], "joget": [], "manifest": m}
    md = [f"# {prod['name']} — {name}\n", f"Harga {prod['price_text']}. Tokoh rekaan {ch['name']}; tanpa klaim pembeli, tanpa label AI di video.\n"]
    for vi, v in enumerate(m.get("ugc", [])):
        ang = angles[v["angle"]]; loc_id = v.get("location", ang["location"]); outfit_id = v.get("outfit", ang["outfit"])
        loc = json.load(open(LIB / "locations" / loc_id / "location.json")); outfit = ch["outfits"][outfit_id]
        vid = v["id"]; shots = []
        dialog = {"tokoh": f"{ch['name']} (tokoh rekaan, BUKAN pembeli)", "produk": prod["name"], "voice_id": ch["voice"]["voice_id"],
                  "model_id": ch["voice"]["model_id"], "language_code": "id", "settings": ch["voice"]["settings"], "baris": []}
        md.append(f"\n## {vid} — {v['angle']} ({loc_id}) · hook: {ang['hook']}\n")
        for li, ln in enumerate(v.get("lines") or ang["lines"]):
            sid = f"{vid}-s{li+1}"; say = fill(ln["say"], prod); sub = fill(ln["sub"], prod)
            for bad in prod.get("forbidden_claims", []):
                if bad.lower() in say.lower(): sys.exit(f"DITOLAK: {sid} memuat klaim terlarang '{bad}'")
            dialog["baris"].append({"shot": sid, "tempat": loc_id, "teks": say})
            a = actions[ln["action"]]; props = dict(prod.get("props", {})); props.update(ln.get("props", {}))
            nseeds = m["hook_seeds"] if (li + 1) in m["hook_shots"] else 1
            seeds = [m["seed_base"] + vi * 100 + li * 10 + k for k in range(nseeds)]
            shots.append({"id": sid, "say": say, "sub": sub, "action": ln["action"], "worn_back": bool(a.get("worn_back")),
                          "seeds": seeds, "props": props, "plate": str(LIB / "locations" / loc_id / "plat.png"),
                          "face": str(LIB / "characters" / ch["id"] / ch["face"]), "body": str(LIB / "characters" / ch["id"] / outfit["image"]),
                          "product": str(ROOT / prod["photos"]["clean"]), "prompt": str(B / "prompt" / f"{sid}.txt"),
                          "kunci": str(B / "suara" / f"kunci-{sid}.wav")})
            md.append(f"{li+1}. {sub.replace('|', ' ')}  _(aksi: {ln['action']})_")
        json.dump(dialog, open(B / "suara" / f"dialog-{vid}.json", "w"), indent=1, ensure_ascii=False)
        tags = " ".join(prod.get("caption_tags", []))
        md.append(f"\n**Caption:** {fill(v.get('caption', ang.get('caption', prod['name'] + ' cuma {price_text}, cek keranjang kuning ya!')), prod)}\n{tags}")
        out["ugc"].append({"id": vid, "angle": v["angle"], "location": loc_id, "loc": loc, "outfit": outfit, "shots": shots,
                           "take": str(B / "suara" / f"take-{vid}.mp3"), "dialog": str(B / "suara" / f"dialog-{vid}.json")})
    trends = json.load(open(LIB / "trends.json"))
    jc = json.load(open(LIB / "characters" / m["joget_character"] / "character.json"))
    for ji, j in enumerate(m.get("joget", [])):
        tr = trends[j["trend"]]; st = jc["stills"][j["still"]]; loc = json.load(open(LIB / "locations" / st["location"] / "location.json"))
        jt = tmpl_path("joget.tmpl")
        if not jt: out.setdefault("missing_templates", []).append("joget.tmpl")
        else:
            pr = jt.read_text().format(
                char_name=jc["name"], char_desc=jc["description"], outfit=st["outfit"], outfit_short=st["outfit_short"],
                product_worn=prod["worn_text"], product_short=prod["short"], product_short_worn=prod["worn_short"], place=loc["place"],
                place_short=loc["place_short"], place_short_cap=loc["place_short"][0].upper() + loc["place_short"][1:], framing=tr["framing"],
                moves=tr["moves"], product_motion_line=prod["joget_motion_line"], light=loc["light"], keep=loc["keep"])
            if NEG.search(pr): sys.exit(f"DITOLAK: kata negatif di prompt joget {j['id']}: {NEG.findall(pr)}")
            (B / "prompt" / f"{j['id']}.txt").write_text(pr)
        out["joget"].append({"id": j["id"], "trend": j["trend"], "source": tr["source_video"], "crop": j.get("crop", tr["guide_crop"]),
                             "start": j.get("segment", tr["segments"][0]), "still": str(LIB / "characters" / jc["id"] / st["image"]),
                             "face": str(LIB / "characters" / jc["id"] / jc["face"]), "prompt": str(B / "prompt" / f"{j['id']}.txt"),
                             "guide": str(B / "penuntun" / f"{j['id']}.mp4"), "seeds": [m["seed_base"] + 900 + ji * 10 + k for k in range(m["hook_seeds"])]})
        md.append(f"\n## {j['id']} — tren {tr['name']} (senyap)\nSound di TikTok: {tr['tiktok_sound_search']}. Sumber gerak: {tr['source_video']}")
    (B / "scripts.md").write_text("\n".join(md) + "\n")
    missing = [p for v in out["ugc"] for s in v["shots"] for p in (s["plate"], s["face"], s["body"], s["product"]) if not os.path.exists(p)]
    missing += [p for j in out["joget"] for p in (j["still"], j["face"]) if not os.path.exists(p)]
    out["missing_images"] = sorted(set(missing))
    if out["ugc"] and not tmpl_path("ugc-shot.tmpl"): out.setdefault("missing_templates", []).append("ugc-shot.tmpl")
    if out.get("missing_templates"): out["missing_templates"] = sorted(set(out["missing_templates"]))
    if with_prompts: write_prompts(out, prod, ch, B)
    json.dump(out, open(B / "plan.json", "w"), indent=1, ensure_ascii=False)
    return out

def write_prompts(out, prod, ch, B):
    bic = json.load(open(B / "suara" / "bicara.json"))
    tmpl = need_tmpl("ugc-shot.tmpl")
    actions = json.load(open(LIB / "prompts/actions.json"))
    for v in out["ugc"]:
        loc = v["loc"]
        for s in v["shots"]:
            t0, t1 = bic[s["id"]]; a = actions[s["action"]]
            def f(x): return x.replace("{P}", "<Subject 2>").format(**s["props"]) if "{" in x else x
            pr = tmpl.format(char_name=ch["name"], char_age=ch["age"], char_desc=ch["description"], outfit=v["outfit"]["text"],
                             product_subject=prod["subject"], place=loc["place"], room=loc["room"], product_retention=prod["retention"],
                             light=loc["light"], start=f(a["start"]), act=f(a["act"]), end=f(a["end"]), line=re.sub(r"\[[^\]]*\]\s*", "", s["say"]),
                             t0=ts(t0), t1=ts(t1), product_shape_line=prod["shape_line"])
            chk = re.sub(r"<d>.*?</d>", "", pr, flags=re.S)
            if NEG.search(chk): sys.exit(f"DITOLAK: kata negatif di prompt {s['id']}: {NEG.findall(chk)}")
            pathlib.Path(s["prompt"]).write_text(pr)

if __name__ == "__main__":
    o = plan(sys.argv[1], "--prompts" in sys.argv)
    n = sum(len(v["shots"]) for v in o["ugc"])
    print(f"plan {o['name']}: {len(o['ugc'])} UGC ({n} shot), {len(o['joget'])} joget -> batch/{o['name']}/plan.json, scripts.md")
    if o.get("missing_templates"): print("PROMPT TEMPLATES MISSING (private, see lib/prompts/README.md): " + ", ".join(o["missing_templates"]))
    if o["missing_images"]: print("GAMBAR BELUM ADA:\n  " + "\n  ".join(o["missing_images"]))
