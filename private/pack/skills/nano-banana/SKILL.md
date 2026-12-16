---
name: nano-banana
description: Bikin atau sunting gambar dengan Nano Banana (gambar Gemini) memakai langganan Google AI milik pemilik, utamanya lewat Google Flow di browser (gambar gratis, tidak memotong kredit; prompt siap tempel di flow-prompt.md), atau lewat aplikasi Gemini di browser, atau Antigravity CLI `agy` tanpa browser. Set gambar yang harus nyambung (frame awal–akhir, satu tokoh, satu tempat) dibuat di SATU percakapan. Pakai saat resep paket OpikPun AI butuh gambar dan pemilik memilih Nano Banana, atau saat diminta "bikin gambar pake nano banana / gemini".
---

# nano-banana: gambar Gemini (langganan Google AI)

Dipakai resep Paket Komplit OpikPun AI untuk plat lokasi, keyframe adegan, dan suntingan foto.
Hasilnya cenderung lebih alami seperti foto HP; Codex (`gambar-codex`) lebih patuh pada perintah yang dilebih-lebihkan
dan lebih mirip wajah acuan di lembar karakter. Pilih salah satu per proyek.

## Aturan paling penting: set yang nyambung = SATU percakapan

Frame awal dan frame akhir satu shot, beberapa sudut dari satu tempat, beberapa pose satu tokoh: buat **di percakapan
yang sama**, permintaan berikutnya berangkat dari gambar sebelumnya. Percakapan baru tiap gambar = tokoh/tempat
berbeda tiap gambar.

## Jalur 1 (utama): Google Flow di browser (flow.google.com)

Flow (alat Google untuk video dan gambar) juga memakai Nano Banana Pro. Terukur 27 Nov 2026 (akun Google AI Pro):
**membuat gambar tidak memotong kredit Flow** (kredit tetap 1.050 sesudah 3 gambar; panduan biaya di dalam Flow menulis
gambar Nano Banana 0 kredit, yang memakai kredit hanya video), ±35 detik per gambar.

Prompt siap tempel untuk satu set (tokoh, plat, tokoh di plat, sudut lain, sunting) ada di **`flow-prompt.md`** di folder
skill ini. Isi bagian `{{...}}`, lalu tempel satu per satu di obrolan proyek yang sama.

1. Buka https://flow.google.com → **New project**. Satu proyek = satu set yang harus nyambung (tokoh dan tempatnya).
2. Ketik permintaan di kotak obrolan kanan ("What do you want to create?"), mis. "Create one image with Nano Banana Pro,
   portrait 9:16: …". Gambar berikutnya di obrolan yang sama boleh memakai gambar sebelumnya sebagai acuan: "using the two
   images you just made as references: the exact same woman … sitting on the bench of the exact same warung …".
   Terukur: tokoh (wajah, hijab, baju, sepatu) dan tempat (meja, toples, atap, sudut kamera) tetap sama di gambar gabungan.
3. **Jangan memberi nama pada lokasi di prompt** ("call this location Warung Pagi"): Flow menulis nama itu jadi papan
   bertulisan di gambar. Resep melarang tulisan di plat. Nama tokoh aman selama tidak diminta tertulis.
4. Unduh: buka gambarnya → ikon unduh → **1K (ukuran asli)** atau **2K (upscale, gratis)**. 4K hanya untuk paket tertinggi.
   Pakai 2K untuk plat dan acuan wajah. Pindahkan berkas dengan nama persis hasil unduhan ke folder proyek, lalu beri nama
   sesuai resep (`plat/...`, `acuan/...`).
5. Biarkan "Visible watermarking" (menu akun) mati supaya tidak ada tanda air di gambar.
6. Videonya tetap dirender di H3 sesuai resep; video Veo/Omni di Flow memakai kredit dan bukan bagian resep ini.

## Jalur 2: aplikasi Gemini di browser (gemini.google.com)

Bisa dikerjakan pemilik sendiri, atau oleh agen yang punya alat kendali browser (mis. Claude in Chrome) di browser
yang sudah login ke akun Google pemilik.

1. Buka https://gemini.google.com/app, chat baru. Pastikan akunnya punya paket Google AI yang memuat pembuatan gambar.
2. **+** (Upload and tools) → **Create image**. Pilih mode model tertinggi yang tersedia.
3. Rasio: tombol "Aspect ratio" untuk gambar dari nol; untuk suntingan foto biarkan kosong (hasil mengikuti foto acuan).
4. Foto acuan: unggah lewat **+**. Prompt sunting gaya "edit the attached photo … change ONLY …" dipahami dengan baik.
5. Kirim prompt (prompt panjang diratakan jadi satu baris; Enter = kirim). Tunggu ±30–40 detik.
6. **Unduh ukuran penuh**: klik gambarnya → ikon unduh → "Downloading full size…". Jangan memakai tangkapan layar
   sebagai hasil (resolusinya kecil). Pindahkan berkas dengan **nama persis** hasil unduhan itu ke folder proyek.
7. Kalau Gemini menolak karena batas harian, berhenti dan lanjut besok; jangan pindah ke API berbayar tanpa izin pemilik.

## Jalur 3: Antigravity CLI `agy` (tanpa browser)

```bash
cd <folder-keluar>
agy -p "Use your image generation tool to create one image: <rasio dengan kata>, <prompt>. \
Save it in the current directory as <nama>.png. Reply with the file path and pixel size." \
  --dangerously-skip-permissions --output-format json > .agy-<nama>.json
```
- Jalankan dari folder keluar; acuan ditaruh di folder itu dan disebut di prompt ("Open and look at acuan.png first …").
- Rasio dengan kata: "vertical 9:16 portrait", "square 1:1". Terukur: 1:1 = 1024×1024, 9:16 = 768×1376 (lebih kecil dari jalur browser).
- Gambar berikutnya yang harus nyambung: `agy --conversation <conversation_id dari .agy-*.json> -p "..."`.
  Jangan `-c`/`--continue` kalau ada sesi lain yang juga memakai agy.
- Cek berkasnya benar-benar ada sesudah tiap panggilan. Kuota gambar agy terpisah dan bisa habis (reset beberapa jam).

## Jebakan yang sudah ketemu

- Gemini menggambar ulang **seluruh** gambar tiap suntingan. Untuk frame awal–akhir yang latarnya harus identik piksel,
  buat plat kosong dulu, tambahkan orang ke plat itu, lalu kunci latarnya di luar AI.
- Model gambar suka menambah hujan, orang, atau benda yang tidak diminta: periksa tiap hasil sebelum dipakai render.
- Wajah tokoh dari **ciri yang ditulis**, bukan foto orang nyata tanpa izin.
