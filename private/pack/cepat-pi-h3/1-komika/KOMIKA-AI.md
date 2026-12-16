> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI CEPAT (mesin pi-H3 2 langkah).** Paket ini punya versi KUALITAS untuk resep yang sama di folder `kualitas-prism/`
> (mesin PRISM 8 langkah, lebih lambat; di shot komika 311 frame kameranya diam, versi cepat merayap). SEBELUM menyewa pod, beri tahu pemilik versi
> mana yang sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi kualitas: berhenti, minta
> ia memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# KOMIKA AI: paket satu berkas (Paket Komplit AI, v1.3, November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop: Claude Code (di terminal atau di aplikasi Claude Desktop Mac/Windows, pilih **Code**, bukan Chat), Codex, Antigravity, atau agen lain yang bisa
> membaca berkas dan menjalankan perintah terminal. Masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin video komika AI pertamaku."**
> Selebihnya agen yang memandu. Kamu cukup menjawab pertanyaannya, memasukkan kunci akunmu sendiri, dan menilai hasilnya.

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu (agen AI: Claude Code, Codex, Antigravity, atau sejenisnya) sedang membantu pemilik laptop ini membuat video
stand-up comedy pendek dengan tokoh AI buatan mereka sendiri, memakai resep yang sudah dipakai produksi sungguhan oleh
Paket Komplit AI: naskah → tokoh (gambar AI) → suara (ElevenLabs) → plat panggung (gambar AI) → render MiniMax H3 di pod GPU
sewaan → pasca 60 fps → rakit → posting.

**Versi 1.3 mengganti mesin render** ke **pi-H3 2 langkah**: UNET ref2va int8 + adapter pi-H3 + node ComfyUI-piFlow
(pi-Flow Scheduler 2 langkah). Susunan lain tetap: LoRA realism 0,5, LoRA MysticXXX 0,8, encoder Molmo2, SigmaShift 12/3,
euler, 1,5 MP 9:16, 4 acuan, audio dikunci T8. Yang perlu kamu tahu sebelum mulai:
- Dengan mesin baru baru SATU shot komika yang dirender dan diukur (311 frame, ±13 dtk, 1,5 MP, laporan uji sesi pi-H3
  Paket Komplit AI, 26 Nov 2026). Temuan lain di berkas ini (prompt, suara, rakit) berasal dari produksi dengan mesin lama.
- **Masalah yang diketahui, obatnya belum terbukti:** di shot 311 frame itu kamera pi-H3 **merayap mendekat**, dari badan
  penuh jadi close-up di ±9 dtk. Mesin lama diam di shot yang sama. Langkah penanganannya ada di §8 dan §10, semuanya
  berlabel "belum diuji". Periksa bingkai awal, tengah, dan akhir di setiap klip.

Berkas ini tidak bergantung pada agen tertentu. Yang kamu butuhkan cuma kemampuan membaca/menulis berkas dan
menjalankan perintah terminal di laptop pemilik. Kalau agenmu tidak bisa menjalankan perintah sendiri, tampilkan
perintahnya satu per satu untuk dijalankan pemilik, lalu baca hasilnya.

Cara kerja dengan berkas ini:

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.** Aturan yang penting tersebar di
   beberapa bagian; yang terlewat baru ketahuan sesudah GPU dibayar.
2. **Bongkar lampiran.** Bagian terakhir berisi semua skrip dan templat, masing-masing di antara baris
   `<<<BERKAS jalur>>>` dan `<<<AKHIR>>>`. Tanyakan pemilik di folder mana proyeknya ditaruh (usul: `~/komika-ai`),
   lalu jalankan pembongkar di §14 dari folder itu. Periksa semua berkas muncul.
3. **Kerjakan fase demi fase (§3 sampai §11), berurutan.** Satu fase selesai dan dinilai pemilik, baru lanjut.
4. **Kunci dan kata sandi:** minta pemilik menyimpannya sendiri ke berkas (mis. `~/.elevenlabs_key`) atau variabel
   lingkungan. Jangan pernah menampilkan, mencetak, mengulang, atau menulis isi kunci ke log atau ke berkas proyek.
5. **Yang berbayar selalu minta izin dulu**, dengan perkiraan biayanya: menyewa pod, membuat suara ElevenLabs,
   membuat gambar. Pod yang sudah tidak dipakai: **hancurkan sendiri lewat `alat/vast.py hapus`** sesudah pemilik setuju (bukan cuma
   dimatikan; disk instance yang mati tetap ditagih).
6. **Satu dulu, baru banyak.** Render satu shot, periksa, baru shot berikutnya. Skrip berhenti di galat pertama;
   jangan diakali.
7. **Periksa hasil sendiri sebelum melapor**: lihat frame-nya, ukur durasinya, dengarkan lewat cek-take.
   Laporkan apa adanya: kalau gagal, katakan gagal beserta pesan galatnya.
8. **Patuhi §1** (aturan isi dan lisensi). Kalau pemilik meminta sesuatu yang melanggarnya, jelaskan singkat dan
   tawarkan versi yang sesuai.

## 1. Aturan isi dan lisensi (wajib)

**MiniMax H3** dipakai di bawah *MiniMax H3 Community License Agreement*
(https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE). Ringkasan yang perlu diketahui pemilik
(ini ringkasan, bukan nasihat hukum; teks lisensinya yang berlaku):

- Syarat pemakaian lengkap ada di teks lisensi di atas; pemilik yang membacanya dan memutuskan. **Lokasi pod GPU bebas**,
  di negara mana pun. Pilih penawaran dengan internet kencang dan biaya bandwidth murah (§7).
- Pemakaian komersial boleh selama omzet produk/layanan di bawah 20 juta dolar AS per tahun.
- Hasil video milik pembuatnya; pembuat juga yang bertanggung jawab atas isinya.
- Kalau hasilnya dipakai di produk komersial, tampilkan tulisan **"MiniMax H3"** (cukup di deskripsi/caption).
- Berkas ini tidak membagikan bobot model apa pun; model diunduh langsung dari sumber resminya.
  NOTICE: *"MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved."*

Model dan node yang dipakai resep ini, masing-masing dengan lisensinya sendiri (cek ulang sebelum dipakai komersial):

| model / node | sumber | lisensi |
|---|---|---|
| minimax_h3_ref2va_pruned_int8_convrot (UNET) | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| pi-H3 2-step adapter (`pi_h3_2step_adapter`) | huggingface.co/Lakonik/pi-H3 | lisensi H3 (MiniMax H3 Community License) |
| ComfyUI-piFlow (node adapter + pi-Flow Scheduler) | github.com/Lakonik/ComfyUI-piFlow | Apache-2.0 |
| Realism People LoRA | huggingface.co/fal/MiniMax-H3-Realism-People-LoRA | lisensi H3 |
| MysticXXX MMH3 V4 | huggingface.co/yufusoft/MysticXXX_MMH3-V4 (civitai.com/models/2856467) | penulis mengizinkan komersial |
| Molmo2-8B H3 encoder | huggingface.co/Alissonerdx/Molmo2-8B-Minimax-H3 | Apache-2.0 |
| VAE video & audio H3 | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| comfyui-minimax-h3-audio-T8 (audio dikunci) | github.com/T8mars/comfyui-minimax-h3-audio-T8 | lihat repo |
| RIFE 4.7 (60 fps) | github.com/Fannovel16/ComfyUI-Frame-Interpolation | lihat repo |
| DLSS5 (opsional) | github.com/Konohamaru04/ComfyUI-NVIDIA-DLSS-Frame-Interpolation | DLL-nya build komunitas, **bukan rilis resmi NVIDIA**. Opsional; tanpa DLSS videonya tetap jadi. |

`pasang-pod.sh` juga memasang node lain (KJNodes, VideoHelperSuite, Molmo2-H3), masing-masing dengan lisensi repositorinya.

**Isi yang tidak boleh dibuat dengan paket ini** (mengikuti *Acceptable Use Policy* H3 dan aturan platform):
- wajah, nama, atau suara orang nyata tanpa izin tertulisnya (termasuk artis, tokoh politik, influencer);
- anak di bawah umur dalam bentuk apa pun; konten seksual;
- hoaks, fitnah, ujaran kebencian, materi SARA;
- video AI yang disamarkan sebagai rekaman asli. **Selalu beri label AI** saat posting.

Tokoh komika di paket ini adalah tokoh rekaan yang kamu buat sendiri di Fase 1.

## 2. Yang dibutuhkan

**Di laptop** (Windows dengan WSL, macOS, atau Linux): agen AI pilihanmu, Python 3.10+, ffmpeg, OpenSSH, curl.
Codex CLI hanya kalau gambar tokoh dan plat mau dibuat lewat Codex (lihat §3).
Agen: periksa satu per satu (`python3 --version`, `ffmpeg -version`, `ssh -V`, `curl --version`; `codex --version`
hanya kalau jalur gambar Codex dipilih), bantu pasang yang belum ada. Laptop biasa cukup; render berat ada di pod.

**Akun** (perkiraan harga November 2026, bisa berubah; cek halaman resminya):

| akun | untuk | perkiraan |
|---|---|---|
| **satu** langganan agen AI pilihanmu | menjalankan langkah-langkah ini (Claude Code, Codex, Antigravity, …) | sesuai layanan; banyak yang mulai ±$20/bulan, ada yang punya paket gratis terbatas |
| pembuat gambar: Codex **atau** Nano Banana (aplikasi Gemini) | gambar tokoh, baju, plat | ikut langganan yang sudah kamu punya; kalau agenmu Codex, jalur Codex tidak butuh akun tambahan |
| ElevenLabs Starter atau lebih | suara (eleven_v4) + Scribe | mulai $6/bulan; pastikan paketmu memuat model eleven_v4 |
| vast.ai | pod GPU RTX 5090 | tarif per jam dan biaya bandwidth tampil di `alat/vast.py cari`; bayar sesuai pakai |

**Pod GPU:** RTX 5090 32 GB sudah cukup (resep ini diproduksi di kartu itu), RAM sistem minimal 40 GB
(lebih lega 64 GB), disk minimal 150 GB, unggah minimal 2 MB/dtk.

**Waktu render (mesin pi-H3 2 langkah, v1.3):** satu shot 311 frame (±13 dtk) di 1,5 MP = **166 detik GPU**. Sumber: laporan
uji sesi pi-H3 Paket Komplit AI, 26 Nov 2026, di pod GPU produksi Paket Komplit AI. Baru satu shot yang diukur; shot lain, pod lain,
dan waktu pasca (§9) belum diukur dengan mesin ini. Waktu pasang pod, antre, unggah, dan pasca tidak termasuk angka itu.
Pemasangan pertama: ±20–40 menit dan unduhan ±55 GB, dua angka itu dihitung waktu resep masih memakai UNET lama (v1.2);
belum diukur ulang sesudah ganti ke UNET ref2va (21,0 GB) dan adapter pi-H3 (0,5 GB).

## 3. Fase 1: Tokoh (sekali saja, dipakai di semua video)

1. Tanyakan ke pemilik: nama tokoh, perempuan/laki-laki, umur (dewasa, 21+), gaya bicara, ciri khas satu
   (tahi lalat, lesung pipit, kacamata), rambut atau kerudung, busana andalan. Tokoh **orang Indonesia**,
   tulis "Indonesian ... with warm brown skin"; tanpa itu model gambar cenderung memberi wajah Eropa.
2. Isi `templat/gambar-tokoh.txt` → `tokoh/prompt.txt`. Tanyakan pemilik mau membuat gambar lewat jalan mana:

   **Jalan A: Codex CLI** (otomatis; butuh Codex yang sudah login). Jalankan dari folder `tokoh/`:
   ```
   cd tokoh && codex exec -m gpt-6.2-sol --skip-git-repo-check --sandbox workspace-write \
     "Use \$imagegen to make the images described below, saved in the current folder. Reply with only the file paths.

   $(cat prompt.txt)" < /dev/null
   ```
   (`-m`: pakai model gambar terbaik yang tersedia di akun Codex pemilik; pembuat paket memakai gpt-6.2-sol.
   `< /dev/null` wajib; tanpa itu Codex menunggu masukan dan diam.)

   **Jalan B: Nano Banana di aplikasi Gemini** (manual; pemilik yang menempel dan mengunduh):
   - Pecah `tokoh/prompt.txt` jadi **empat prompt, satu per gambar**: bagian deskripsi orang + busana + gaya foto
     diulang di tiap prompt, lalu satu kalimat bentuk gambarnya (wajah dekat / tiga perempat / badan utuh / lembar
     tokoh). Buang kalimat "saved in the current folder as ...". Tampilkan keempatnya ke pemilik.
   - Pemilik membuka gemini.google.com, memilih pembuatan gambar (Nano Banana), lalu menempel prompt **satu per satu
     di obrolan yang sama** supaya wajahnya konsisten. Mulai prompt 2 dan seterusnya, minta pemilik juga mengunggah
     gambar wajah yang pertama dan menulis "same person as the uploaded photo".
   - Tiap hasil diunduh ukuran penuh (tombol unduh, bukan tangkapan layar) dan disimpan ke `tokoh/` dengan nama
     `1-wajah.png`, `2-wajah-samping.png`, `3-badan.png`, `4-sheet.png`. Periksa berkasnya ada sebelum lanjut.
3. Tunjukkan keempat gambar ke pemilik. Wajah harus sama di semua gambar. Kalau ada yang beda, ulang yang itu saja.
4. Hasil yang dipakai render: `tokoh/1-wajah.png` (Picture 4) dan `tokoh/4-sheet.png` (Picture 3).

## 4. Fase 2: Naskah

Format yang terbukti: **komika di panggung open mic ngobrol dengan satu penonton** (crowd work), punchline di ujung.

- Bahan: berita ringan atau keseharian (ojol, harga cabai, tetangga, kantor). **Tanpa SARA, tanpa nama orang
  nyata, tanpa partai.**
- **Hook 3 detik pertama.** Penonton memutuskan lanjut atau geser dalam beberapa detik. Tulis satu kalimat hook
  untuk teks besar di layar (mis. "AKU TANYA PENONTON... RUPANYA DIA OJOL!").
- Panjang: versi pendek 15–20 detik (1–2 shot) untuk Reels/Shorts; versi panjang sampai ±70 detik (4–5 shot).
- Ajakan tag teman **di dalam dialog**, bukan di caption saja ("Tag temen kamu yang kayak gini").
- Angka ditulis sebagai kata ("lima belas ribu", bukan "15.000") supaya diucapkan benar.
- Simpan dua berkas: `suara/naskah.txt` (satu kalimat per baris, tanpa tag, untuk cek-take) dan
  `suara/dialog.json` (dari `templat/dialog.json`: kalimat yang sama + tag ekspresi + `[audience laughs]`).

## 5. Fase 3: Suara (dibuat DULU, sebelum GPU)

Suara bawaan H3 terdengar AI. Di resep ini semua suara dibuat ElevenLabs, lalu H3 cuma menggerakkan bibir
mengikuti suara itu (dikunci, keluar persis).

1. **Pilih suara** di ElevenLabs: Voice Library (cari bahasa Indonesia) atau Voice Design (buat dari deskripsi).
   Satu suara komika, satu suara penonton. Catat `voice_id`-nya ke `suara/dialog.json`.
2. **Satu take, semua kalimat sekali jalan** (Text-to-Dialogue, model `eleven_v4`, stability 0; model mendengar
   konteks, jadi jeda dan tawanya alami): `python3 alat/suara.py suara/dialog.json suara/take.mp3`
3. **Cek kata:** `python3 alat/cek-take.py suara/take.mp3 suara/naskah.txt --json suara/jam.json`
   Harus **LOLOS** (semua kalimat ada, urut, tanpa kata tambahan). Gagal → buat take baru, jangan ditambal.
   Minta pemilik mendengarkan; yang menilai rasa suaranya pemilik, bukan skrip.
4. **Potong per shot di jeda hening**, sesudah tawa penonton reda:
   `python3 alat/potong.py hening suara/take.mp3` → pilih titik potong di tengah jeda →
   `python3 alat/potong.py potong suara/take.mp3 15.98 31.90 ...`
   Hasilnya `suara/kunci-a-<N>.wav`, `kunci-b-<N>.wav`, … Satu potongan = satu shot, maksimal ±16 detik.
   N (jumlah frame) otomatis memenuhi syarat H3: N = 17k+5 (192 = 8 dtk, 243 = 10 dtk, 311 = 13 dtk, 362 = 15 dtk, 396 = 16,5 dtk).
   **Dengan mesin pi-H3:** potongan di atas 8 detik (192 frame) berisiko kamera merayap mendekat (§8). `kirim.py` memberi
   PERINGATAN untuk klip seperti itu. Kalau render pertamamu merayap, potong ulang take-nya jadi potongan ≤8 detik (§10 langkah 3).

## 6. Fase 4: Plat panggung (satu plat per shot)

Plat = foto panggung **kosong** yang jadi Picture 1. Tiap shot punya platnya sendiri (sudut duduk penonton yang
berbeda); satu plat jangan dipakai untuk dua shot.

1. Isi `templat/gambar-plat.txt` per shot: kota, tempat duduk kamera (mis. "in the front row on the left, close to
   the stage"), dan isi panggung yang SAMA di semua plat (dinding, gambar di dinding, kursi bar, gelas di atasnya,
   lantai kayu). Benda kecil disebut satu per satu dengan tempatnya; nanti ditulis sama persis di prompt.
2. Buat gambarnya lewat jalan yang sama dengan Fase 1: Codex dari folder `acuan/`, atau Nano Banana di aplikasi
   Gemini (satu prompt per plat, kalimat penyimpanan dibuang, hasil diunduh ukuran penuh) →
   `acuan/plat-a.png`, `plat-b.png`, …
