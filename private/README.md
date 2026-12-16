# private/ — JANGAN dipublikasikan

Folder ini berisi paket berbayar "Paket Komplit OpikPun AI v2.6.4" (lisensi pemakaian pribadi) dan
`affiliate-private-overlay.tgz` (patch/template/aset turunan paket). Repo ini HARUS tetap PRIVATE.
Jangan fork ke publik, jangan ubah visibility repo jadi public, jangan bagikan isi folder ini.

`scripts/prepare-pack.sh` otomatis memakai kedua file ini bila PACK_DIR / PACK_OVERLAY tidak di-set.

`pack/` = isi zip yang sama, sudah dibuka, supaya bisa dibaca langsung di GitHub (semua mesin, semua resep, skills).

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
