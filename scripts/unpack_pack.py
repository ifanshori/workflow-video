#!/usr/bin/env python3
"""unpack_pack.py <pack folder|zip> <out dir>

Prepares the user's OWN copy of the paid recipe pack for use by this pipeline. Nothing from the pack is stored in this repository.
The pack ships its tool scripts embedded in the recipe guides (6-ugc/*-AI.md, 4-joget/*-AI.md) between <<<BERKAS path>>> ... <<<AKHIR>>>
markers; this helper writes those embedded files to <out>/ugc and <out>/joget (same result as the pack's own extraction instructions).
Engine used: cepat-pi-h3 (2-step pi-H3).
"""
import pathlib, re, sys, zipfile, tempfile

def find_engine(src):
    src = pathlib.Path(src).expanduser()
    if src.is_file() and src.suffix == ".zip":
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="pack-")); zipfile.ZipFile(src).extractall(tmp); src = tmp
    if not src.exists(): sys.exit(f"PACK_DIR {src} does not exist")
    hits = [p for p in [src, *src.rglob("*")] if p.is_dir() and (p / "6-ugc").is_dir() and (p / "4-joget").is_dir()]
    pref = [p for p in hits if p.name == "cepat-pi-h3"]
    if pref or hits: return (pref or hits)[0]
    sys.exit(f"PACK_DIR {src}: no engine folder (cepat-pi-h3) containing 6-ugc/ and 4-joget/ found. Point PACK_DIR at the unzipped 'Paket-Komplit-OpikPun-AI-v2.6.4' folder (or its .zip).")

def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 2: sys.exit(__doc__)
    base = find_engine(a[0]); out = pathlib.Path(a[1]).resolve(); total = 0
    for rec, dst in (("6-ugc", "ugc"), ("4-joget", "joget")):
        mds = sorted((base / rec).glob("*-AI.md"))
        if not mds: sys.exit(f"{base / rec}: no *-AI.md guide found (is this the real pack?)")
        n = 0
        for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", mds[0].read_text(encoding="utf-8"), flags=re.S | re.M):
            p = (out / dst / jalur).resolve()
            if out not in p.parents: sys.exit(f"refusing path outside output dir: {jalur}")
            p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8"); n += 1
        print(f"{rec}: {n} embedded files -> {out / dst}"); total += n
    if total == 0: sys.exit("no embedded files found: unexpected pack layout")

main()
