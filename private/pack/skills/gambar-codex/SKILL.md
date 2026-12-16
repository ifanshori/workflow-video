---
name: gambar-codex
description: Bikin gambar (lembar tokoh, plat lokasi, keyframe, still patokan) lewat Codex CLI dengan model gambar yang dikunci, satu perintah untuk satu gambar atau satu set yang saling nyambung, dengan pemeriksaan bahwa modelnya benar dan tiap gambar memang dibuat sesi itu. Pakai saat resep paket OpikPun AI butuh gambar dan pemilik memilih Codex, atau saat diminta "bikin gambar pake codex".
---

# gambar-codex: gambar lewat Codex CLI

Dipakai resep Paket Komplit OpikPun AI untuk lembar tokoh, plat lokasi, keyframe, dan still patokan.
Butuh: Codex CLI yang sudah login (langganan ChatGPT yang memuat Codex). Tidak ada biaya per gambar di luar langganan itu.

```bash
~/.claude/skills/gambar-codex/alat/gambar.sh <folder-keluar> <berkas-prompt | "prompt langsung">
```

## Kenapa lewat skrip, bukan `codex exec` langsung

- Model bawaan Codex di `~/.codex/config.toml` bisa saja bukan model gambar yang kamu mau. Skrip selalu memasang
  `-m` (bawaan `gpt-6.2-sol`; ganti dengan `CODEX_IMAGE_MODEL=<model>` kalau akunmu memakai nama lain, lihat
  `~/.codex/models_cache.json`), lalu **membaca log sesi** dan gagal keras kalau ada model lain yang terpakai.
- `codex exec` yang dijalankan dari skrip menunggu stdin dan diam selamanya kalau stdin tidak ditutup. Skrip memakai `</dev/null`.
- Dua set yang jalan bersamaan pernah saling tertukar gambar (byte-per-byte sama). Skrip mencocokkan md5 tiap PNG baru
  dengan `~/.codex/generated_images/<sesi-ini>/`; yang tidak cocok keluar `GAGAL … tertukar` (exit 4).

## Menulis prompt

- **Satu set = satu panggilan.** Lima foto dari tempat yang sama diminta dalam satu prompt, supaya lantai, perabot,
  dan cahayanya konsisten. Lima panggilan terpisah = lima tempat berbeda.
- **Acuan:** taruh gambar acuan di folder keluar dan tulis "Open and look at acuan-x.png first … the same person as in acuan-x.png".
- **Sebut nama berkasnya** (`1-ruang-tamu.png`, `2-dapur.png`) dan **tulis rasio dengan kata** ("vertical 9:16 portrait",
  "square 1:1", "landscape 16:9"); rasio yang ditulis dengan kata dipatuhi.
- Foto yang harus tampak asli: "an ordinary smartphone snapshot", sebut sumber cahayanya, "slightly tilted handheld framing".
- Tambahkan "no watermark, no brand logos"; tulisan di gambar cukup satu kata atau label polos.
- Wajah tokoh dari **ciri yang ditulis**, bukan foto orang nyata.

## Angka terukur

- Satu gambar 1:1 tanpa acuan ±40–70 detik termasuk start Codex, 1254×1254 PNG; dengan satu acuan ±2 menit.
- Alat gambarnya membuat satu gambar per panggilan alat; set lima gambar dibuat bergiliran dalam satu sesi (±3–4 menit).

## Menjalankan banyak

```bash
~/.claude/skills/gambar-codex/alat/banyak.sh daftar.tsv 4
```
`daftar.tsv` = satu baris per set: `<folder-keluar><TAB><berkas-prompt>`. Folder yang sudah berisi PNG dilewati, jadi aman
diulang sesudah gagal. Ringkasan per set ada di `<folder>/.hasil`. Jalankan di latar belakang.

## Sesudah jadi

Periksa dengan mata (lembar kontak kecil lewat `ffmpeg … hstack`), terutama wajah, jumlah jari, tulisan, dan cuaca.
Log `.codex-*.log` di folder keluar boleh dibuang kalau sudah tidak perlu.