3. **Baju hari ini:** isi `templat/gambar-baju.txt`, salin `tokoh/1-wajah.png` ke `acuan/`. Codex: jalankan dari
   `acuan/`. Nano Banana: pemilik mengunggah `1-wajah.png` bersama promptnya. Simpan hasilnya sebagai
   `acuan/baju.png` (Picture 2). Ganti baju tiap video, wajah tetap.

### Opsional: Positioning dengan Blender (untuk hasil yang lebih rapi)

Kalau satu adegan berisi **dua tokoh atau lebih**, atur dulu posisi, jarak, dan arah hadap mereka di Blender sebelum membuat still/plat:
```
blender -b -P alat/denah.py -- acuan/tata-<adegan>.png <duduk|berdiri> <jarak_m> [lensa_mm]
```
Hasilnya dua boneka sederhana dengan jarak pasti (A di kiri layar, B di kanan). Lampirkan gambar itu sebagai acuan ke Codex/Nano Banana
bersama plat dan foto tokoh, dengan kalimat "keep the exact positions, distance and facing of acuan-tata.png". Untuk tiga tokoh atau
lebih, minta agenmu menambah satu boneka lagi di `denah.py`.
**Kenapa:** gambar AI yang dibuat per sudut mengarang jaraknya sendiri (di shot lebar berjauhan, di close-up seperti menempel), sehingga
posisi tokoh melompat antar shot. Satu denah = satu ukuran nyata untuk semua shot di posisi itu.
**Opsional, tanpa Blender alurnya tetap jalan:** tulis posisi dan jarak dengan kata ("duduk bersebelahan, celah sejengkal, A di kiri
layar"), buat SATU still patokan untuk posisi itu, dan pakai still yang sama untuk semua shot di posisi itu.
Blender gratis (GPL-3.0), unduh sendiri dari blender.org (versi 4.x/5.x); agen bisa membantu memasangnya.

## 7. Fase 5: Sewa dan pasang pod GPU

Pod disewa, disambungkan, dan dihancurkan oleh agen lewat `alat/vast.py` (API resmi vast.ai). Pemilik cukup sekali
membuat akun dan kunci API.

**A. Sekali saja: akun dan kunci API.** Pandu pemilik langkah demi langkah, satu langkah sekali:
1. Daftar di **https://cloud.vast.ai** (email atau akun Google).
2. Isi saldo: menu **Billing** → **Add Credit**, minimal $5. Sewa ditolak kalau kreditnya nol (kartu tersambung saja tidak cukup).
3. Buat kunci API: ikon akun di kanan atas → **Keys** (https://cloud.vast.ai/manage-keys/) → tab **API Keys** → **+ New**
   → beri nama, mis. `agen-video` → **Create** → salin kuncinya (hanya tampil sekali).
4. Pemilik menyimpan kunci itu SENDIRI, jangan ditempel ke obrolan. Mac/Linux, di terminal:
   `read -s K && echo "$K" > ~/.vast_api_key && chmod 600 ~/.vast_api_key` (tempel kuncinya, Enter; tidak tampil di layar).
   Windows: buka Notepad, tempel kuncinya saja, simpan sebagai `.vast_api_key` di folder pengguna (`C:\Users\<nama>\`).
   Kalau terlanjur ditempel di obrolan: sarankan menghapus kunci itu di vast.ai dan membuat yang baru.
5. `python3 alat/vast.py cek` → harus "KUNCI OK". Lalu `python3 alat/vast.py kunci-ssh` (belum punya kunci SSH:
   `ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519` dulu).

**B. Tiap kali butuh GPU:**
1. `python3 alat/vast.py cari` menampilkan 5 RTX 5090 yang internetnya kencang (≥1000 Mbps) dan biaya bandwidth-nya paling
   murah (bukan di Tiongkok, karena Hugging Face diblokir di sana). vast.ai menagih unduhan per GB, dan tarifnya bisa beda sampai
   10x antar-host: unduhan model resep ini ±55 GB bisa ±$0,15 atau ±$2,2. Daftarnya diurutkan dari perkiraan total ($/jam × waktu kerja +
   biaya unduh/unggah), bukan dari $/jam saja. Pilih baris teratas. Kalau daftarnya kosong: `cari --min-mbps 700`.
   **Minta izin pemilik dengan menyebut $/jam dan perkiraan totalnya.**
2. Sesudah pemilik bilang ya: `python3 alat/vast.py sewa --ya --maks <$/jam yang disetujui>` (tawaran yang keburu
   diambil orang dilewati otomatis) → `python3 alat/vast.py tunggu <id_pod>` (±5–10 menit). Alat memakai template
   **ComfyUI resmi vast.ai** dengan image `vastai/comfy:v0.46.0-cuda-13.2-py312` (image bawaan template masih ComfyUI 0.11: klip panjang OOM, terukur 26 Nov 2026), menguji login SSH, lalu menulis `Host pod` ke `~/.ssh/config`. Catat `id_pod` di catatan proyek.

**PENJAGA POD (WAJIB begitu pod nyala, langsung sesudah `vast.py tunggu`).** Saat minta izin sewa, tanyakan sekalian ke
pemilik: "pod dihapus otomatis kalau sudah menganggur 60 menit?" (bawaannya ya). Begitu `tunggu` selesai, sebelum memasang
apa pun, jalankan penjaga di latar:
```
nohup python3 alat/jaga-pod.py <id_pod> --url http://127.0.0.1:8188 --diam 60 > jaga-pod.log 2>&1 &
echo $! > jaga-pod.pid
```
Penjaga memeriksa antrean ComfyUI tiap menit (lewat terowongan, atau lewat `ssh pod` kalau terowongan belum ada). Kalau antrean
kosong 60 menit, atau ComfyUI dan `ssh pod` sama-sama tidak bisa dihubungi 60 menit, ia menghapus pod (`vast.py hapus --ya`) dan
memastikan pod hilang dari akun. Pod yang sedang merender tidak pernah dihapus. Kalau daftar pod vast.ai sedang tidak bisa dibaca
(jaringan/API), penjaga tetap jalan dan tidak berhenti. Penjaga jalan di laptop: **laptop jangan tidur atau ditutup selama pod
hidup.** Menunggu penilaian pemilik yang bisa lebih dari 60 menit, atau masih butuh pod untuk pasca, retake, atau tokoh kedua?
Buat berkas `jaga.tahan` di folder kerja, lalu hapus lagi begitu pemilik menjawab atau pekerjaannya selesai.
**Pengecekan berkala sampai video jadi:** kalau agenmu Claude Code, pasang `/loop` (mis. `/loop 10m cek render, unduh klip yang
sudah jadi, cek jaga-pod.log`). Agen lain: periksa `tail jaga-pod.log` dan antrean tiap ±10 menit. Jangan meninggalkan pod
tanpa penjaga. Kalau penjaga berhenti dan pod masih ada (`vast.py daftar`), hapus sendiri sesudah hasil terunduh.
3. **Uji pod dulu** sebelum memasang apa pun: `ssh pod 'nvidia-smi --query-gpu=name,memory.total --format=csv;
   free -g; df -h /workspace'`. Uji kecepatan keluar pod: unggah 10 MB dari pod ke layanan publik; di bawah
   2 MB/dtk, hancurkan dan sewa pod lain (hasil render tidak akan bisa diambil).
4. Pasang: `scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'`
   Pantau `ssh pod 'tail -n 20 /root/pasang.log'` sampai `PASANG-SELESAI`. Ada baris `GAGAL` → perbaiki dulu.
   Skrip ini memasang mesin pi-H3: UNET ref2va dan adapter pi-H3 (ukurannya dicek per byte), node ComfyUI-piFlow pada
   commit yang diuji, LoRA realism dan MysticXXX, Molmo2, T8, RIFE. Ia juga memeriksa versi ComfyUI (piFlow butuh 0.45.0
   atau lebih baru; lebih lama = baris `GAGAL`). Baris "node resep yang terbaca" harus 10 dari 10.
   Molmo2 dipasang lewat `requirements-molmo.txt` (transformers 4.57.1 + accelerate). Terukur 26 Nov 2026 di pod vast baru:
   tanpa itu render pertama gagal "No module named 'accelerate'". Kalau render pertama tetap galat di Molmo2, lihat §12.
   DLSS opsional: jalankan dengan `DLSS=1` (butuh ±10 menit tambahan).
5. **Terowongan** dari laptop ke ComfyUI pod (biarkan jalan selama bekerja):
   `ssh -N -L 8188:localhost:18188 pod` → ComfyUI terbuka di `http://127.0.0.1:8188`.
   (18188 = port ComfyUI di template vast. Pod lain: cek port ComfyUI-nya.)

## 8. Fase 6: Prompt dan render

**Satu shot = satu berkas prompt** `prompt/shot-<x>.txt`, diisi dari `templat/prompt-shot.txt`, ditulis tangan
kalimat demi kalimat (jangan dibangkitkan skrip). Bentuknya Ref2VA enam bagian, baris pertama `r34l1sm`.

Tiga aturan yang lahir dari render sungguhan (mesin lama):
1. **Nol kata negatif di SELURUH prompt, termasuk soal kamera** (aturan pemilik, 27 Nov 2026). Jangan tulis
   no/not/never/without/nothing/nobody di mana pun, juga tidak di baris `RULE`. Kata yang disebut justru dipanggil:
   "no zoom" pasti zoom. Tulis fakta positif: "the frame stays exactly the same from the first frame to the last frame".
   `kirim.py` menolak prompt yang memuat kata negatif (dialog di dalam `<d>…</d>` dikecualikan).
2. **Kamera dikunci lewat cerita.** "The phone rests on the edge of the stage in front of that seat"
   + ukuran tokoh di frame ("filling about two fifths of the frame width") + "her size at the end is exactly the
   same as in the first frame". Dengan mesin lama itu yang membuat kamera diam.
3. **Nol kata lampu.** Menyebut lampu/cahaya membuat kulit berminyak. Biarkan plat yang menentukan cahaya.

**Masalah yang diketahui di pi-H3: kamera merayap mendekat (obat BELUM DIUJI).** Di shot 311 frame (±13 dtk) yang diuji,
kamera pi-H3 bergerak maju sampai badan penuh jadi close-up di ±9 dtk; mesin lama diam. pi-H3 juga
tercatat kadang membingkai lebih dekat di resep lain (3 dari 7 adegan di uji pi-H3). Tiga langkah berikut dimasukkan ke resep,
dan **belum ada yang terbukti menolong**:
- (a) **Baris `RULE` kamera** di akhir `detailed_description` (sudah ada di `templat/prompt-shot.txt`):
  `RULE FOR THIS VIDEO: the camera is a Static Shot, the phone resting on the edge of the stage, and it holds the same framing
  from the first frame to the last frame.`
  Baris ini ditulis positif saja. **Terukur 26 Nov 2026 (pod vast baru, shot 311 frame yang sama, seed sama), versi lama baris
  ini masih memuat "It does not pan, tilt, push, zoom ..." dan kamera TETAP maju**; di detik 4,5 kaki sudah terpotong.
  Dugaan (belum diuji ulang): kata "zoom/push" di kalimat larangan itu ikut memanggil gerak maju. Versi positif ini belum diuji.
- (b) **Cek bingkai awal, tengah, akhir** di setiap klip (§10 langkah 1). Wajib, karena rayapan pelan tidak kelihatan di
  frame tunggal.
- (c) **Kalau merayap: pecah shot jadi ≤8 detik** (≤192 frame). Potong ulang take-nya dengan titik potong tambahan di jeda
  hening (§5 langkah 4), tulis satu prompt per bagian dengan jam kalimat dihitung ulang dari titik potong baru, render tiap
  bagian sendiri. Apakah 8 detik cukup pendek untuk pi-H3 juga **belum diuji**, dan rayapan di uji 26 Nov sudah terlihat
  di detik 4,5, jadi kemungkinan pecah 8 detik belum cukup; ukur di render pertama.
Laporkan ke pemilik hasil (a)–(c) apa adanya, termasuk kalau belum ada yang menolong.

Juga:
- Isi `<d>[Indonesian] ...</d>` = kata yang persis ada di trek suara shot itu, urut.
- Jam tiap kalimat diambil dari `suara/jam.json` (cek-take), **ditambah 0,5 detik** (pancingan hening di depan),
  dikurangi titik potong shot itu.
- Satu gerak wajah/tangan per kalimat. Badan tetap di tempat. Tokoh tetap di frame sampai akhir.
- Benda yang disebut di `subject_definitions` disebut sama persis di `retention_analysis` (satu benda, satu tempat).

Render satu shot (urutan `--ref` = Picture 1..4):
```
python3 alat/kirim.py --prompt prompt/shot-a.txt --kunci suara/kunci-a-311.wav \
  --ref acuan/plat-a.png --ref acuan/baju.png --ref tokoh/4-sheet.png --ref tokoh/1-wajah.png \
  --keluar mentah/shot-a.mp4
```
Resepnya ada di `kirim.py` dan `graf-render.json`: pi-H3 2 langkah = UNET ref2va int8 + realism 0,5 + MysticXXX 0,8 + adapter
pi-H3 (sesudah MysticXXX), Molmo2, SigmaShift 12/3, pi-Flow Scheduler 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6),
euler, 9:16, `--mp 1.5`, audio dikunci T8. **Batas aman ukuran ≤1,5 MP:** di uji pi-H3 resep lain, 2 MP memunculkan tangan ganda
di adegan tangan; `kirim.py` menolak `--mp` di atas 1.5.
`kirim.py` menolak sebelum GPU jalan kalau ada yang salah (prompt tanpa enam bagian, trek bukan 17k+5, `--mp` di atas 1.5,
node piFlow, UNET ref2va, adapter pi-H3, atau LoRA belum ada di pod). Hasil: `mentah/shot-a.mp4` (24 fps) + `mentah/shot-a.json`.
Jalankan di latar dan tunggu sampai baris `JADI` atau `GAGAL` muncul; jangan tinggalkan pemilik tanpa kabar.

## 9. Fase 7: Pasca (60 fps, lalu 2x lebih tajam)

```
python3 alat/pasca.py mentah/shot-a.json pasca/shot-a.mp4            # RIFE 60 fps lalu DLSS 2x
python3 alat/pasca.py mentah/shot-a.json pasca/shot-a.mp4 --tanpa-dlss   # kalau DLSS tidak dipasang
```
Urutannya wajib RIFE dulu di resolusi asli, baru DLSS; dipotong per 50+1 dan per 100 frame supaya RAM pod tidak habis.
Klip mentah dibaca langsung di pod, tidak diunggah ulang.
**Pod sendiri dengan RAM ≥200 GB** (`vast.py sewa --ram 200`): DLSS jangan dipotong, pakai `pasca.py ... --dlss-potong 5000`.
Terukur 30 Nov 2026 (RTX 5090, RAM 257 GB, klip 861 frame 60 fps → 2x): dipotong per 100 = 225 dtk DLSS (9 job), satu job utuh
= 130 dtk (42% lebih cepat); puncak RAM pod ±100 GB. Pod dengan RAM di bawah ±128 GB (bawaan sewa ≥40 GB) tetap dipotong.

## 10. Fase 8: Cek hasil dan retake

Untuk tiap shot, sebelum lanjut ke shot berikutnya:
1. **Bingkai awal, tengah, akhir** (wajib dengan pi-H3, §8). Dari klip mentah:
   ```
   N=$(python3 -c "import json; print(json.load(open('mentah/shot-a.json'))['frame_n'])")
   ffmpeg -v error -i mentah/shot-a.mp4 -vf "select='eq(n\,0)+eq(n\,$((N/2)))+eq(n\,$((N-1)))',scale=360:-2,tile=3x1" \
     -frames:v 1 cek/shot-a-bingkai.jpg
   ```
   Ukuran tokoh di ketiga frame harus sama (batas atas dan bawah badan di tempat yang sama, benda patokan panggung di tempat
   yang sama). Tokoh makin besar dari kiri ke kanan = kamera merayap → §8 langkah (c).
2. Buat juga lembar 8 frame (`ffmpeg -i pasca/shot-a.mp4 -vf "fps=0.6,scale=270:-2,tile=8x1" -frames:v 1 cek/shot-a.jpg`),
   lihat sendiri: wajah sama dengan acuan, baju sama, benda di panggung di tempatnya, kamera tidak bergeser,
   tokoh tetap di frame.
3. Minta pemilik **menonton videonya** (gerak dan lip-sync hanya bisa dinilai dari video, bukan dari frame diam).
4. Ada yang aneh → catat detiknya. **Ganti satu hal saja**: seed (`--seed 7842`) ATAU satu kalimat prompt ATAU panjang shot
   (pecah jadi ≤8 dtk). Jangan mengubah tiga hal sekaligus, nanti tidak ketahuan mana yang menolong. Render ulang shot itu saja;
   shot lain yang sudah bagus jangan disentuh.
5. Simpan versi baru dengan nama baru (`shot-a-v2.mp4`); jangan menimpa yang sudah dilihat pemilik.

## 11. Fase 9: Rakit dan posting

1. Isi `rakit/sub.ass` dari `templat/sub.ass`: hook 3 detik (dua baris besar di tengah), lalu tiap kalimat
   (putih = komika, kuning = punchline, oranye = penonton) dengan jam dari `suara/jam.json`. Salin font Arial Black
   ke `rakit/` kalau sistem tidak punya.
2. `bash alat/rakit.sh a b c` → `final/video.mp4` (720×1280, 60 fps, tampilan lembut ala video HP, suara asli dari
   ElevenLabs, bukan dari keluaran H3). Kalau satu shot dipecah jadi beberapa bagian (§8 langkah c), tiap bagian punya huruf
   sendiri dari `potong.py`; sebutkan semuanya berurutan.
3. Tonton bersama pemilik dari awal sampai akhir.
4. Posting (manual di aplikasi, atau lewat API resmi kalau pemilik sudah menyiapkannya): **aktifkan label konten AI**,
   tulis di caption bahwa video dibuat dengan AI dan "MiniMax H3", dan jangan pakai nama/wajah orang nyata.
5. Kalau hari ini sudah selesai: **hancurkan pod sendiri** lewat `python3 alat/vast.py hapus <id_pod> --ya` sesudah semua hasil ditarik ke laptop dan
   pemilik setuju, lalu pastikan `python3 alat/vast.py daftar` kosong (kalau alat bilang "MASIH ADA": lapor ke pemilik bahwa
   pod BELUM terhapus dan masih ditagih).

## 12. Kalau gagal

| gejala | sebab yang sudah pernah terjadi | yang dilakukan |
|---|---|---|
| `DITOLAK: node belum terbaca di pod: pi-Flow Scheduler, Load LakonLab Adapter` | node ComfyUI-piFlow belum terpasang, ComfyUI belum direstart, atau ComfyUI lebih lama dari 0.45.0 | jalankan `pasang-pod.sh`, baca baris `GAGAL` (piFlow, versi ComfyUI), restart ComfyUI |
| `DITOLAK: pod belum punya minimax_h3_ref2va_pruned_int8_convrot.safetensors` / `pi_h3_2step_adapter.safetensors` | unduhan belum selesai, gagal, atau salah tempat (UNET di `models/diffusion_models`, adapter di `models/loras`) | jalankan ulang `pasang-pod.sh` (unduhan dilanjutkan, ukuran dicek per byte), restart ComfyUI |
| `GAGAL: ukuran … harus …` di log pasang | unduhan terpotong | jalankan ulang `pasang-pod.sh` |
| `DITOLAK: --mp …` | `--mp` di atas 1.5 | pakai 1.5 atau lebih kecil (batas aman pi-H3) |
| `DITOLAK ComfyUI (400)` | node/model belum terbaca | `pasang-pod.sh` sudah PASANG-SELESAI? ComfyUI sudah di-restart sesudah memasang node? |
| `pod belum punya ...` (LoRA, VAE) | unduhan model gagal / halaman error tersimpan sebagai berkas | lihat `/root/unduh-model.log`, jalankan ulang pasang-pod.sh (unduhan dilanjutkan, tidak dari nol) |
| render galat `No module named accelerate` atau `Molmo2CausalLMOutputWithPast … unexpected keyword cache` | Molmo2 butuh `requirements-molmo.txt` di pod itu (terjadi kalau transformers 5.x; `pasang-pod.sh` resep ini sudah memasangnya, tapi pemasangan bisa terlewat) | di pod: `/venv/main/bin/python -m pip install -r /workspace/ComfyUI/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt`, lalu `supervisorctl restart comfyui`, lalu render ulang. Belum diuji di pod baru dengan susunan node resep ini; kalau node lain jadi rusak, lapor ke pemilik |
| kamera merayap mendekat (tokoh makin besar dari frame awal ke akhir) | watak pi-H3 di klip panjang (terukur di shot 311 frame) | §8 langkah (a)–(c); obatnya belum terbukti |
| tangan lebih dari dua | ukuran di atas 1,5 MP (uji pi-H3: 2 MP) | `--mp` paling besar 1.5 |
| kirim.py diam lama | antrean / terowongan putus | cek terowongan masih jalan; `curl -s 127.0.0.1:8188/queue` |
| unduhan terpotong | koneksi | jalankan ulang perintah yang sama dengan seed sama |
| kulit plastik/berminyak | baris pertama bukan `r34l1sm`, atau ada kata lampu | perbaiki prompt |
| kamera zoom/geser | kata kamera/zoom/negatif di prompt | pakai kalimat "phone rests ..." + ukuran tokoh, semuanya positif; tanpa kata zoom/push dan tanpa larangan (§8) |
| mulut bergerak saat penonton bicara | tulisan `<d>` tidak cocok trek | samakan kata dan jam dengan jam.json |
| bunyi aneh di ujung klip | H3 mengisi sisa klip | normal; rakit.sh memakai trek asli, bukan suara H3 |
| ComfyUI mati saat pasca | RAM pod habis | jangan perbesar `--rife-potong`/`--dlss-potong`; pod dengan RAM lebih besar |

Jangan `kill -9` ComfyUI yang sedang memakai GPU (kartu bisa tersangkut sampai instance di-restart dari dasbor);
pakai `supervisorctl restart comfyui`.

## 13. Simpan resep yang berhasil

Begitu satu video jadi dan pemilik puas, tulis `RESEP.md` di folder proyek: acuan yang dipakai, seed, titik potong,
prompt per shot, panjang shot yang tidak merayap, dan catatan "kalau gagal" yang ditemukan hari itu. Video berikutnya cukup:
naskah baru → suara → plat baru → baju baru → render → pasca → rakit.

## 14. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke folder yang sama dengan nama `KOMIKA-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("KOMIKA-AI.md").read_text(encoding="utf-8")
for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", t, flags=re.S | re.M):
    p = pathlib.Path(jalur); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8")
    print("tulis", p)
for d in ("tokoh", "acuan", "suara", "prompt", "mentah", "pasca", "rakit", "final", "cek"):
    pathlib.Path(d).mkdir(exist_ok=True)
PY
chmod +x alat/*.sh alat/*.py
```

---

## LAMPIRAN: semua skrip dan templat

<<<BERKAS alat/pasang-pod.sh>>>
#!/bin/bash
# pasang-pod.sh: pasang semua yang dibutuhkan resep Komika AI v1.3 (mesin pi-H3 2 langkah: UNET ref2va int8 + adapter pi-H3 +
# node ComfyUI-piFlow, LoRA realism + MysticXXX, encoder Molmo2, audio T8) di pod GPU baru. Jalankan DI POD sebagai root:
#   scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
#   ssh pod 'tail -f /root/pasang.log'        # tunggu baris PASANG-SELESAI
# Dibuat untuk template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, python di /venv/main).
# Pod lain: COMFY=/jalur/ComfyUI PY=/jalur/python bash pasang-pod.sh
# DLSS (opsional, butuh Wine): DLSS=1 bash pasang-pod.sh   (lihat catatan lisensi DLSS di KOMIKA-AI.md)
# Yang diunduh: ±55 GB dihitung waktu resep masih memakai UNET lama (v1.2); belum diukur ulang sesudah ganti ke
# UNET ref2va (20.970.379.616 byte) + adapter pi-H3 (503.383.808 byte). Disk minimal 120 GB.
# ComfyUI inti harus versi 0.45.0 atau lebih baru (syarat ComfyUI-piFlow); skrip ini memeriksanya.
set -u
C=${COMFY:-/workspace/ComfyUI}; PY=${PY:-/venv/main/bin/python}; M=$C/models
H=https://huggingface.co
lap() { echo "[$(date +%T)] $*"; }
GAGAL=0; gagal() { echo "GAGAL: $*"; GAGAL=1; }

# 0. matikan provisioner template vast (mengunduh model SD yang tidak dipakai dan memperlambat unduhan kita)
for p in $(ps -eo pid,args | grep "[/]provisioning.sh" | awk '{print $1}'); do kill -9 "$p"; done; rm -f /.provisioning
command -v aria2c >/dev/null || { apt-get -qq update && apt-get -qq install -y aria2 >/dev/null; }
A="aria2c -x16 -s16 -k 16M --file-allocation=none --console-log-level=warn --summary-interval=0 -c"
lap "GPU: $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader)  disk: $(df -h $C | tail -1 | awk '{print $4}') bebas"

# 1. model (jalan di latar, bersamaan dengan node)
mkdir -p $M/diffusion_models $M/loras $M/vae $M/text_encoders/Molmo2-8B-Minimax-H3/projections $M/text_encoders/Molmo2-8B-Minimax-H3/quantization
(
# UNET ref2va pruned int8 (Comfy-Org) + adapter pi-H3 2 langkah (Lakonik, MiniMax H3 Community License), sama dengan pod uji pi-H3
$A -d $M/diffusion_models -o minimax_h3_ref2va_pruned_int8_convrot.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors &
$A -d $M/loras -o pi_h3_2step_adapter.safetensors \
   $H/Lakonik/pi-H3/resolve/main/pi_h3_2step_adapter/diffusion_pytorch_model.safetensors &
$A -d $M/loras -o h3-realism-people-t2v-i2v-r2v.safetensors \
   $H/fal/MiniMax-H3-Realism-People-LoRA/resolve/main/h3-realism-people-t2v-i2v-r2v.safetensors &
$A -d $M/loras -o MysticXXX_MMH3-V4.safetensors \
   $H/yufusoft/MysticXXX_MMH3-V4/resolve/main/MysticXXX_MMH3-V4.safetensors &
$A -d $M/vae -o minimax_h3_video_vae_int8_convrot.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors &
$A -d $M/vae -o minimax_h3_audio_vae_fp32.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_audio_vae_fp32.safetensors &
MO=$M/text_encoders/Molmo2-8B-Minimax-H3
for f in molmo2_8b_int8_convrot.safetensors projections/molmo2-8b-h3-tap24-phaseb-pilot.safetensors \
         config.json configuration_molmo2.py convrot_config.json convrot_runtime.py generation_config.json \
         image_processing_molmo2.py merges.txt modeling_molmo2.py preprocessor_config.json processing_molmo2.py \
         processor_config.json special_tokens_map.json tokenizer.json tokenizer_config.json vocab.json \
         added_tokens.json chat_template.jinja video_preprocessor_config.json video_processing_molmo2.py \
         quantization/convrot_runtime.py; do
  $A -d "$MO/$(dirname $f)" -o "$(basename $f)" "$H/Alissonerdx/Molmo2-8B-Minimax-H3/resolve/main/$f" &
done
wait
) > /root/unduh-model.log 2>&1 &
PID_MODEL=$!
lap "unduhan model jalan di latar (log /root/unduh-model.log)"

# 2. custom node
cd $C/custom_nodes
for r in kijai/ComfyUI-KJNodes Kosinkadink/ComfyUI-VideoHelperSuite T8mars/comfyui-minimax-h3-audio-T8 \
         alisson-anjos/ComfyUI-Molmo2-H3; do
  d=$(basename $r); [ -d "$d" ] || git clone -q --depth 1 https://github.com/$r || gagal "clone $r"
done
for d in ComfyUI-KJNodes ComfyUI-VideoHelperSuite comfyui-minimax-h3-audio-T8; do
  [ -f "$d/requirements.txt" ] && $PY -m pip install -q --root-user-action=ignore -r "$d/requirements.txt"
done
# Molmo2: molmo_utils dipasang tanpa dependensi di sini; transformers 4.57.1 + accelerate menyusul lewat requirements-molmo.txt.
$PY -m pip install -q --root-user-action=ignore --no-deps molmo_utils || gagal "molmo_utils"
# TERUKUR 26 Nov 2026 (pod vast baru, ComfyUI 0.46, transformers 5.0): tanpa baris berikut render pertama gagal
# "No module named 'accelerate'". Dengan requirements-molmo.txt (transformers 4.57.1 + accelerate) semua resep jalan.
$PY -m pip install -q --root-user-action=ignore -r $C/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt || gagal "pip requirements-molmo"
lap "transformers $($PY -c 'import transformers; print(transformers.__version__)' 2>/dev/null || echo '?')"

# pi-H3: ComfyUI-piFlow (Lakonik, Apache-2.0) di commit yang dipakai uji pi-H3: node "Load LakonLab Adapter" dan
# "pi-Flow Scheduler". Tidak punya requirements tambahan. Commit penuh diambil langsung (commit pendek tidak bisa di-fetch).
PIFLOW_COMMIT=4355cc47944e3dbfb175d5f4be3f5af0cfdc08f1
if [ "$(git -C ComfyUI-piFlow rev-parse HEAD 2>/dev/null)" != "$PIFLOW_COMMIT" ]; then
  rm -rf ComfyUI-piFlow && git init -q ComfyUI-piFlow && git -C ComfyUI-piFlow fetch -q --depth 1 https://github.com/Lakonik/ComfyUI-piFlow $PIFLOW_COMMIT \
    && git -C ComfyUI-piFlow checkout -q FETCH_HEAD || gagal "node ComfyUI-piFlow"
fi
lap "piFlow @ $(git -C ComfyUI-piFlow rev-parse --short=7 HEAD 2>/dev/null)"
CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\)["'"'"'].*/\1/p' $C/comfyui_version.py 2>/dev/null)
if [ -z "$CV" ]; then lap "PERINGATAN: versi ComfyUI tidak terbaca ($C/comfyui_version.py); piFlow butuh >= 0.45.0"
elif [ "$(printf '%s\n0.45.0\n' "$CV" | sort -V | head -1)" != "0.45.0" ]; then
  # Terukur 26 Nov 2026: template ComfyUI resmi vast.ai berisi ComfyUI 0.11.1 dengan HEAD terlepas, jadi "git pull" tidak jalan.
  lap "ComfyUI $CV terlalu lama untuk piFlow (>= 0.45.0): dinaikkan ke versi terbaru"
  (cd $C && git fetch -q origin && git checkout -q origin/master && $PY -m pip install -q --root-user-action=ignore -r requirements.txt) \
    || gagal "menaikkan ComfyUI (cd $C && git fetch origin && git checkout origin/master)"
  CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\).*/\1/p' $C/comfyui_version.py 2>/dev/null)
  lap "ComfyUI sekarang $CV. WAJIB restart ComfyUI sesudah skrip ini selesai"
else lap "ComfyUI $CV (piFlow butuh >= 0.45.0)"; fi

# RIFE (commit yang sudah terbukti) + bobot rife47 ber-SHA
VFI=ComfyUI-Frame-Interpolation; VFI_COMMIT=26545cc2dd95bc3d27f056016300673bdeee78f5
RIFE_SHA=6a8a825ab2750558bdd20dcced386fd82b7222c7ba58c11d3b611d9c44f1be63
if [ "$(git -C $VFI rev-parse HEAD 2>/dev/null)" != "$VFI_COMMIT" ]; then
  rm -rf $VFI && git init -q $VFI && git -C $VFI fetch -q --depth 1 https://github.com/Fannovel16/ComfyUI-Frame-Interpolation $VFI_COMMIT \
    && git -C $VFI checkout -q FETCH_HEAD || gagal "node RIFE"
fi
[ -f $VFI/requirements-no-cupy.txt ] && $PY -m pip install -q --root-user-action=ignore -r $VFI/requirements-no-cupy.txt
mkdir -p $VFI/ckpts/rife
echo "$RIFE_SHA  $VFI/ckpts/rife/rife47.pth" | sha256sum -c --status 2>/dev/null || \
  curl -sfL -o $VFI/ckpts/rife/rife47.pth https://github.com/styler00dollar/VSGAN-tensorrt-docker/releases/download/models/rife47.pth || \
  curl -sfL -o $VFI/ckpts/rife/rife47.pth https://github.com/Fannovel16/ComfyUI-Frame-Interpolation/releases/download/models/rife47.pth
echo "$RIFE_SHA  $VFI/ckpts/rife/rife47.pth" | sha256sum -c --status 2>/dev/null || gagal "bobot rife47 tidak cocok SHA"

# 3. DLSS5 (opsional)
if [ "${DLSS:-0}" = "1" ]; then
  lap "pasang DLSS5 (Wine + GE-Proton) ..."
  DRV=$(nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1); W=/workspace/dlss5; mkdir -p $W && cd $W
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq xvfb cabextract winetricks unzip git-lfs >/dev/null
  [ -d fi ] || git clone -q --depth 1 https://github.com/Konohamaru04/ComfyUI-NVIDIA-DLSS-Frame-Interpolation fi
  (cd fi && git lfs pull)
  [ -d GE-Proton11-6 ] || { curl -fsSL -o ge.tar.gz https://github.com/GloriousEggroll/proton-ge-custom/releases/download/GE-Proton11-6/GE-Proton11-6-x86_64.tar.gz
    tar xzf ge.tar.gz && rm ge.tar.gz; [ -d GE-Proton11-6 ] || mv GE-Proton11-6-x86_64 GE-Proton11-6; }
  [ -d drv ] || { curl -fsSL -o drv.run https://download.nvidia.com/XFree86/Linux-x86_64/$DRV/NVIDIA-Linux-x86_64-$DRV.run
    sh drv.run --extract-only --target drv >/dev/null && rm drv.run; }
  [ -f ~/.cache/winetricks/d3dcompiler_47/d3dcompiler_47.dll ] || \
    WINEPREFIX=$W/wt-prefix WINE=$W/GE-Proton11-6/files/bin/wine xvfb-run -a winetricks -q d3dcompiler_47 >/dev/null 2>&1 || true
  (cd fi && xvfb-run -a $PY scripts/setup_linux.py --proton $W/GE-Proton11-6 --comfyui $C --python $PY --prefix $W/prefix \
    --driver-dir $W/drv --gpu "$(nvidia-smi --query-gpu=name --format=csv,noheader | head -1)" --verify) || gagal "DLSS setup_linux"
  ln -sfn $W/fi $C/custom_nodes/ComfyUI-NVIDIA-DLSS-Frame-Interpolation
  cd $C/custom_nodes && { [ -d ComfyUI-RH-DLSS5 ] || git clone -q --depth 1 https://github.com/RH-RunningHub/ComfyUI-RH-DLSS5; }
  mkdir -p $M/dlss5
  cp --update=none $W/fi/bin/runtime/host/nvngx_dlssnr.dll $W/fi/bin/runtime/dlss/nvngx_dlss.dll $W/drv/_nvngx.dll $M/dlss5/
  printf '[program:xvfb]\ncommand=/usr/bin/Xvfb :99 -screen 0 1920x1080x24 -nolisten tcp\nautostart=true\nautorestart=true\npriority=10\n' \
    > /etc/supervisor/conf.d/xvfb.conf
  CF=/etc/supervisor/conf.d/comfyui.conf
  grep -q DLSS5_WINE $CF || sed -i "s#^environment=\(.*\)#environment=\1,DISPLAY=\":99\",DLSS5_WINE=\"$W/GE-Proton11-6/files/bin/wine\",DLSS5_WINEPREFIX=\"$W/prefix\"#" $CF
  supervisorctl reread >/dev/null && supervisorctl update >/dev/null
fi

# 4. tunggu unduhan, periksa tiap .safetensors bukan halaman error HTML
lap "menunggu unduhan model ..."
wait $PID_MODEL
for f in diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors loras/pi_h3_2step_adapter.safetensors \
         loras/h3-realism-people-t2v-i2v-r2v.safetensors \
         loras/MysticXXX_MMH3-V4.safetensors vae/minimax_h3_video_vae_int8_convrot.safetensors \
         vae/minimax_h3_audio_vae_fp32.safetensors text_encoders/Molmo2-8B-Minimax-H3/molmo2_8b_int8_convrot.safetensors \
         text_encoders/Molmo2-8B-Minimax-H3/projections/molmo2-8b-h3-tap24-phaseb-pilot.safetensors; do
  if [ ! -s "$M/$f" ]; then gagal "tidak ada: $f"
  elif [ "$(head -c 9 "$M/$f" | tail -c 1)" != "{" ]; then gagal "rusak (halaman error, bukan safetensors): $f"
  else lap "ada  $(du -h "$M/$f" | cut -f1)  $f"; fi
done
# ukuran persis (byte) dua berkas pi-H3, sama dengan yang dipakai di uji pi-H3
ukuran() { s=$(stat -c %s "$M/$1" 2>/dev/null || echo 0); [ "$s" = "$2" ] && lap "ukuran OK $s  $1" \
  || gagal "ukuran $1: $s byte, harus $2 (unduhan belum utuh? jalankan ulang skrip ini, aria2c melanjutkan)"; }
ukuran diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 20970379616
ukuran loras/pi_h3_2step_adapter.safetensors 503383808

# 5. muat ulang ComfyUI supaya node baru terbaca (aman: pod ini milikmu sendiri, antrean masih kosong)
supervisorctl restart comfyui >/dev/null 2>&1 || lap "restart ComfyUI manual (bukan template vast?)"
sleep 40
N=$(curl -s localhost:18188/object_info 2>/dev/null | $PY -c "import json,sys; d=json.load(sys.stdin); \
  print(sum(k in d for k in ['MolmoH3EncoderLoader','MolmoH3ReferenceToVideo','MiniMaxH3AudioLatentControlT8','MiniMaxH3SigmaShift','ResolutionSelector','ModelAttentionBackend','VHS_VideoCombine','RIFE VFI','pi-Flow Scheduler','Load LakonLab Adapter']))" 2>/dev/null)
lap "node resep yang terbaca: ${N:-?} dari 10 (port internal 18188; kalau '?', cek dari laptop lewat terowongan)"
[ "$GAGAL" = 0 ] && echo PASANG-SELESAI || echo "PASANG-SELESAI-DENGAN-GAGAL (baca baris GAGAL di atas)"
<<<AKHIR>>>

<<<BERKAS alat/vast.py>>>
#!/usr/bin/env python3
"""vast.py: sewa, sambungkan, dan hapus pod GPU vast.ai lewat API (tanpa membuka situsnya).

Kunci API dibaca dari ~/.vast_api_key (atau variabel VAST_API_KEY) dan TIDAK PERNAH dicetak.
Cara membuat kunci: lihat bab "Sewa pod lewat API" di berkas resep.

  python3 alat/vast.py cek                      # kunci berlaku? saldo cukup?
  python3 alat/vast.py kunci-ssh                # daftarkan ~/.ssh/id_ed25519.pub ke akun vast (sekali saja)
  python3 alat/vast.py cari                     # 5 RTX 5090 internet kencang, urut perkiraan total (sewa + bandwidth)
  python3 alat/vast.py sewa --ya --maks 0.8     # SEWA baris teratas ≤$0,8/jam (berbayar), hanya sesudah pemilik bilang ya
  python3 alat/vast.py tunggu <id_pod>          # tunggu pod nyala, lalu tulis "Host pod" ke ~/.ssh/config
  python3 alat/vast.py daftar                   # pod yang sedang disewa akun ini
  python3 alat/vast.py hapus <id_pod> --ya      # HANCURKAN pod (disk ikut hilang, tagihan berhenti)

Yang disewa: 1× RTX 5090, RAM ≥40 GB (ubah: --ram 128), disk 150 GB (ubah: --disk 100), keandalan ≥98%, internet ≥1000 Mbps (ubah: --min-mbps 700), unduhan dihitung --unduh 56 GB, bukan di Tiongkok
(Hugging Face diblokir di sana), template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, port dalam 18188).
"""
import json, os, pathlib, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://console.vast.ai/api/v0"
API1 = "https://console.vast.ai/api/v1"
LABEL = "video-recipes-ai"
GPU, RAM_MB, DISK_GB = "RTX 5090", 40000, 150


def kunci():
    k = os.environ.get("VAST_API_KEY") or ""
    for f in ("~/.vast_api_key", "~/.config/vastai/vast_api_key"):
        p = pathlib.Path(f).expanduser()
        if not k and p.exists(): k = p.read_text()
    k = next((x.strip() for x in k.splitlines() if x.strip()), "")   # baris pertama saja; berkas kunci kadang berisi catatan lain
    if not k: sys.exit("BELUM ADA KUNCI: simpan kunci API vast.ai di ~/.vast_api_key (lihat bab sewa pod di berkas resep)")
    if not re.fullmatch(r"[A-Za-z0-9_-]{20,}", k):                    # jangan pernah mencetak isi kunci di pesan galat
        sys.exit("KUNCI vast.ai tidak valid: baris pertama berkas kunci harus kunci API saja (huruf/angka, tanpa spasi)")
    return k


def api(metode, jalur, data=None, ulang=3, dasar=None):
    req = urllib.request.Request((dasar or API) + jalur, method=metode, data=None if data is None else json.dumps(data).encode(),
                                 headers={"Authorization": "Bearer " + kunci(), "Content-Type": "application/json", "Accept": "application/json"})
    for i in range(ulang):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                t = r.read().decode()
                return json.loads(t) if t.strip() else {}
        except urllib.error.HTTPError as e:
            badan = e.read().decode()[:400]
            if e.code == 429 and i < ulang - 1: time.sleep(3 * (i + 1)); continue
            if e.code in (401, 403) or "auth_error" in badan or "Invalid user key" in badan:
                sys.exit("DITOLAK: kunci API vast.ai salah, sudah dihapus, atau tidak punya izin. Buat kunci baru di vast.ai → Keys → API Keys, "
                         "simpan lagi ke ~/.vast_api_key, lalu ulangi: python3 alat/vast.py cek")
            sys.exit(f"GAGAL vast.ai {metode} {jalur} ({e.code}): {badan}")
        except urllib.error.URLError as e:
            if i < ulang - 1: time.sleep(3); continue
            sys.exit(f"GAGAL tersambung ke vast.ai: {e}")


def daftar_pod():
    return api("GET", "/instances/", dasar=API1).get("instances", [])


def cmd_cek(a):
    u = api("GET", "/users/current/")
    saldo = u.get("credit") or 0
    print(f"KUNCI OK. Kredit vast.ai: ${saldo:.2f}")
    if saldo < 2: print("KREDIT KURANG: vast.ai menolak sewa kalau kreditnya habis (kartu tersambung pun tidak cukup).\n"
                        "Pemilik mengisi sendiri di cloud.vast.ai → Billing → Add Credit, minimal $5.")
    print(f"Kunci SSH terdaftar: {len(api('GET', '/ssh/') or [])}")


def cmd_kunci_ssh(a):
    pub = next((p for p in (pathlib.Path(f).expanduser() for f in ("~/.ssh/id_ed25519.pub", "~/.ssh/id_rsa.pub")) if p.exists()), None)
    if not pub: sys.exit("Belum ada kunci SSH. Buat dulu: ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519")
    isi = pub.read_text().strip()
    ada = api("GET", "/ssh/") or []
    ada = ada.get("keys", ada) if isinstance(ada, dict) else ada
    if any(isi.split()[1] in (k.get("public_key") or k.get("key") or "") for k in ada if isinstance(k, dict)):
        print(f"Kunci SSH {pub.name} sudah terdaftar."); return
    api("POST", "/ssh/", {"ssh_key": isi}); print(f"Kunci SSH {pub.name} didaftarkan ke akun vast.ai.")


# Pilih pod: internet KENCANG (>= MIN_MBPS) dan biaya bandwidth paling murah. vast.ai menagih unduhan/unggahan per GB
# (inet_down_cost / inet_up_cost, $/GB), dan bedanya antar-host bisa 10x: unduh model ±56 GB di host $0,039/GB = ±$2,2,
# di host $0,0026/GB = ±$0,15. Jadi yang diurutkan PERKIRAAN TOTAL, bukan $/jam saja:
#   total = $/jam x (JAM_KERJA + waktu unduh) + UNDUH_GB x biaya unduh + UNGGAH_GB x biaya unggah
MIN_MBPS, UNDUH_GB, UNGGAH_GB, JAM_KERJA = 1000, 56, 3, 1.0



# Image ComfyUI: template resmi vast.ai masih ComfyUI 0.11 + torch 2.9/CUDA 12.9 (Feb 2026). Di image itu klip panjang pi-H3
# (joget 345 frame, komika 311 frame) kehabisan VRAM dan render 2-3x lebih lambat (terukur 26 Nov 2026). Uji pi-H3 memakai
# vastai/comfy:v0.46.0-cuda-13.2-py312 (torch 2.10/CUDA 13). Jadi image itu yang diminta; host-nya wajib mendukung CUDA 13.
IMAGE = os.environ.get("POD_IMAGE") or "vastai/comfy:v0.46.0-cuda-13.2-py312"

def perkiraan(x):
    mbps = min(x.get("inet_down") or 1, 2000)            # unduhan dari Hugging Face jarang lebih cepat dari ±2 Gbps
    jam_unduh = UNDUH_GB * 8000 / mbps / 3600
    bw = UNDUH_GB * (x.get("inet_down_cost") or 0) + UNGGAH_GB * (x.get("inet_up_cost") or 0)
    return x["dph_total"] * (JAM_KERJA + jam_unduh) + bw, bw, jam_unduh


def tawaran():
    q = {"gpu_name": {"eq": GPU}, "num_gpus": {"eq": 1}, "rentable": {"eq": True}, "verified": {"eq": True},
         "cpu_ram": {"gte": RAM_MB}, "disk_space": {"gte": DISK_GB}, "reliability2": {"gte": 0.98}, "inet_down": {"gte": MIN_MBPS}, "cuda_max_good": {"gte": 13.0},
         "order": [["dph_total", "asc"]], "type": "on-demand", "limit": 64}
    o = [x for x in api("POST", "/bundles/", q).get("offers", []) if not re.search(r"China|, CN$", x.get("geolocation") or "")]
    return sorted(o, key=lambda x: perkiraan(x)[0])[:5]


def cmd_cari(a):
    o = tawaran()
    if not o: sys.exit(f"Tidak ada RTX 5090 dengan internet >= {MIN_MBPS} Mbps sekarang. Coba lagi, atau turunkan: cari --min-mbps 700")
    print(f"Diurutkan dari perkiraan total termurah ({JAM_KERJA:g} jam kerja + unduh {UNDUH_GB} GB + unggah {UNGGAH_GB} GB):")
    print("id_tawaran  $/jam  internet  $/GB unduh  bandwidth  unduh   PERKIRAAN  RAM   disk  lokasi")
    for x in o:
        tot, bw, ju = perkiraan(x)
        print(f"{x['id']:<10}  {x['dph_total']:.3f}  {x.get('inet_down', 0):>6.0f}Mb  {x.get('inet_down_cost') or 0:>9.4f}  ${bw:>7.2f}  {ju * 60:>3.0f}mnt  ${tot:>8.2f}"
              f"  {x['cpu_ram'] / 1000:>3.0f}GB {x['disk_space']:>5.0f}  {x.get('geolocation')}")
    print(f"\nPaling hemat: tawaran {o[0]['id']}, ${o[0]['dph_total']:.3f}/jam, perkiraan total ${perkiraan(o[0])[0]:.2f}."
          f"\nSewa HANYA sesudah pemilik setuju: python3 alat/vast.py sewa --ya --maks {o[0]['dph_total'] + 0.1:.2f}{FLAG_CARI}"
          "\n(otomatis pindah ke tawaran berikutnya kalau yang pertama keburu diambil orang)")


def template_comfy():
    L = api("GET", "/template/?select_filters=" + urllib.parse.quote(json.dumps({"name": {"eq": "ComfyUI"}}))).get("templates", [])
    L = [x for x in L if x.get("creator_id") == 62897 and x.get("image") == "vastai/comfy"]   # 62897 = akun resmi vast.ai
    if not L: sys.exit("Template ComfyUI resmi vast.ai tidak ketemu")
    return max(L, key=lambda x: x.get("created_at") or 0)["hash_id"]


def cmd_sewa(a):
    if "--ya" not in a: sys.exit("BERBAYAR: tanya pemilik dulu (sebut $/jam-nya), lalu ulangi dengan --ya")
    maks = float(a[a.index("--maks") + 1]) if "--maks" in a else 1.0
    pilih = [int(x) for i, x in enumerate(a) if x.isdigit() and (i == 0 or a[i - 1] != "--maks")]
    calon = pilih or [x["id"] for x in tawaran() if x["dph_total"] <= maks]
    if not calon: sys.exit(f"Tidak ada RTX 5090 di bawah ${maks:.2f}/jam sekarang")
    th = template_comfy()
    for oid in calon[:5]:
        req = urllib.request.Request(f"{API}/asks/{oid}/", method="PUT", headers={"Authorization": "Bearer " + kunci(), "Content-Type": "application/json"},
                                     data=json.dumps({"client_id": "me", "template_hash_id": th, "image": IMAGE, "disk": DISK_GB, "label": LABEL}).encode())
        try:
            with urllib.request.urlopen(req, timeout=60) as r: r = json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            badan = e.read().decode()[:300]
            if "insufficient_credit" in badan: sys.exit("KREDIT HABIS: pemilik isi dulu di cloud.vast.ai → Billing → Add Credit (minimal $5).")
            if "no_such_ask" in badan or "not available" in badan: print(f"tawaran {oid} keburu diambil orang, coba berikutnya"); continue
            sys.exit(f"GAGAL menyewa {oid} ({e.code}): {badan}")
        pid = r.get("new_contract")
        if r.get("success") and pid:
            print(f"DISEWA: id_pod {pid} (tawaran {oid}, tagihan mulai jalan). Lanjut: python3 alat/vast.py tunggu {pid}"); return
        sys.exit(f"GAGAL menyewa: {r}")
    sys.exit("Semua tawaran keburu diambil. Jalankan cari lagi.")


def tulis_ssh(host, port):
    cfg = pathlib.Path("~/.ssh/config").expanduser(); cfg.parent.mkdir(mode=0o700, exist_ok=True)
    t = cfg.read_text() if cfg.exists() else ""
    blok = (f"# >>> pod vast.ai (ditulis alat/vast.py)\nHost pod\n  HostName {host}\n  Port {port}\n  User root\n"
            f"  StrictHostKeyChecking accept-new\n  ServerAliveInterval 30\n# <<< pod vast.ai\n")
    t = re.sub(r"# >>> pod vast\.ai.*?# <<< pod vast\.ai\n", "", t, flags=re.S)
    # blok ditaruh di AKHIR berkas: blok Host di atas baris global membuat opsi global ikut masuk ke Host pod
    # (terukur 28 Nov 2026: UseKeychain ikut ke scope Host pod -> semua ssh Linux di PC gagal "Bad configuration option")
    t = t.rstrip("\n")
    cfg.write_text((t + "\n\n" if t else "") + blok); cfg.chmod(0o600)


def cmd_tunggu(a):
    pid = int(a[0]); t0 = time.time()
    while True:
        p = next((x for x in daftar_pod() if x["id"] == pid), None)
        if not p: sys.exit(f"Pod {pid} tidak ada di akun ini")
        st = p.get("actual_status"); pesan = " ".join((p.get("status_msg") or "").split())
        print(f"[{time.time() - t0:4.0f} dtk] status: {st} {pesan}"[:100], flush=True)
        if st == "running" and (p.get("ssh_host") or p.get("public_ipaddr")):
            # SSH langsung ke IP pod (proxy sshN.vast.ai terukur menolak sambungan); proxy hanya cadangan
            d = (p.get("ports") or {}).get("22/tcp") or []
            jalur = ([(p["public_ipaddr"], int(d[0]["HostPort"]))] if d and p.get("public_ipaddr") else []) + \
                    ([(p["ssh_host"], int(p["ssh_port"]))] if p.get("ssh_host") else [])
            for _ in range(12):
                for host, port in jalur:
                    r = subprocess.run(["ssh", "-F", "/dev/null", "-o", "BatchMode=yes",   # -F /dev/null: config pembeli bisa berisi opsi khusus Mac (UseKeychain) yang membuat ssh Linux berhenti
                                        "-o", "ConnectTimeout=15", "-o", "StrictHostKeyChecking=accept-new",
                                        "-p", str(port), f"root@{host}", "nvidia-smi --query-gpu=name --format=csv,noheader"],
                                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
                    if r.returncode == 0:
                        tulis_ssh(host, port)
                        print(f"NYALA: {r.stdout.strip()} (${p.get('dph_total', 0):.3f}/jam). ~/.ssh/config berisi 'Host pod'. Lanjut: ssh pod")
                        return
                print("pod nyala, SSH belum bisa masuk, coba lagi 15 dtk", flush=True); time.sleep(15)
            sys.exit(f"SSH ke pod {pid} gagal 3 menit. Cek 'python3 alat/vast.py kunci-ssh', atau hapus lalu sewa tawaran lain.")
        if st in ("exited", "offline") and time.time() - t0 > 120: sys.exit(f"Pod gagal nyala ({st}). Hapus: python3 alat/vast.py hapus {pid} --ya")
        if time.time() - t0 > 1200: sys.exit(f"Pod belum nyala sesudah 20 menit. Hapus lalu sewa tawaran lain: python3 alat/vast.py hapus {pid} --ya")
        time.sleep(15)


def cmd_daftar(a):
    L = daftar_pod()
    if not L: print("Tidak ada pod yang disewa. Tagihan GPU: nol."); return
    for p in L:
        print(f"id_pod {p['id']}  {p.get('gpu_name')}  {p.get('actual_status')}  ${p.get('dph_total', 0):.3f}/jam  label={p.get('label')}")


def cmd_hapus(a):
    if "--ya" not in a: sys.exit("Menghapus pod membuang semua isinya. Pastikan hasil sudah diunduh, tanya pemilik, lalu ulangi dengan --ya")
    pid = int(a[0]); p = next((x for x in daftar_pod() if x["id"] == pid), None)
    if not p: print(f"Pod {pid} sudah tidak ada."); return
    if p.get("label") != LABEL and "--paksa" not in a:
        sys.exit(f"Pod {pid} bukan sewaan alat ini (label {p.get('label')!r}). Tidak dihapus. Tambah --paksa hanya kalau pemilik menyuruh.")
    api("DELETE", f"/instances/{pid}/")
    for _ in range(12):
        time.sleep(5)
        if not any(x["id"] == pid for x in daftar_pod()):
            print(f"DIHAPUS: pod {pid} sudah hilang dari akun. Tagihan berhenti."); return
    sys.exit(f"Pod {pid} MASIH ADA sesudah 60 dtk: BELUM terhapus, masih ditagih. Ulangi perintah hapus atau cek di vast.ai")


P = {"cek": cmd_cek, "kunci-ssh": cmd_kunci_ssh, "cari": cmd_cari, "sewa": cmd_sewa, "tunggu": cmd_tunggu, "daftar": cmd_daftar, "hapus": cmd_hapus}
if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in P: sys.exit(__doc__)
    a = sys.argv[2:]
    if "--min-mbps" in a: MIN_MBPS = int(a[a.index("--min-mbps") + 1])
    if "--unduh" in a: UNDUH_GB = float(a[a.index("--unduh") + 1])
    if "--ram" in a: RAM_MB = int(a[a.index("--ram") + 1]) * 1000          # resep lipsync: --ram 128
    if "--disk" in a: DISK_GB = int(a[a.index("--disk") + 1])               # resep joget/lipsync: --disk 100
    F = ("--ram", "--disk", "--maks", "--min-mbps", "--unduh")
    FLAG_CARI = "".join(f" {k} {sys.argv[sys.argv.index(k) + 1]}" for k in ("--ram", "--disk", "--min-mbps", "--unduh") if k in sys.argv)
    # sewa memilih ulang tawaran dengan syarat yang sama, jadi flag cari WAJIB ikut ditulis di perintah sewa
    a = [x for i, x in enumerate(a) if x not in F and (i == 0 or a[i - 1] not in F)]
    if "--maks" in sys.argv: a += ["--maks", sys.argv[sys.argv.index("--maks") + 1]]
    P[sys.argv[1]](a)
<<<AKHIR>>>

<<<BERKAS alat/jaga-pod.py>>>
#!/usr/bin/env python3
"""jaga-pod.py: penjaga pod GPU selama render. Memeriksa antrean ComfyUI tiap menit; kalau antrean kosong dan tidak ada
render baru selama --diam menit, pod DIHAPUS otomatis lewat alat/vast.py (tagihan berhenti), lalu dicek sudah hilang.

WAJIB dijalankan begitu render pertama dikirim (pemilik sudah setuju hapus otomatis saat menyewa):
  nohup python3 alat/jaga-pod.py <id_pod> > jaga-pod.log 2>&1 &
  echo $! > jaga-pod.pid
Opsi: --url http://127.0.0.1:8188 (terowongan ke ComfyUI)  --diam 20 (menit)  --tiap 60 (detik)

Masih perlu pod (mau pasca, retake, tokoh kedua)? Buat berkas `jaga.tahan` di folder kerja: penjaga tidak menghapus
selama berkas itu ada. Hapus berkasnya kalau sudah selesai. Penjaga tidak pernah menghapus pod yang sedang merender.
Kalau ComfyUI tidak bisa dihubungi lewat terowongan, penjaga bertanya lewat `ssh pod` (render di pod tetap jalan
walau terowongan putus), dan hanya menghapus kalau pod juga terbukti menganggur.
"""
import argparse, json, pathlib, subprocess, sys, time, urllib.request

a = argparse.ArgumentParser(); a.add_argument("pod", type=int); a.add_argument("--url", default="http://127.0.0.1:8188")
a.add_argument("--diam", type=float, default=20); a.add_argument("--tiap", type=int, default=60)
a = a.parse_args()
VAST = pathlib.Path(__file__).with_name("vast.py")


def log(t): print(time.strftime("%H:%M:%S"), t, flush=True)


def antrean():
    """jumlah job jalan+antre, atau None kalau ComfyUI tidak bisa ditanya sama sekali"""
    try:
        with urllib.request.urlopen(a.url + "/queue", timeout=30) as r:
            q = json.loads(r.read().decode())
        return len(q.get("queue_running", [])) + len(q.get("queue_pending", []))
    except Exception:
        pass
    try:  # terowongan putus: tanya langsung di pod
        r = subprocess.run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "pod", "curl -s -m 20 localhost:18188/queue"],
                           capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
        q = json.loads(r.stdout)
        return len(q.get("queue_running", [])) + len(q.get("queue_pending", []))
    except Exception:
        return None


def masih_ada():
    """True = pod masih di akun, False = terbukti sudah hilang, None = tidak diketahui (API vast gagal / jaringan putus)."""
    try:
        r = subprocess.run([sys.executable, str(VAST), "daftar"], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return None
    if r.returncode != 0:
        return None
    if f"id_pod {a.pod} " in r.stdout:
        return True
    return False if ("Tidak ada pod yang disewa" in r.stdout or "id_pod " in r.stdout) else None


terakhir_sibuk = time.time(); gagal = 0
log(f"penjaga pod {a.pod} mulai: hapus otomatis sesudah antrean kosong {a.diam:g} menit (berkas jaga.tahan = tahan)")
while True:
    ada = masih_ada()
    if ada is None:
        log("daftar pod vast.ai tidak bisa dibaca (jaringan/API). Pod dianggap MASIH ADA dan terus dijaga."); time.sleep(a.tiap); continue
    if ada is False:
        log(f"pod {a.pod} sudah tidak ada di akun. Penjaga selesai."); break
    n = antrean()
    if n is None:
        gagal += 1; log(f"ComfyUI tidak bisa ditanya ({gagal}x). Pod TIDAK dihapus selama keadaannya tidak diketahui.")
        if gagal * a.tiap >= 3600 and not pathlib.Path("jaga.tahan").exists():
            log("60 menit ComfyUI dan ssh pod tidak bisa dihubungi: pod dianggap rusak dan DIHAPUS supaya tagihan berhenti" if not False else
                "60 minutes without reaching ComfyUI or ssh pod: the pod is treated as broken and DELETED so billing stops")
            r = subprocess.run([sys.executable, str(VAST), "hapus", str(a.pod), "--ya"], capture_output=True, text=True)
            log((r.stdout + r.stderr).strip()); time.sleep(20)
            if masih_ada() is False: break
            time.sleep(a.tiap); continue
        if gagal == 15: log("PERINGATAN: 15 menit tidak bisa memeriksa pod. Cek terowongan / ssh pod. Pod masih ditagih.")
        time.sleep(a.tiap); continue
    gagal = 0
    if n > 0:
        terakhir_sibuk = time.time(); log(f"render jalan/antre: {n} job")
    else:
        diam = (time.time() - terakhir_sibuk) / 60
        if pathlib.Path("jaga.tahan").exists():
            log(f"antrean kosong {diam:.0f} mnt, tapi jaga.tahan ada: pod dibiarkan (masih ditagih)")
        elif diam >= a.diam:
            log(f"antrean kosong {diam:.0f} menit: MENGHAPUS pod {a.pod}")
            r = subprocess.run([sys.executable, str(VAST), "hapus", str(a.pod), "--ya"], capture_output=True, text=True)
            log((r.stdout + r.stderr).strip())
            time.sleep(20)
            if masih_ada() is not False: log(f"BELUM TER-DESTROY (atau belum bisa dipastikan): pod {a.pod} mungkin masih ditagih. Coba lagi menit depan."); continue
            log(f"POD {a.pod} SUDAH DIHAPUS. Tagihan GPU berhenti."); break
        else:
            log(f"antrean kosong {diam:.0f}/{a.diam:g} menit")
    time.sleep(a.tiap)
<<<AKHIR>>>

<<<BERKAS alat/denah.py>>>
# denah.py: denah Blender sederhana untuk STILL PATOKAN dua tokoh (jarak & arah hadap pasti), dipakai sebagai acuan-tata.png.
# Kenapa: gambar AI per sudut mengarang jarak sendiri (di shot lebar 1,5 m, di close-up seperti menempel). Denah = satu ukuran nyata.
#   blender -b -P alat/denah.py -- <keluar.png> <pose> <jarak_m> [lensa_mm] [warna_A] [warna_B]
#   pose: duduk   = dua boneka duduk bersebelahan di bangku, menghadap kamera, kepala sedikit menoleh ke satu sama lain
#         berdiri = dua boneka berdiri berhadapan dari samping (profil), kamera tegak lurus
#   jarak_m: jarak antar-pusat badan (duduk 0,78 = celah ±20 cm "dekat tapi tidak nempel"; berdiri 0,8–1,0)
# Boneka A (kiri layar) dan B (kanan layar). Warna = warna baju (R,G,B 0..1), mis. 0.6,0.42,0.25 (camel) dan 0.2,0.25,0.16 (zaitun).
# Butuh Blender 4.x/5.x resmi (blender.org). Render Cycles 16 sampel ±10 dtk di CPU.
import bpy, math, os, sys
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
OUT, POSE, JARAK = os.path.abspath(a[0]), a[1], float(a[2]); LENSA = float(a[3]) if len(a) > 3 else 27
WA = tuple(float(x) for x in (a[4] if len(a) > 4 else "0.60,0.42,0.25").split(","))
WB = tuple(float(x) for x in (a[5] if len(a) > 5 else "0.20,0.25,0.16").split(","))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene


def bahan(rgb, kasar=0.6):
    m = bpy.data.materials.new("m"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = kasar
    return m


def kotak(x0, y0, z0, x1, y1, z1, m):
    bpy.ops.mesh.primitive_cube_add(location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.object
    o.scale = ((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2); o.data.materials.append(m); return o


def bola(x, y, z, r, m, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, z)); o = bpy.context.object; o.scale = s; o.data.materials.append(m); return o


kulit, rambut, gelap = bahan((0.55, 0.36, 0.24)), bahan((0.02, 0.02, 0.02)), bahan((0.05, 0.05, 0.06))
kotak(-3, -0.6, -0.02, 3, 3, 0, bahan((0.35, 0.33, 0.30), 0.2))           # lantai
kotak(-3, -0.47, 0, 3, -0.45, 2.3, bahan((0.85, 0.85, 0.82)))              # dinding belakang


def orang(x, y, arah, baju, duduk):
    """arah: derajat putar di sumbu z (0 = menghadap kamera/+y). Duduk di bangku z 0,47, berdiri di lantai."""
    bpy.ops.object.empty_add(location=(0, 0, 0)); induk = bpy.context.object; sebelum = set(bpy.data.objects)
    if duduk:
        for dx in (-0.12, 0.12): kotak(dx - 0.08, -0.15, 0.47, dx + 0.08, 0.32, 0.62, gelap); kotak(dx - 0.07, 0.24, 0, dx + 0.07, 0.36, 0.55, gelap)
        kotak(-0.21, -0.22, 0.55, 0.21, 0.02, 1.12, baju); kz, ky = 1.31, -0.08
    else:
        for dx in (-0.1, 0.1): kotak(dx - 0.07, -0.08, 0, dx + 0.07, 0.08, 0.9, gelap)
        kotak(-0.21, -0.12, 0.9, 0.21, 0.12, 1.48, baju); kz, ky = 1.67, 0.0
    bola(0, ky, kz, 0.115, kulit, (0.9, 1, 1.15)); bola(0, ky + 0.12, kz - 0.01, 0.025, kulit); bola(0, ky - 0.03, kz + 0.07, 0.12, rambut, (0.95, 0.95, 0.6))
    for o in set(bpy.data.objects) - sebelum - {induk}: o.parent = induk
    induk.rotation_euler = (0, 0, math.radians(arah)); induk.location = (x, y, 0)


if POSE == "duduk":
    kotak(-1.6, -0.35, 0.42, 1.6, 0.05, 0.47, bahan((0.12, 0.12, 0.12), 0.35))   # bangku
    orang(JARAK / 2, 0, 15, bahan(WA, 0.8), True); orang(-JARAK / 2, 0, -15, bahan(WB, 0.8), True)   # kamera menghadap -y: x besar = kiri layar
    cam, lihat = (0.0, 2.6, 1.2), (0.0, -0.1, 0.85)
else:
    orang(JARAK / 2, 0.7, 90, bahan(WA, 0.8), False); orang(-JARAK / 2, 0.7, -90, bahan(WB, 0.8), False)
    cam, lihat = (0.0, 3.2, 1.45), (0.0, 0.7, 1.15)
bpy.ops.object.light_add(type="AREA", location=(0, 1.5, 2.6)); bpy.context.object.data.energy = 300; bpy.context.object.data.size = 3
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.3
bpy.ops.object.camera_add(location=cam); c = bpy.context.object
c.rotation_euler = (Vector(lihat) - Vector(cam)).to_track_quat("-Z", "Y").to_euler(); c.data.lens = LENSA; c.data.sensor_fit = "VERTICAL"; c.data.sensor_height = 36
sc.camera = c; sc.render.engine = "CYCLES"; sc.cycles.samples = 16; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 576, 1024; sc.render.filepath = OUT; bpy.ops.render.render(write_still=True)
print("JADI", OUT)
<<<AKHIR>>>

<<<BERKAS alat/kirim.py>>>
#!/usr/bin/env python3
"""kirim.py: render SATU shot MiniMax H3 (reference-to-video, suara dikunci) ke ComfyUI di pod GPU.

Mesin v1.3: pi-H3 2 langkah (graf-render.json):
  UNET minimax_h3_ref2va_pruned_int8_convrot (Comfy-Org) + realism 0,5 + MysticXXX 0,8 + adapter pi_h3_2step_adapter
  (Load LakonLab Adapter, sesudah MysticXXX), encoder Molmo2, SigmaShift 12/3, pi-Flow Scheduler 2 langkah
  (max_raw_t 0,93, final_step_size_scale 0,6), euler, 9:16, 4 acuan, audio dikunci (T8 lock), atensi dense.
  Ukuran: --mp 1.5 (bawaan, ukuran produksi Komika), dan itu juga batas aman pi-H3 (di 2 MP muncul tangan ganda).
  Terukur (laporan uji sesi pi-H3, 26 Nov 2026): shot 311 frame di 1,5 MP, 166 dtk GPU.
  Masalah yang diketahui: di klip 311 frame kamera pi-H3 merayap mendekat (badan penuh jadi close-up di ±9 dtk).
  Klip di atas 192 frame (8 dtk) diberi PERINGATAN; cek bingkai awal, tengah, dan akhir tiap klip (KOMIKA-AI.md §10).

Pakai:
  python3 kirim.py --prompt prompt/shot-a.txt --kunci suara/kunci-a-311.wav \
      --ref acuan/plat-a.png --ref acuan/baju.png --ref acuan/wajah-sheet.png --ref acuan/wajah.png \
      --keluar mentah/shot-a.mp4 [--seed 7841] [--mp 1.5] [--url http://127.0.0.1:8188]

Urutan --ref = <Picture 1..4> di prompt: 1 plat lokasi, 2 foto baju, 3 lembar wajah, 4 foto wajah.
Panjang klip diambil dari trek --kunci (harus tepat N/24 detik dengan N = 17k+5; potong.py yang membuatnya).
Hasil: <keluar>.mp4 (24 fps mentah) + <keluar>.json (prompt_id, letak berkas di pod untuk pasca.py).
--kering <berkas>: tulis graf ke berkas itu tanpa mengirim (acuan tetap diunggah dan pod tetap diperiksa).
"""
import argparse, json, pathlib, subprocess, sys, time, urllib.error, urllib.request, uuid, re

# Nol kata negatif di prompt H3, termasuk soal kamera (aturan user 27 Nov 2026: "no zoom" itu pasti zoom; kata yang disebut
# justru dipanggil). Dialog di dalam <d>...</d> dikecualikan karena itu ucapan tokoh.
NEGATIF = re.compile(r"\b(no|not|never|nothing|nobody|none|neither|nor|nowhere|no-one|without|avoid|cannot|\w+n['’]t)\b", re.I)


def cek_negatif(teks):
    bersih = re.sub(r"<d>.*?</d>", " ", teks, flags=re.S)
    neg = sorted({m.group(0).lower() for m in NEGATIF.finditer(bersih)})
    if neg:
        sys.exit(f"DITOLAK: prompt memuat kata negatif {neg}. Tulis semuanya dalam bentuk positif, termasuk kamera "
                 "(mis. 'the frame stays exactly the same from the first frame to the last frame'). Kata yang disebut justru dipanggil.")

GRAF = pathlib.Path(__file__).with_name("graf-render.json")
WAJIB_MODEL = {
    "UNETLoader": ("unet_name", ["minimax_h3_ref2va_pruned_int8_convrot.safetensors"]),
    "LoraLoaderModelOnly": ("lora_name", ["h3-realism-people-t2v-i2v-r2v.safetensors", "MysticXXX_MMH3-V4.safetensors"]),
    "Load LakonLab Adapter": ("adapter_name", ["pi_h3_2step_adapter.safetensors"]),
    "VAELoader": ("vae_name", ["minimax_h3_video_vae_int8_convrot.safetensors", "minimax_h3_audio_vae_fp32.safetensors"]),
}
WAJIB_NODE = ("MolmoH3EncoderLoader", "MolmoH3ReferenceToVideo", "MiniMaxH3AudioLatentControlT8", "MiniMaxH3SigmaShift",
              "ResolutionSelector", "ModelAttentionBackend", "VHS_VideoCombine", "pi-Flow Scheduler", "Load LakonLab Adapter")
PASANG = "Jalankan alat/pasang-pod.sh di pod (§7), tunggu PASANG-SELESAI, lalu restart ComfyUI"
AMAN_MERAYAP = 192  # frame (8 dtk). Di klip 311 frame kamera pi-H3 terukur merayap mendekat; batas yang aman belum diuji
BAGIAN = ("subject_definitions:", "summary:", "retention_analysis:", "detailed_description:",
          "overall_soundscape:", "non_diegetic_music:")


def api(url, jalur, data=None, timeout=60, mentah=False):
    for coba in range(6):
        try:
            req = urllib.request.Request(url + jalur, data=None if data is None else json.dumps(data).encode(),
                                         headers={} if data is None else {"Content-Type": "application/json"})
            r = urllib.request.urlopen(req, timeout=timeout).read()
            return r if mentah else json.loads(r)
        except urllib.error.HTTPError as e:
            if e.code == 400:
                sys.exit("DITOLAK ComfyUI (400): " + e.read().decode()[:3000])
            err = e
        except Exception as e:  # terowongan putus sebentar
            err = e
        time.sleep(5 * (coba + 1))
    sys.exit(f"GAGAL menghubungi {url}{jalur}: {err}  (cek terowongan SSH ke pod)")


def pilihan(info, node, kolom):
    """Daftar berkas yang ditawarkan kolom combo sebuah node di /object_info, atau None kalau bentuknya tidak dikenal.
    ComfyUI memakai dua bentuk: [[berkas, ...], {...}] (node lama) dan ["COMBO", {"options": [berkas, ...]}] (node baru)."""
    masuk = info.get(node, {}).get("input", {})
    spek = masuk.get("required", {}).get(kolom) or masuk.get("optional", {}).get(kolom)
    if not spek:
        return None
    if isinstance(spek[0], list):
        return spek[0]
    if spek[0] == "COMBO" and len(spek) > 1 and isinstance(spek[1], dict):
        return spek[1].get("options")
    return None


def cek_pod(info):
    """Gerbang sebelum GPU: semua node dan berkas model resep ini ada di pod."""
    kurang = [n for n in WAJIB_NODE if n not in info]
    if kurang:
        sys.exit(f"DITOLAK: node belum terbaca di pod: {', '.join(kurang)}. "
                 f"(pi-Flow Scheduler dan Load LakonLab Adapter = node ComfyUI-piFlow.) {PASANG}")
    for node, (kolom, berkas) in WAJIB_MODEL.items():
        if node not in info:
            sys.exit(f"DITOLAK: node {node} belum terbaca di pod. {PASANG}")
        ada = pilihan(info, node, kolom)
        if ada is None:
            print(f"PERINGATAN: daftar {kolom} di {node} tidak terbaca dari /object_info; berkas {', '.join(berkas)} "
                  "tidak bisa dicek di depan (kalau tidak ada, ComfyUI menolak dengan 400)", flush=True)
            continue
        for b in berkas:
            if b not in ada:
                sys.exit(f"DITOLAK: pod belum punya {b} (kolom {kolom} di {node}). {PASANG}")


def unggah(url, p):
    nama = f"{uuid.uuid4().hex[:8]}-{p.name}"  # nama unik: berkas bernama sama saling menimpa di pod
    b = uuid.uuid4().hex
    badan = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{nama}\"\r\n"
             f"Content-Type: application/octet-stream\r\n\r\n").encode() + p.read_bytes() + \
            f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    r = urllib.request.urlopen(urllib.request.Request(url + "/upload/image", data=badan,
                               headers={"Content-Type": f"multipart/form-data; boundary={b}"}), timeout=600)
    return json.loads(r.read())["name"]


def durasi(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--prompt", required=True)
    a.add_argument("--ref", action="append", required=True)
    a.add_argument("--kunci", required=True, help="trek suara shot ini (wav dari potong.py)")
    a.add_argument("--keluar", required=True)
    a.add_argument("--seed", type=int, default=7841)
    a.add_argument("--mp", type=float, default=1.5, help="megapiksel 9:16; 1.5 = ukuran produksi Komika, juga batas aman pi-H3")
    a.add_argument("--url", default="http://127.0.0.1:8188")
    a.add_argument("--prefix", default="")
    a.add_argument("--kering", default="", help="tulis graf ke berkas ini tanpa mengirim (untuk memeriksa)")
    o = a.parse_args()
    url = o.url.rstrip("/")

    # --- gerbang: semua dicek SEBELUM GPU dipakai ---
    if not 0.1 <= o.mp <= 1.5:
        sys.exit(f"DITOLAK: --mp {o.mp}; pi-H3 aman sampai 1.5 MP (di 2 MP muncul tangan ganda, terukur di uji pi-H3)")
    teks = pathlib.Path(o.prompt).read_text().strip()
    cek_negatif(teks)
    if not teks.startswith("r34l1sm"):
        sys.exit("DITOLAK: baris pertama prompt harus 'r34l1sm' (pemicu LoRA realism; tanpa itu kulit jadi plastik)")
    for s in BAGIAN:
        if s not in teks:
            sys.exit(f"DITOLAK: prompt wajib punya bagian {s}")
    if len(o.ref) != 4:
        sys.exit("DITOLAK: --ref harus 4 (plat, baju, lembar wajah, foto wajah), urut sesuai <Picture 1..4>")
    for p in o.ref + [o.kunci]:
        if not pathlib.Path(p).is_file():
            sys.exit(f"DITOLAK: berkas tidak ada: {p}")
    n = round(durasi(o.kunci) * 24)
    if (n - 5) % 17:
        sys.exit(f"DITOLAK: trek {o.kunci} = {n} frame; harus 17k+5 (mis. 192, 243, 311, 362). Buat ulang dengan potong.py")
    if n > AMAN_MERAYAP:
        print(f"PERINGATAN: klip {n} frame ({n/24:.1f} dtk) > {AMAN_MERAYAP} frame (8 dtk). Di klip 311 frame kamera pi-H3 terukur "
              "merayap mendekat. Wajib cek bingkai awal, tengah, akhir (KOMIKA-AI.md §10); kalau merayap, pecah shot jadi <= 8 dtk",
              flush=True)

    cek_pod(api(url, "/object_info"))

    # --- isi graf ---
    g = json.loads(GRAF.read_text())
    prefix = o.prefix or f"komika/{pathlib.Path(o.keluar).stem}-{uuid.uuid4().hex[:4]}"
    g["16"]["inputs"].update(prompt=teks, length=n)
    g["22"]["inputs"]["megapixels"] = o.mp
    for i, k in enumerate(("300", "301", "302", "303")):
        g[k]["inputs"]["image"] = unggah(url, pathlib.Path(o.ref[i]))
    g["711"]["inputs"]["audio"] = unggah(url, pathlib.Path(o.kunci))
    g["37"]["inputs"]["noise_seed"] = o.seed
    g["46"]["inputs"]["filename_prefix"] = prefix
    if o.kering:
        pathlib.Path(o.kering).write_text(json.dumps(g, indent=1))
        sys.exit(f"KERING: graf ditulis ke {o.kering}, tidak dikirim")

    pid = api(url, "/prompt", {"prompt": g, "client_id": "komika-" + uuid.uuid4().hex[:8]}).get("prompt_id")
    if not pid:
        sys.exit("DITOLAK: ComfyUI tidak memberi prompt_id")
    print(f"kirim {pid}  {n} frame ({n/24:.2f} dtk)  seed {o.seed}", flush=True)

    t0 = time.time()
    while True:
        time.sleep(10)
        if time.time() - t0 > 3600:
            sys.exit(f"GAGAL: job {pid} belum selesai dalam 1 jam (ComfyUI mati? cek log pod)")
        try:
            h = api(url, f"/history/{pid}", timeout=30).get(pid)
        except SystemExit:
            continue
        if not h:
            continue
        st = h.get("status", {})
        if st.get("status_str") == "error":
            sys.exit("GAGAL render: " + json.dumps(st.get("messages", []))[-1500:])
        if not st.get("completed"):
            continue
        hasil = h.get("outputs", {}).get("46", {}).get("gifs", [])
        if not hasil:
            sys.exit("GAGAL: job selesai tanpa berkas video (cek log pod)")
        f = hasil[0]
        data = api(url, f"/view?filename={f['filename']}&subfolder={f['subfolder']}&type=output", timeout=900, mentah=True)
        k = pathlib.Path(o.keluar); k.parent.mkdir(parents=True, exist_ok=True); k.write_bytes(data)
        paket = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                                "stream=nb_read_packets", "-of", "csv=p=0", str(k)], capture_output=True, text=True).stdout.strip()
        if paket != str(n):
            sys.exit(f"GAGAL: unduhan terpotong ({paket} dari {n} frame). Jalankan ulang perintah yang sama dengan --seed sama")
        ms = {m[0]: m[1].get("timestamp", 0) for m in st.get("messages", [])}
        dtk = (ms.get("execution_success", 0) - ms.get("execution_start", 0)) / 1000
        k.with_suffix(".json").write_text(json.dumps({
            "prompt_id": pid, "seed": o.seed, "frame_n": n, "ref": o.ref, "kunci": o.kunci, "prompt": o.prompt,
            "di_pod": f"output/{f['subfolder']}/{f['filename']}".replace("//", "/"), "detik_gpu": dtk}, indent=1))
        print(f"JADI {k}  {n} frame, {dtk:.0f} dtk GPU, {len(data)/1e6:.1f} MB")
        return


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/graf-render.json>>>
{
 "7": {
  "class_type": "VAELoader",
  "inputs": {
   "vae_name": "minimax_h3_video_vae_int8_convrot.safetensors"
  }
 },
 "8": {
  "class_type": "pi-Flow Scheduler",
  "inputs": {
   "model": [
    "42",
    0
   ],
   "steps": 2,
   "min_raw_t": 0.0,
   "max_raw_t": 0.93,
   "final_step_size_scale": 0.6
  }
 },
 "11": {
  "class_type": "VAEDecode",
  "inputs": {
   "samples": [
    "26",
    0
   ],
   "vae": [
    "7",
    0
   ]
  }
 },
 "13": {
  "class_type": "VAELoader",
  "inputs": {
   "vae_name": "minimax_h3_audio_vae_fp32.safetensors"
  }
 },
 "16": {
  "class_type": "MolmoH3ReferenceToVideo",
  "inputs": {
   "clip": [
    "21",
    0
   ],
   "vae": [
    "7",
    0
   ],
   "audio_vae": [
    "13",
    0
   ],
   "prompt": "__PROMPT__",
   "width": [
    "22",
    0
   ],
   "height": [
    "22",
    1
   ],
   "length": "__FRAME_N__",
   "ref_image_size": "match",
   "ref_images.ref_image_0": [
    "300",
    0
   ],
   "ref_images.ref_image_1": [
    "301",
    0
   ],
   "ref_images.ref_image_2": [
    "302",
    0
   ],
   "ref_images.ref_image_3": [
    "303",
    0
   ]
  }
 },
 "21": {
  "class_type": "MolmoH3EncoderLoader",
  "inputs": {}
 },
 "22": {
  "class_type": "ResolutionSelector",
  "inputs": {
   "aspect_ratio": "9:16 (Portrait Widescreen)",
   "megapixels": 1.5,
   "multiple": 32
  }
 },
 "26": {
  "class_type": "SamplerCustomAdvanced",
  "inputs": {
   "noise": [
    "37",
    0
   ],
   "guider": [
    "33",
    0
   ],
   "sampler": [
    "29",
    0
   ],
   "sigmas": [
    "8",
    0
   ],
   "latent_image": [
    "710",
    0
   ]
  }
 },
 "29": {
  "class_type": "KSamplerSelect",
  "inputs": {
   "sampler_name": "euler"
  }
 },
 "33": {
  "class_type": "BasicGuider",
  "inputs": {
   "model": [
    "40",
    0
   ],
   "conditioning": [
    "16",
    0
   ]
  }
 },
 "37": {
  "class_type": "RandomNoise",
  "inputs": {
   "noise_seed": "__SEED__"
  }
 },
 "40": {
  "class_type": "ModelAttentionBackend",
  "inputs": {
   "model": [
    "42",
    0
   ],
   "attention": "comfy kitchen attention"
  }
 },
 "42": {
  "class_type": "MiniMaxH3SigmaShift",
  "inputs": {
   "model": [
    "80",
    0
   ],
   "shift_video": 12.0,
   "shift_audio": 3.0
  }
 },
 "43": {
  "class_type": "UNETLoader",
  "inputs": {
   "unet_name": "minimax_h3_ref2va_pruned_int8_convrot.safetensors",
   "weight_dtype": "default"
  }
 },
 "46": {
  "class_type": "VHS_VideoCombine",
  "inputs": {
   "images": [
    "11",
    0
   ],
   "audio": [
    "710",
    1
   ],
   "frame_rate": 24.0,
   "loop_count": 0,
   "filename_prefix": "__PREFIX__",
   "format": "video/h264-mp4",
   "pix_fmt": "yuv420p",
   "crf": 12,
   "save_metadata": false,
   "trim_to_audio": false,
   "pingpong": false,
   "save_output": true
  }
 },
 "300": {
  "class_type": "LoadImage",
  "inputs": {
   "image": "__REF1__"
  }
 },
 "301": {
  "class_type": "LoadImage",
  "inputs": {
   "image": "__REF2__"
  }
 },
 "302": {
  "class_type": "LoadImage",
  "inputs": {
   "image": "__REF3__"
  }
 },
 "303": {
  "class_type": "LoadImage",
  "inputs": {
   "image": "__REF4__"
  }
 },
 "711": {
  "class_type": "LoadAudio",
  "inputs": {
   "audio": "__SUARA__"
  }
 },
 "710": {
  "class_type": "MiniMaxH3AudioLatentControlT8",
  "inputs": {
   "av_latent": [
    "16",
    1
   ],
   "source_audio": [
    "711",
    0
   ],
   "audio_vae": [
    "13",
    0
   ],
   "mode": "lock",
   "strength": 0.35
  }
 },
 "70": {
  "class_type": "LoraLoaderModelOnly",
  "inputs": {
   "model": [
    "43",
    0
   ],
   "lora_name": "h3-realism-people-t2v-i2v-r2v.safetensors",
   "strength_model": 0.5
  }
 },
 "71": {
  "class_type": "LoraLoaderModelOnly",
  "inputs": {
   "model": [
    "70",
    0
   ],
   "lora_name": "MysticXXX_MMH3-V4.safetensors",
   "strength_model": 0.8
  }
 },
 "80": {
  "class_type": "Load LakonLab Adapter",
  "inputs": {
   "model": [
    "71",
    0
   ],
   "adapter_name": "pi_h3_2step_adapter.safetensors",
   "adapter_strength": 1.0
  }
 }
}
<<<AKHIR>>>

<<<BERKAS alat/suara.py>>>
#!/usr/bin/env python3
"""suara.py: buat SATU take dialog lewat ElevenLabs Text-to-Dialogue (eleven_v4), semua kalimat sekali jalan.

  python3 suara.py suara/dialog.json suara/take.mp3

dialog.json (contoh di templat/dialog.json):
  {"model_id": "eleven_v4", "language_code": "id", "settings": {"stability": 0.0},
   "inputs": [{"voice_id": "<suara komika>", "text": "[curious] Mas yang itu. Kerja apa?"},
              {"voice_id": "<suara penonton>", "text": "[shouting from the back] Ojol, Mbak!"}]}

Kunci API: variabel ELEVENLABS_API_KEY, atau baris pertama ~/.elevenlabs_key. Kunci tidak pernah dicetak.
Satu take saja: dengarkan, cek kata dengan cek-take.py, kalau lolos itu yang dipakai.
"""
import json, os, pathlib, sys, urllib.error, urllib.request

if len(sys.argv) != 3:
    sys.exit(__doc__)
kunci = os.environ.get("ELEVENLABS_API_KEY") or pathlib.Path.home().joinpath(".elevenlabs_key").read_text().split()[0]
badan = json.loads(pathlib.Path(sys.argv[1]).read_text())
req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-dialogue?output_format=mp3_44100_128",
                             data=json.dumps(badan).encode(),
                             headers={"xi-api-key": kunci, "Content-Type": "application/json"})
try:
    data = urllib.request.urlopen(req, timeout=600).read()
except urllib.error.HTTPError as e:
    sys.exit(f"ElevenLabs menolak ({e.code}): {e.read().decode()[:800]}")
keluar = pathlib.Path(sys.argv[2]); keluar.parent.mkdir(parents=True, exist_ok=True); keluar.write_bytes(data)
print(f"JADI {keluar} ({len(data)/1e6:.2f} MB)")
<<<AKHIR>>>

<<<BERKAS alat/cek-take.py>>>
#!/usr/bin/env python3
"""cek-take.py: pastikan take suara mengucapkan SEMUA kalimat naskah, urut, tanpa kata tambahan (ElevenLabs Scribe).

  python3 cek-take.py suara/take.mp3 suara/naskah.txt [--bahasa ind]

naskah.txt: satu baris = satu kalimat yang harus terucap, berurutan, tanpa tag [ekspresi].
Mencetak jam mulai–selesai tiap kalimat (dipakai untuk menulis waktu di prompt H3 dan subtitle).
Vonis LOLOS hanya kalau semua kalimat ada, urut, dan tidak ada kata tambahan.
Kunci API: ELEVENLABS_API_KEY atau baris pertama ~/.elevenlabs_key.
"""
import argparse, json, os, pathlib, re, subprocess, sys

a = argparse.ArgumentParser()
a.add_argument("take"); a.add_argument("naskah"); a.add_argument("--bahasa", default="ind")
a.add_argument("--json", default="")
o = a.parse_args()
kunci = os.environ.get("ELEVENLABS_API_KEY") or pathlib.Path.home().joinpath(".elevenlabs_key").read_text().split()[0]
r = subprocess.run(["curl", "-s", "-X", "POST", "-H", f"xi-api-key: {kunci}", "https://api.elevenlabs.io/v1/speech-to-text",
                    "-F", "model_id=scribe_v1", "-F", f"language_code={o.bahasa}", "-F", f"file=@{o.take}",
                    "-F", "timestamps_granularity=word"], capture_output=True, text=True)
d = json.loads(r.stdout or "{}")
if "words" not in d:
    sys.exit("SCRIBE GAGAL: " + r.stdout[:400])


def bersih(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


kata = [w for w in d["words"] if w.get("type") == "word"]
kb = [bersih(w["text"]) for w in kata]
baris = [b.strip() for b in pathlib.Path(o.naskah).read_text().splitlines() if b.strip()]
print(f"TEKS TERDENGAR: {d.get('text')}\n")
masalah, jam, i = [], [], 0
for b in baris:
    target = [bersih(x) for x in b.split() if bersih(x)]
    hit, panjang = None, len(target)
    for s in range(i, len(kb) - len(target) + 1):
        if kb[s:s + len(target)] == target:
            hit = s; break
    if hit is None:  # Scribe kadang menyambung kata ("kerjaapa"): cocokkan gabungan hurufnya
        gabung = "".join(target)
        for s in range(i, len(kb)):
            acc = ""
            for e in range(s, len(kb)):
                acc += kb[e]
                if acc == gabung:
                    hit, panjang = s, e - s + 1; break
                if len(acc) >= len(gabung) or not gabung.startswith(acc):
                    break
            if hit is not None:
                break
    if hit is None:
        masalah.append(f"HILANG / BEDA: «{b}»"); jam.append((b, None, None)); continue
    if hit > i:
        masalah.append(f"KATA TAMBAHAN sebelum «{b}»: {' '.join(w['text'] for w in kata[i:hit])}")
    seg = kata[hit:hit + panjang]
    jam.append((b, seg[0]["start"], seg[-1]["end"]))
    i = hit + panjang
if i < len(kb):
    masalah.append(f"KATA TAMBAHAN di akhir: {' '.join(w['text'] for w in kata[i:])}")
for b, t0, t1 in jam:
    print(f"  {'   --   ' if t0 is None else f'{t0:6.2f}–{t1:6.2f}'}  {b}")
print("\nVONIS: " + ("GAGAL" if masalah else "LOLOS"))
for m in masalah:
    print("  - " + m)
if o.json:
    pathlib.Path(o.json).write_text(json.dumps({"jam": [{"baris": b, "mulai": t0, "selesai": t1} for b, t0, t1 in jam],
                                                "masalah": masalah}, indent=1, ensure_ascii=False))
sys.exit(1 if masalah else 0)
<<<AKHIR>>>

<<<BERKAS alat/potong.py>>>
#!/usr/bin/env python3
"""potong.py: potong satu take suara jadi trek per shot yang siap mengunci H3.

Langkah 1, lihat jeda hening (calon titik potong):
  python3 potong.py hening suara/take.mp3

Langkah 2, potong di titik yang dipilih (detik, di DALAM jeda hening, sesudah tawa penonton reda):
  python3 potong.py potong suara/take.mp3 15.30 31.92 47.10
  tambahkan --min 124 supaya tiap shot paling pendek 124 frame (5,17 dtk; untuk drama yang butuh jeda/reaksi)

Tiap potongan diberi hening 0,5 dtk di depan (pancingan; dibuang lagi waktu rakit), lalu diisi hening di belakang
sampai panjangnya tepat N/24 detik dengan N = 17k+5 (syarat H3). Hasil: suara/kunci-a-<N>.wav, kunci-b-<N>.wav, ...
Shot H3 aman sampai ±16 dtk; potongan yang lebih panjang ditolak, potong di jeda lain.
"""
import pathlib, re, subprocess, sys

DEPAN = 0.5


def durasi(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout)


if len(sys.argv) < 3 or sys.argv[1] not in ("hening", "potong"):
    sys.exit(__doc__)
take = pathlib.Path(sys.argv[2])

if sys.argv[1] == "hening":
    log = subprocess.run(["ffmpeg", "-i", str(take), "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    mulai = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    akhir = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    print(f"{take}: {durasi(take):.2f} dtk. Jeda hening (potong di tengahnya):")
    for s, e in zip(mulai, akhir):
        print(f"  {s:7.2f} – {e:7.2f}   tengah {(s + e) / 2:7.2f}   ({e - s:.2f} dtk)")
    sys.exit(0)

args = sys.argv[3:]
MIN = 5
if "--min" in args:
    i = args.index("--min"); MIN = int(args[i + 1]); del args[i:i + 2]
titik = [0.0] + [float(x) for x in args] + [durasi(take)]
rencana = []
for i, (s, e) in enumerate(zip(titik, titik[1:])):
    n = 5
    while n / 24 < e - s + DEPAN or n < MIN:
        n += 17
    if n / 24 > 16.6:
        sys.exit(f"DITOLAK: potongan {i + 1} ({s:.2f}–{e:.2f}) jadi {n / 24:.1f} dtk; terlalu panjang, tambah titik potong")
    rencana.append((s, e, n))
for i, (s, e, n) in enumerate(rencana):
    huruf = "abcdefghijklmnopqrstuvwxyz"[i]
    k = take.parent / f"kunci-{huruf}-{n}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-i", str(take), "-af",
                    f"adelay={int(DEPAN * 1000)}:all=1,apad=whole_dur={n / 24:.6f}", "-t", f"{n / 24:.6f}",
                    "-ar", "44100", "-ac", "1", str(k)], check=True)
    print(f"{k}  {s:.2f}–{e:.2f} dtk -> {n} frame ({n / 24:.3f} dtk)")
# dicatat untuk rakit.sh: tiap shot dipotong tepat sepanjang bunyinya, jadi jam di cek-take = jam di video jadi
import json
(take.parent / "potongan.json").write_text(json.dumps(
    {"abcdefghijklmnopqrstuvwxyz"[i]: {"mulai": round(s, 3), "selesai": round(e, 3), "frame": n}
     for i, (s, e, n) in enumerate(rencana)}, indent=1))
print(f"titik potong dicatat di {take.parent / 'potongan.json'}")
<<<AKHIR>>>

<<<BERKAS alat/pasca.py>>>
#!/usr/bin/env python3
"""pasca.py: haluskan klip H3 mentah jadi 60 fps (RIFE), lalu tajamkan 2x (DLSS5), semuanya DI POD.

Urutan wajib: RIFE dulu di resolusi asli, BARU DLSS. Kebalikannya (DLSS dulu lalu RIFE di 2x) menghabiskan RAM pod.
Dipotong kecil supaya RAM tidak meledak: RIFE per 50+1 frame, DLSS per 100 frame, satu job sekali.
Klip mentah dibaca langsung dari folder output pod (tidak diunggah ulang).

  python3 pasca.py mentah/shot-a.json pasca/shot-a.mp4 [--ssh pod] [--url http://127.0.0.1:8188] [--tanpa-dlss]

mentah/shot-a.json = berkas pendamping yang ditulis kirim.py (berisi letak klip di pod).
--ssh = nama host pod di ~/.ssh/config (bawaan "pod"). --comfy = folder ComfyUI di pod (bawaan /workspace/ComfyUI).
--tanpa-dlss: berhenti sesudah 60 fps (pakai ini kalau DLSS belum terpasang).
"""
import argparse, json, pathlib, subprocess, sys, time, urllib.error, urllib.request, uuid

p = argparse.ArgumentParser()
p.add_argument("mentah_json"); p.add_argument("keluar")
p.add_argument("--ssh", default="pod"); p.add_argument("--url", default="http://127.0.0.1:8188")
p.add_argument("--comfy", default="/workspace/ComfyUI")
p.add_argument("--rife-potong", type=int, default=50); p.add_argument("--dlss-potong", type=int, default=100)
p.add_argument("--tanpa-dlss", action="store_true")
a = p.parse_args()
API = a.url.rstrip("/"); C = a.comfy.rstrip("/")
if not a.tanpa_dlss:   # cek di depan, supaya RIFE tidak jalan dulu lalu dibuang karena DLSS tidak ada
    try:
        _oi = json.load(urllib.request.urlopen(API + "/object_info/RH_DLSS5Enhance", timeout=60))
    except Exception:
        _oi = None
    if _oi is not None and "RH_DLSS5Enhance" not in _oi:
        sys.exit("DITOLAK: node DLSS (RH_DLSS5Enhance) belum terpasang di pod. Jalankan ulang dengan --tanpa-dlss "
                 "(berhenti di 60 fps), atau pasang DLSS dulu (DLSS=1 bash pasang-pod.sh).")
info = json.loads(pathlib.Path(a.mentah_json).read_text())
MASUK = f"{C}/{info['di_pod']}"; n = int(info["frame_n"])
TAG = "pasca-" + uuid.uuid4().hex[:6]; ANT = f"{C}/output/komika"
KERJA = pathlib.Path(a.keluar).parent / (pathlib.Path(a.keluar).stem + "-kerja"); KERJA.mkdir(parents=True, exist_ok=True)


def sh(cmd):
    return subprocess.run(["ssh", "-o", "BatchMode=yes", a.ssh, cmd], check=True, stdin=subprocess.DEVNULL,
                          capture_output=True, text=True).stdout


def frame_pod(f):
    return int(sh(f"ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 '{f}'").split()[0])


def frame_lokal(f):
    return int(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries",
                                        "stream=nb_read_frames", "-of", "csv=p=0", str(f)]).decode().split()[0])


def simpan(prefix, gambar):
    return {"class_type": "VHS_VideoCombine", "inputs": {"images": gambar, "frame_rate": 60, "loop_count": 0,
            "filename_prefix": prefix, "format": "video/h264-mp4", "pix_fmt": "yuv420p", "crf": 14,
            "save_metadata": False, "trim_to_audio": False, "pingpong": False, "save_output": True}}


def muat(video, mulai, jumlah):
    return {"class_type": "VHS_LoadVideoPath", "inputs": {"video": video, "force_rate": 0, "custom_width": 0,
            "custom_height": 0, "frame_load_cap": jumlah, "skip_first_frames": mulai, "select_every_nth": 1}}


def jalan(g, batas=1800):
    try:
        pid = json.load(urllib.request.urlopen(urllib.request.Request(
            API + "/prompt", data=json.dumps({"prompt": g, "client_id": TAG}).encode(),
            headers={"Content-Type": "application/json"}), timeout=60))["prompt_id"]
    except urllib.error.HTTPError as e:
        sys.exit("DITOLAK: " + e.read().decode()[:1500])
    t0 = time.time()
    while True:
        time.sleep(5)
        if time.time() - t0 > batas:
            sys.exit(f"GAGAL: job {pid} tidak selesai dalam {batas} dtk")
        try:
            h = json.load(urllib.request.urlopen(API + f"/history/{pid}", timeout=30)).get(pid)
        except Exception as e:
            print("  cek riwayat gagal, coba lagi:", e, flush=True); continue
        if not h:
            continue
        st = h["status"]
        if st.get("status_str") == "error":
            sys.exit("GAGAL: " + json.dumps(st.get("messages", []))[-1500:])
        if st.get("completed"):
            v = [x for x in h["outputs"].get("6", {}).get("gifs", []) if x["filename"].endswith(".mp4")][-1]
            return f'{C}/output/{v.get("subfolder", "")}/{v["filename"]}', time.time() - t0


sh(f"mkdir -p '{ANT}'")
print(f"masuk {MASUK}: {n} frame", flush=True)

# 1. RIFE x5 lalu ambil tiap frame ke-2 = 24 -> 60 fps, per potongan, dipangkas + disambung di pod
per = a.rife_potong * 5 // 2
potong = []
for i, s in enumerate(range(0, n - 1, a.rife_potong)):
    cap = min(a.rife_potong + 1, n - s)
    g = {"1": muat(MASUK, s, cap),
         "2": {"class_type": "RIFE VFI", "inputs": {"frames": ["1", 0], "ckpt_name": "rife47.pth", "clear_cache_after_n_frames": 10,
               "multiplier": 5, "fast_mode": True, "ensemble": False, "scale_factor": 1.0, "dtype": "float16",
               "torch_compile": False, "batch_size": 4}},
         "3": {"class_type": "VHS_SelectEveryNthImage", "inputs": {"images": ["2", 0], "select_every_nth": 2, "skip_first_images": 0}},
         "6": simpan(f"komika/{TAG}-r{i:02d}", ["3", 0])}
    f, d = jalan(g)
    akhir = s + cap >= n
    t = f"{ANT}/{TAG}-t{i:02d}.mp4"
    sh(f"ffmpeg -v error -y -i '{f}' " + ("" if akhir else f"-frames:v {per} ") +
       f"-c:v libx264 -crf 12 -pix_fmt yuv420p -r 60 '{t}' && rm -f '{f}'")
    potong.append(t)
    print(f"RIFE {i:02d} ({s}-{s + cap}) {d:.0f} dtk", flush=True)
r60 = f"{ANT}/{TAG}-60fps.mp4"
sh(f"printf \"file '%s'\\n\" {' '.join(potong)} > /tmp/{TAG}.txt && ffmpeg -v error -y -f concat -safe 0 -i /tmp/{TAG}.txt "
   f"-c copy '{r60}' && rm -f /tmp/{TAG}.txt " + " ".join(f"'{x}'" for x in potong))
m = frame_pod(r60); target = round(n * 2.5)
print(f"60 fps: {m} frame (target {target})", flush=True)
if abs(m - target) > 3:
    sys.exit(f"GAGAL: hasil RIFE {m} frame, seharusnya {target}")

# 1b. Potongan keras antar-shot JANGAN diinterpolasi RIFE (terukur 26 Nov 2026: 1-2 frame "morph" dua wajah tercampur di tiap
# potongan klip multishot). Potongan dicari di klip 24 fps sumber (selisih luma 128x72 > max(20, 4x median) dan > 2,5x kedua
# tetangga, sama dengan /h3-60-real), lalu frame 60 fps di celah potongan diganti frame terdekat dari shot-nya sendiri.
# Panjang dan sinkron suara tidak berubah.
POTONG_PY = r'''
import subprocess, sys, numpy as np
sumber, r60, keluar = sys.argv[1:4]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sumber, "-vf", "scale=128:72:flags=area,format=gray", "-f", "rawvideo", "-"],
                     capture_output=True, check=True).stdout
g = np.frombuffer(raw, np.uint8).reshape(-1, 72, 128).astype(np.float32)
if len(g) < 3: print("POTONGAN 0"); sys.exit(0)
d = np.abs(g[1:] - g[:-1]).mean(axis=(1, 2)); ambang = max(20.0, 4.0 * float(np.median(d)))
pad = np.concatenate([[0.0], d, [0.0]]); tet = np.maximum(pad[:-2], pad[2:])
cuts = [int(j) for j in np.nonzero((d > ambang) & (d > 2.5 * tet))[0]]
ganti = []
for j in cuts:                       # celah antara frame sumber j dan j+1 = output k dengan j < k/2,5 < j+1
    kA, kB = int(np.floor(j * 2.5)), int(np.ceil((j + 1) * 2.5))
    for k in range(kA + 1, kB):
        ganti.append((k, kA if k / 2.5 - j < 0.5 else kB))
print("POTONGAN", len(cuts), "frame diganti", len(ganti), " ".join(f"{k}<-{s}" for k, s in ganti))
if not ganti: sys.exit(0)
n = len(ganti); f = f"[1:v]split={n}" + "".join(f"[s{i}]" for i in range(n)) + ";"
prev = "0:v"
for i, (k, s) in enumerate(ganti):
    f += f"[{prev}][s{i}]freezeframes=first={k}:last={k}:replace={s}[v{i}];"; prev = f"v{i}"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", r60, "-i", r60, "-filter_complex", f.rstrip(";"), "-map", f"[{prev}]", "-map", "0:a?",
                "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-r", "60", "-c:a", "copy", keluar], check=True)
'''
cek = sh(f"P=$(ls /venv/main/bin/python 2>/dev/null || command -v python3); $P - '{MASUK}' '{r60}' '{r60}.tanpa-morph.mp4' <<'PY'\n{POTONG_PY}\nPY\n"
         f"[ -f '{r60}.tanpa-morph.mp4' ] && mv '{r60}.tanpa-morph.mp4' '{r60}'; true")
print(cek.strip().splitlines()[-1] if cek.strip() else "POTONGAN ?", flush=True)

if a.tanpa_dlss:
    subprocess.run(["scp", "-q", "-o", "BatchMode=yes", f"{a.ssh}:{r60}", a.keluar], check=True)
    sh(f"rm -f '{r60}'")
    print(f"JADI {a.keluar} {frame_lokal(a.keluar)} frame (60 fps, tanpa DLSS)")
    sys.exit(0)

# 2. DLSS5 2x per potongan dari berkas 60 fps, tiap potongan ditarik ke laptop
daftar = KERJA / "daftar.txt"; daftar.write_text("")
for i, s in enumerate(range(0, m, a.dlss_potong)):
    c = min(a.dlss_potong, m - s)
    g = {"1": muat(r60, s, c),
         "8": {"class_type": "CreateVideo", "inputs": {"images": ["1", 0], "fps": 60.0}},
         "5": {"class_type": "RH_DLSS5Enhance", "inputs": {"video": ["8", 0], "upscaling_mode": "2x (Performance)", "style": "default",
               "preset": 0, "intensity": 1.0, "tone": 1.0, "structure": 0.5, "skin": 0.25, "auto_mask": "on", "motion": "auto",
               "scene_change_threshold": 0.24, "batch_mode": "temporal sequence", "warmup_frames": 1, "keep_audio": "on",
               "backend": "auto", "channel_order": "auto", "hdr": "off", "global_tone": -1.0, "detail": 1.0, "color": 1.0,
               "runtime_dir": "", "wine_prefix": "/workspace/dlss5/prefix"}},
         "7": {"class_type": "GetVideoComponents", "inputs": {"video": ["5", 1]}},
         "6": simpan(f"komika/{TAG}-d{i:02d}", ["7", 0])}
    f, d = jalan(g)
    lok = KERJA / f"d{i:02d}.mp4"
    subprocess.run(["scp", "-q", "-o", "BatchMode=yes", f"{a.ssh}:{f}", str(lok)], check=True)
    sh(f"rm -f '{f}'")
    if frame_lokal(lok) != c:
        sys.exit(f"GAGAL: potongan DLSS {i:02d} {frame_lokal(lok)} frame, seharusnya {c}")
    with daftar.open("a") as h:
        h.write(f"file '{lok.resolve()}'\n")
    print(f"DLSS {i:02d} ({s}-{s + c}) {d:.0f} dtk", flush=True)
sh(f"rm -f '{r60}'")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(daftar), "-c", "copy", a.keluar], check=True)
print(f"JADI {a.keluar} {frame_lokal(a.keluar)} frame (target {target})")
<<<AKHIR>>>

