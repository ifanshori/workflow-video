#!/usr/bin/env python3
"""unpack_pack.py <pack folder|zip> <out dir> [--all <install dir>]

Prepares the user's OWN copy of the paid recipe pack for use by this pipeline.
The pack ships its tool scripts embedded in the recipe guides (e.g. 6-ugc/*-AI.md) between <<<BERKAS path>>> ... <<<AKHIR>>> markers.

Default (pipeline, unchanged): writes the embedded files of cepat-pi-h3/6-ugc and cepat-pi-h3/4-joget to <out>/ugc and <out>/joget
(same result as the pack's own extraction instructions).

--all <install dir> (added by prepare-pack.sh): installs the WHOLE pack into <install dir>:
  <install dir>/<engine>/<recipe>/   for engine in cepat-pi-h3, kualitas-prism and recipe in
                                     1-komika 2-drama 3-dracin 4-joget 5-lipsync 6-ugc 7-sejarah
                                     = the recipe's own files (guide, contoh/, PDF) + its embedded tool/template files
                                     (a recipe without embedded blocks is just copied)
  <install dir>/skills/              pack skills (gambar-codex, nano-banana, cek-video-agy)
  <install dir>/BACA-DULU.txt, NOTICE.txt
These extra folders are pristine copies of the pack (not patched); <install dir>/ugc and <install dir>/joget are not touched by --all.
"""
import pathlib, re, shutil, sys, zipfile, tempfile

ENGINES = ("cepat-pi-h3", "kualitas-prism")
BLOCK = r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$"

def materialize(src):
    src = pathlib.Path(src).expanduser()
    if src.is_file() and src.suffix == ".zip":
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="pack-")); zipfile.ZipFile(src).extractall(tmp); src = tmp
    if not src.exists(): sys.exit(f"PACK_DIR {src} does not exist")
    return src

def find_engine(src):
    src = materialize(src)
    hits = [p for p in [src, *src.rglob("*")] if p.is_dir() and (p / "6-ugc").is_dir() and (p / "4-joget").is_dir()]
    pref = [p for p in hits if p.name == "cepat-pi-h3"]
    if pref or hits: return (pref or hits)[0]
    sys.exit(f"PACK_DIR {src}: no engine folder (cepat-pi-h3) containing 6-ugc/ and 4-joget/ found. Point PACK_DIR at the unzipped 'Paket-Komplit-OpikPun-AI-v2.6.4' folder (or its .zip).")

def find_root(src):
    """Pack root = folder that holds the engine folders (or the pack itself given as an engine folder's parent)."""
    src = materialize(src)
    for p in [src, *sorted(x for x in src.rglob("*") if x.is_dir())]:
        if any((p / e).is_dir() for e in ENGINES): return p
    if src.name in ENGINES: return src.parent
    sys.exit(f"PACK_DIR {src}: no engine folder (cepat-pi-h3 / kualitas-prism) found.")

def embedded(md):
    return re.findall(BLOCK, md.read_text(encoding="utf-8"), flags=re.S | re.M)

def write_embedded(blocks, dst_root, guard):
    n = 0
    for jalur, isi in blocks:
        p = (dst_root / jalur).resolve()
        if guard not in p.parents: sys.exit(f"refusing path outside output dir: {jalur}")
        p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8"); n += 1
    return n

def install_all(src, inst):
    root = find_root(src); inst = pathlib.Path(inst).resolve(); inst.mkdir(parents=True, exist_ok=True)
    problems = []
    for eng in ENGINES:
        ed = root / eng
        if not ed.is_dir(): problems.append(f"engine {eng} missing"); continue
        for rec in sorted(d for d in ed.iterdir() if d.is_dir()):
            dst = inst / eng / rec.name; dst.mkdir(parents=True, exist_ok=True)
            shutil.copytree(rec, dst, dirs_exist_ok=True)
            copied = sum(1 for f in rec.rglob("*") if f.is_file())
            mds = sorted(rec.glob("*-AI.md")); n = 0
            for md in mds: n += write_embedded(embedded(md), dst, inst)
            total = sum(1 for f in dst.rglob("*") if f.is_file())
            print(f"{eng}/{rec.name}: {copied} pack files copied + {n} embedded files -> {total} files in {dst}")
            if mds and n == 0: problems.append(f"{eng}/{rec.name}: guide has no embedded files")
    if (root / "skills").is_dir():
        shutil.copytree(root / "skills", inst / "skills", dirs_exist_ok=True)
        print(f"skills: {sum(1 for f in (inst / 'skills').rglob('*') if f.is_file())} files -> {inst / 'skills'}")
    else: problems.append("skills/ missing")
    for name in ("BACA-DULU.txt", "NOTICE.txt"):
        if (root / name).is_file(): shutil.copy2(root / name, inst / name)
        else: problems.append(f"{name} missing")
    for p in problems: print(f"WARNING: {p}", file=sys.stderr)
    return 1 if any("missing" in p for p in problems) else 0

def main():
    args = sys.argv[1:]; all_dst = None
    if "--all" in args:
        i = args.index("--all")
        if i + 1 >= len(args): sys.exit(__doc__)
        all_dst = args[i + 1]; del args[i:i + 2]
    a = [x for x in args if not x.startswith("--")]
    if len(a) != 2: sys.exit(__doc__)
    base = find_engine(a[0]); out = pathlib.Path(a[1]).resolve(); total = 0
    for rec, dst in (("6-ugc", "ugc"), ("4-joget", "joget")):
        mds = sorted((base / rec).glob("*-AI.md"))
        if not mds: sys.exit(f"{base / rec}: no *-AI.md guide found (is this the real pack?)")
        n = write_embedded(embedded(mds[0]), out / dst, out)
        print(f"{rec}: {n} embedded files -> {out / dst}"); total += n
    if total == 0: sys.exit("no embedded files found: unexpected pack layout")
    if all_dst: sys.exit(install_all(a[0], all_dst))

main()