<<<BERKAS alat/rakit.sh>>>
#!/bin/bash
# rakit.sh: sambung semua shot jadi satu video vertikal siap posting.
#   bash alat/rakit.sh a b c d e
# Membaca pasca/shot-<x>.mp4 (60 fps dari pasca.py) dan suara/kunci-<x>-<N>.wav, plus rakit/sub.ass.
# Tiap shot: buang 0,5 dtk pancingan di depan, tampilan lembut ala video HP, 720x1280 60 fps.
# Suara diambil dari trek ASLI (bukan dari keluaran H3), supaya tidak ada bunyi tambahan karangan model.
# Hasil: final/video.mp4
set -euo pipefail
[ $# -ge 1 ] || { echo "pakai: bash alat/rakit.sh a b c ..."; exit 1; }
mkdir -p rakit final
# encoder GPU NVIDIA kalau ada, kalau tidak CPU
if ffmpeg -hide_banner -encoders 2>/dev/null | grep -q h264_nvenc && nvidia-smi >/dev/null 2>&1; then
  ENC=(-c:v h264_nvenc -preset p6 -rc vbr -cq 18); ENC_AKHIR=(-c:v h264_nvenc -preset p6 -rc vbr -b:v 3000k -maxrate 4000k -bufsize 6000k)
else
  ENC=(-c:v libx264 -preset medium -crf 18); ENC_AKHIR=(-c:v libx264 -preset medium -b:v 3000k -maxrate 4000k -bufsize 6000k)
fi
LOOK="scale=540:960:flags=bicubic,gblur=sigma=1.0,scale=720:1280:flags=bicubic,noise=c0s=7:c0f=t,eq=contrast=0.95:saturation=0.95,format=yuv420p"
: > rakit/daftar.txt; : > rakit/daftar-suara.txt
for x in "$@"; do
  v=pasca/shot-$x.mp4; [ -f "$v" ] || v=mentah/shot-$x.mp4          # belum dipasca? pakai mentah
  w=$(ls suara/kunci-$x-*.wav | head -1)
  # panjang bunyi asli shot ini (dari potong.py); sisa hening di ujung klip dibuang
  T=$(python3 -c "import json;d=json.load(open('suara/potongan.json'))['$x'];print(round(d['selesai']-d['mulai'],3))")
  ffmpeg -v error -y -ss 0.5 -t "$T" -i "$v" -vf "$LOOK" -an -r 60 "${ENC[@]}" rakit/$x.mp4
  ffmpeg -v error -y -ss 0.5 -t "$T" -i "$w" -ar 48000 -ac 1 rakit/$x.wav
  echo "file '$x.mp4'" >> rakit/daftar.txt; echo "file '$x.wav'" >> rakit/daftar-suara.txt
  echo "shot $x siap"
done
# sambung lewat concat demuxer (membaca satu per satu, hemat RAM)
ffmpeg -v error -y -f concat -safe 0 -i rakit/daftar.txt -c copy rakit/semua.mp4
ffmpeg -v error -y -f concat -safe 0 -i rakit/daftar-suara.txt -c:a pcm_s16le rakit/semua.wav
SUB=""; [ -f rakit/sub.ass ] && SUB="subtitles=sub.ass:fontsdir=.,"
cd rakit && ffmpeg -v error -y -i semua.mp4 -i semua.wav -map 0:v -map 1:a -vf "${SUB}format=yuv420p" -r 60 \
  "${ENC_AKHIR[@]}" -c:a aac -b:a 160k -shortest -movflags +faststart ../final/video.mp4
cd .. && ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 final/video.mp4
echo "JADI final/video.mp4"
<<<AKHIR>>>

<<<BERKAS templat/prompt-shot.txt>>>
r34l1sm

subject_definitions:
<Subject 1> is the small open mic comedy bar stage seen in <Picture 1> from {{TEMPAT_KAMERA}}: {{ISI_PANGGUNG}}.
<Subject 2> is the young Indonesian {{PEREMPUAN_ATAU_LAKI}} with brown skin of <Picture 3> and <Picture 4>, wearing the outfit of <Picture 2>: {{BUSANA}}.
<Audio 1> is the complete finished soundtrack of this video: {{SUARA_KOMIKA}} through the microphone, {{SUARA_PENONTON}} answering from somewhere in the dark audience, and the audience laughing. Speaker S1 is {{SUARA_KOMIKA}} and belongs to <Subject 2>. Speaker S2 is {{SUARA_PENONTON}} from the dark audience, a person who is outside the frame.

summary:
[reference generation + audio reference] The target video is one continuous phone video of the same live stand-up comedy show in {{KOTA}}, recorded from {{TEMPAT_KAMERA}}: <Subject 2> stands alone on the stage of <Subject 1> with a handheld microphone and {{RINGKASAN_ISI_SHOT}}.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - {{BENDA_PANGGUNG_SATU_PER_SATU}}, all staying exactly where they are in <Picture 1>.
<Subject 2> (appears in [Shot 1]): fully_preserved - the identity of the Indonesian {{PEREMPUAN_ATAU_LAKI}} with brown skin from <Picture 3> and <Picture 4>; {{BUSANA}} of <Picture 2> exactly as they look in <Picture 2>.
<Audio 1>: fully_copy - the whole soundtrack is kept exactly as recorded; the lips of <Subject 2> move only with the words of S1, and they stay closed while the voice from the audience answers.

detailed_description:
The target video is an ordinary phone video of a live stand-up comedy show, vertical 9:16, recorded by someone sitting {{TEMPAT_KAMERA}}, looking exactly like <Picture 1>. The phone rests on the edge of the stage in front of that seat, so the frame stays exactly the same from the first frame to the last frame. From the very first frame <Subject 2> stands in the middle of the frame, {{POSISI_DI_PANGGUNG}}, seen from {{SISI_BADAN}}, from {{BATAS_ATAS}} down to {{BATAS_BAWAH}}, filling about {{LEBAR_TOKOH}} of the frame width, {{BENDA_PATOKAN_DI_FRAME}}. The size of <Subject 2> in the frame at the end of the video is exactly the same as in the first frame. Slight phone-video softness and mild compression, natural colours, real everyday skin with fine pores.
<Subject 2>, the young Indonesian {{PEREMPUAN_ATAU_LAKI}} with brown skin in {{BUSANA_SINGKAT}} of <Picture 2>, stands alone on the stage, feet planted on the same spot for the whole video, holding the same black handheld microphone with a silver ball grille in the right hand near the mouth for the whole video, the left hand free for small gestures. <Subject 2> is the only person on the stage. <Subject 2> is talking with the same person sitting in the dark crowd {{ARAH_PENONTON}}, behind this camera, so the whole head of <Subject 2> is turned a little toward {{ARAH_DI_FRAME}}, toward that person, for the whole video, the feet staying where they are.
[Shot 1] (0 to {{DETIK_SHOT}} seconds) One continuous shot. {{SIKAP_AWAL}}. From {{JAM_KALIMAT_1}} seconds <Subject 2> (S1), {{CIRI_SUARA}}, says into the microphone: <d>[Indonesian] {{KALIMAT_1}}</d> At {{JAM_GERAK_1}} seconds {{SATU_GERAK_WAJAH_ATAU_TANGAN}}. <Subject 2> (S1) says {{CARA_BICARA}}: <d>[Indonesian] {{KALIMAT_2}}</d> From {{JAM_TAWA}} seconds the audience laughs and {{REAKSI}}. From {{JAM_PENONTON}} seconds <Subject 2> listens with closed lips while the voice answers from the crowd: <d>[Indonesian] {{KALIMAT_PENONTON}}</d> At {{JAM_GERAK_2}} seconds {{SATU_GERAK_LAGI}}. <Subject 2> (S1) says: <d>[Indonesian] {{KALIMAT_PUNCHLINE}}</d> The microphone stays in the right hand of <Subject 2> until the last frame.
RULE FOR THIS VIDEO: the camera is a Static Shot, the phone resting on the edge of the stage, and it holds the same framing from the first frame to the last frame.

overall_soundscape:
Exactly the sound of <Audio 1>: a small comedy bar recorded on a phone from {{TEMPAT_KAMERA}}, the voice through the room speakers with the echo of the room, a voice answering from the dark crowd, warm real audience laughter.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/dialog.json>>>
{
 "model_id": "eleven_v4",
 "language_code": "id",
 "settings": {"stability": 0.0},
 "inputs": [
  {"voice_id": "ISI_VOICE_ID_KOMIKA", "text": "[live stand-up comedy, crowd work, speaking into a handheld microphone, curious and friendly] Mas yang itu. Mas kerja apa?"},
  {"voice_id": "ISI_VOICE_ID_PENONTON", "text": "[shouting from far back in the dark audience, casual, a bit shy] Ojol, Mbak!"},
  {"voice_id": "ISI_VOICE_ID_KOMIKA", "text": "[surprised, leaning back] Ojol? [audience laughs] [suspicious] Yang tiap hari bilang otw padahal masih mandi?"},
  {"voice_id": "ISI_VOICE_ID_PENONTON", "text": "[shouting from far back, embarrassed] Kadang-kadang doang, Mbak!"},
  {"voice_id": "ISI_VOICE_ID_KOMIKA", "text": "[audience laughs] [deadpan] Kadang-kadang... berarti kalau saya pesan, peluangnya lima puluh lima puluh ya?"}
 ]
}
<<<AKHIR>>>

<<<BERKAS templat/gambar-tokoh.txt>>>
Make FOUR images of the SAME person in this one session, saved in the current folder as 1-wajah.png, 2-wajah-samping.png, 3-badan.png and 4-sheet.png. The face, hair or head covering, outfit and lighting must stay identical across all four.

The person: {{NAMA}}, a {{PEREMPUAN_ATAU_LAKI}} Indonesian {{UMUR}} with warm brown skin, {{BENTUK_WAJAH}}, {{MATA_DAN_ALIS}}, {{HIDUNG_DAN_BIBIR}}, {{SATU_TANDA_KHAS}}. {{RAMBUT_ATAU_KERUDUNG}}. Real skin with visible fine pores and a soft matte finish, no shine, no plastic smoothing. A confident, slightly playful expression. This is an invented person, not any real or famous person.
Outfit: {{BUSANA_LENGKAP}}.

1-wajah.png: vertical 9:16, a close-up portrait from the chest up, looking straight into the camera, slight smile.
2-wajah-samping.png: vertical 9:16, the same close-up framing, head turned three-quarters to the left, neutral face.
3-badan.png: vertical 9:16, full body standing, head to feet, relaxed pose with one hand on the hip.
4-sheet.png: a landscape 16:9 character reference sheet on a plain light grey background with no text or labels. Top row: full body front view, full body side view, full body back view. Bottom row: four head-and-shoulder close-ups with different expressions: a soft smile, a flat deadpan face, laughing, and one raised eyebrow.

All images: an ordinary smartphone photo against a plain light grey wall, soft even daylight from a window, natural true colours, mild phone sharpening. No text, no watermark, no brand logos.
<<<AKHIR>>>

<<<BERKAS templat/gambar-baju.txt>>>
Open and look at 1-wajah.png first. It shows {{NAMA}}. The photo below shows exactly this same person with exactly the same face: the same eyes, eyebrows, nose, lips, {{SATU_TANDA_KHAS}}, the same warm brown skin tone.

Make ONE photo, vertical 9:16, saved as baju.png in the current folder.
{{NAMA}} stands full body, head to feet, relaxed, one hand loosely at the side, in this outfit for today's video:
- {{BAGIAN_ATAS}};
- {{BAGIAN_BAWAH}};
- {{AKSESORIS_DAN_SEPATU}}.
Real everyday skin with visible fine pores and a soft matte finish.
An ordinary smartphone photo against a plain light grey wall, soft even daylight from a window, natural true colours, mild phone sharpening. No text, no watermark, no brand logos.
<<<AKHIR>>>

<<<BERKAS templat/gambar-plat.txt>>>
Make ONE photograph, vertical 9:16, saved as plat-{{HURUF_SHOT}}.png in the current folder.

A small open mic comedy bar stage in {{KOTA}}, Indonesia, photographed with a smartphone by someone sitting {{TEMPAT_KAMERA}}. The stage is empty, with nobody on it.
On the stage, each object in one fixed place: {{ISI_PANGGUNG}}.
The stage takes up the middle of the frame, with enough empty floor in the centre for one standing person seen from head to knees.

Rendered as a real photograph of a real small comedy bar: a scuffed wooden stage floor, a matte painted back wall with a faint texture, worn real materials. An ordinary smartphone snapshot taken from the audience seat, slightly tilted handheld framing, natural colours, mild phone-camera sharpening, a little sensor noise. No watermark, no brand logos, no text.
<<<AKHIR>>>

<<<BERKAS templat/sub.ass>>>
[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Putih,Arial Black,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,5,2,5,40,40,0,1
Style: Kuning,Arial Black,54,&H0000E6FF,&H0000E6FF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,5,2,5,40,40,0,1
Style: Oren,Arial Black,54,&H00148CFF,&H00148CFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,5,2,5,40,40,0,1
Style: Hook,Arial Black,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&HC0000000,0,0,0,0,100,100,0,0,3,14,0,5,40,40,0,1
Style: HookK,Arial Black,52,&H0000E6FF,&H0000E6FF,&H00000000,&HC0000000,0,0,0,0,100,100,0,0,3,14,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
; Hook 3 detik pertama: dua baris besar di tengah layar (putih + kuning)
Dialogue: 1,0:00:00.00,0:00:03.00,Hook,,0,0,0,,{\pos(360,640)}AKU TANYA PENONTON...
Dialogue: 1,0:00:00.00,0:00:03.00,HookK,,0,0,0,,{\pos(360,760)}RUPANYA DIA OJOL!
; Kalimat komika = Putih, punchline = Kuning, suara penonton = Oren. Jam = persis jam di suara/jam.json (cek-take.py).
Dialogue: 0,0:00:00.10,0:00:02.30,Putih,,0,0,0,,{\pos(360,1100)}MAS YANG ITU.
Dialogue: 0,0:00:02.40,0:00:03.50,Putih,,0,0,0,,{\pos(360,1100)}MAS KERJA APA?
Dialogue: 0,0:00:03.70,0:00:05.00,Oren,,0,0,0,,{\pos(360,1100)}OJOL, MBAK!
<<<AKHIR>>>

