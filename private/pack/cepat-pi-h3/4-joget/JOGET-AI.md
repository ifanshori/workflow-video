> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI CEPAT (mesin pi-H3 2 langkah).** Paket ini punya versi KUALITAS untuk resep yang sama di folder `kualitas-prism/`
> (mesin PRISM 8 langkah, lebih lambat). SEBELUM menyewa pod, beri tahu pemilik versi
> mana yang sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi kualitas: berhenti, minta
> ia memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# JOGET AI: paket satu berkas (Paket Komplit AI, v1.1, November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop (Claude Code di terminal atau di aplikasi Claude Desktop Mac/Windows,
> pilih **Code**, bukan Chat; atau Codex, Antigravity, atau agen lain yang bisa membaca berkas dan menjalankan perintah
> terminal), masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin video joget try-on AI pertamaku."**
> Selebihnya agen yang memandu. Kamu cukup memilih produk dan tren joget, menyewa pod GPU, dan menilai hasilnya.

Hasil resep ini: **tokoh AI buatanmu sendiri mencoba baju dari foto listing marketplace sambil berjoget mengikuti tren
TikTok asli**: baju setia ke foto listing, gerak menyalin video kreator, latar bilik ruang ganti mall atau butik.
9:16, 1080×1920, 60 fps, ±15 detik, dengan teks hook, label bahan, kartu harga, dan lagu. Untuk konten affiliate
(TikTok Shop, Shopee Video, Reels). Contoh jadi ada di folder `contoh/` di samping berkas ini.

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu sedang membantu pemilik laptop ini membuat **video joget try-on** dengan tokoh AI rekaan mereka, memakai resep yang
dipakai produksi sungguhan oleh Paket Komplit AI (persona "Mira", produk kemeja/blus, November 2026):
foto listing → tokoh (sekali) → acuan baju per warna → **still tokoh berbaju di latar** → video tren dipotong jadi
**penuntun** → **MiniMax H3 + LoRA TARA (motion transfer), satu job utuh** di pod GPU → QA → RIFE 60 fps → DLSS 2x →
rakit (teks, kartu listing, lagu) → posting berlabel AI.

**Versi 1.1 mengganti mesin render** dari graf lama 8 langkah ke pi-H3 2 langkah (UNET ref2va int8 + LoRA TARA + adapter pi-H3 +
node piFlow; node BFS NativeTemporal, CFGGuider, euler, dan decode tiled tetap). Dengan mesin baru baru SATU klip joget yang
dirender dan diukur (Melda putih, 345 frame, seed, penuntun, dan acuan sama, §2): geraknya sama frame demi frame dengan graf
lama di 4 titik yang dicek. Temuan lain di bawah berasal dari graf lama kecuali disebut lain. Periksa klip pertama dengan teliti (§11).

Cara kerja dengan berkas ini:

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.** Aturan penting tersebar (terutama §1, §9,
   §15); yang terlewat baru ketahuan sesudah GPU dibayar.
2. **Bongkar lampiran.** Bagian terakhir berisi semua skrip dan templat di antara baris `<<<BERKAS jalur>>>` dan
   `<<<AKHIR>>>`. Tanyakan pemilik di folder mana proyeknya ditaruh (usul: `~/joget-ai`), lalu jalankan pembongkar §17.
3. **Kerjakan fase demi fase (§3–§14), berurutan.** Satu fase selesai dan dinilai pemilik, baru lanjut.
4. **Kunci dan kata sandi:** resep ini tidak butuh kunci API selain kunci vast.ai (untuk sewa pod). Akun pod (vast.ai) dan langganan gambar dipegang
   pemilik sendiri; kunci SSH tetap di `~/.ssh`. Jangan pernah menampilkan, mencetak, atau menulis isi kunci, token,
   atau kata sandi ke log atau ke berkas proyek. Pembayaran dan login dilakukan pemilik sendiri.
5. **Yang berbayar selalu minta izin dulu**, dengan perkiraan biayanya (pod GPU per jam, gambar kalau tidak lewat
   langganan). Pod yang sudah tidak dipakai: **hancurkan sendiri lewat `alat/vast.py hapus`** sesudah pemilik setuju (bukan cuma dimatikan; disk
   tetap ditagih).
6. **Satu dulu, baru banyak.** Render SATU warna, periksa (§10), tunjukkan ke pemilik, baru warna berikutnya. Semua
   skrip berhenti di galat pertama.
7. **Periksa hasil sendiri sebelum melapor**, dengan lembar frame (`alat/lembar-qa.sh`), bukan dari tebakan. Kalau kamu
   tidak bisa melihat gambar/video, katakan begitu; yang menilai rasa tetap pemilik.
8. **Patuhi §1** (aturan isi, lisensi, dan aturan jualan).

## 1. Aturan isi dan lisensi (wajib)

**MiniMax H3** dipakai di bawah *MiniMax H3 Community License Agreement*
(https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE). Ringkasan (bukan nasihat hukum; teks lisensi yang berlaku):
- Syarat pemakaian lengkap ada di teks lisensi di atas; pemilik yang membacanya dan memutuskan. **Lokasi pod GPU bebas**, di
  negara mana pun; pilih penawaran dengan internet cepat dan biaya total paling murah (§9).
- Komersial boleh selama omzet di bawah 20 juta dolar AS per tahun. Produk komersial menampilkan tulisan **"MiniMax H3"**.
- Hasil video milik pembuatnya; pembuat yang bertanggung jawab atas isinya. Berkas ini tidak membagikan bobot model.
  NOTICE: *"MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved."*

| model / node | sumber | lisensi |
|---|---|---|
| minimax_h3_ref2va_pruned_int8_convrot (UNET) | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| pi-H3 2-step adapter (`pi_h3_2step_adapter`) | huggingface.co/Lakonik/pi-H3 | lisensi H3 (MiniMax H3 Community License) |
| ComfyUI-piFlow (node adapter + pi-Flow Scheduler) | github.com/Lakonik/ComfyUI-piFlow | Apache-2.0 |
| LoRA motion transfer TARA v1.0 | huggingface.co/Alissonerdx/Minimax-H3-ComfyUI (`loras/`) | kartu model: "other"; baca kartunya |
| ComfyUI-BFSNodes (node TARA) | github.com/alisson-anjos/ComfyUI-BFSNodes | GPL-3.0 |
| Molmo2-8B H3 encoder | huggingface.co/Alissonerdx/Molmo2-8B-Minimax-H3 | Apache-2.0 |
| VAE video H3 | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| RIFE (ComfyUI-Frame-Interpolation) | github.com/Fannovel16/ComfyUI-Frame-Interpolation | lihat repo |
| DLSS5 (opsional) | github.com/Konohamaru04/ComfyUI-NVIDIA-DLSS-Frame-Interpolation | build komunitas, bukan rilis resmi NVIDIA |
| Robust Video Matting (opsional, ganti latar) | github.com/PeterL1n/RobustVideoMatting | GPL-3.0 |
| Font Poppins, Plus Jakarta Sans | Google Fonts | SIL OFL |

**Video penuntun** adalah rekaman kreator lain. Resep ini hanya mengambil **geraknya**: wajah, badan, baju, dan latar
kreator tidak muncul di hasil (diperiksa di §10). Jangan mengunggah ulang rekaman penuntunnya, jangan memakai video
anak/remaja di bawah umur sebagai penuntun, dan pilih tren joget yang memang ditiru banyak orang.

**Musik:** lagu asli dari video tren itu lagu pihak ketiga. Untuk posting, paling aman pasang lagu dari **library musik
platform** saat mengunggah (TikTok/IG), atau lagu berlisensi. Lagu asli penuntun boleh dipakai untuk pratinjau; kalau
tetap diposting dengan lagu itu, pemilik menerima risiko dibisukan atau diklaim.

**Aturan jualan:** klaim di teks dan caption **hanya yang tertulis di listing** (bahan, ukuran, harga, terjual).
Caption menyebut "Visual dibuat dengan AI; tampilan asli bisa berbeda", dan **label konten AI platform selalu dinyalakan**.

**Isi yang tidak boleh dibuat** (Acceptable Use Policy H3 dan aturan platform): wajah, nama, atau suara orang nyata tanpa
izin tertulisnya (termasuk wajah model di foto listing; yang dipakai dari listing hanya bajunya); anak di bawah umur;
konten seksual (pakaian sopan, kamera tidak menyorot bagian tubuh); hoaks; video AI yang disamarkan sebagai rekaman asli.
Tokoh di paket ini (Mira) tokoh rekaan; pemilik membuat tokohnya sendiri.

## 2. Yang dibutuhkan

**Di laptop:** agen AI, Python 3.10+, ffmpeg (dengan libass untuk teks), OpenSSH, curl, yt-dlp. Opsional untuk ganti
latar: `pip install torch av numpy pillow`. Agen: periksa satu per satu (`ffmpeg -filters | grep subtitles`) dan bantu
pasang yang belum ada.

**Akun** (perkiraan November 2026, cek halaman resminya):

| akun | untuk | perkiraan |
|---|---|---|
| satu langganan agen AI | menjalankan langkah-langkah ini | ±$20/bulan |
| Codex (ChatGPT) **atau** Nano Banana Pro (Gemini) | tokoh, acuan baju, still latar | ikut langganan yang ada |
| vast.ai | pod RTX 5090 32 GB, **RAM ≥40 GB**, disk ≥100 GB | ±$0,4–1,4/jam |

**Angka render H3 (mesin pi-H3 2 langkah, v1.1):** TARA satu warna (Melda putih, 345 frame 576×1024, seed, penuntun, dan acuan
sama): **242,7 detik GPU** (±4 menit, model sudah termuat) di vast.ai RTX 5090 32 GB; graf lama 8 langkah di pod yang sama
972,4 detik. Bingkainya sama dengan graf lama, dan geraknya sama frame demi frame di 4 titik yang dicek. Sumber: uji sesi pi-H3
Paket Komplit AI, 26 Nov 2026. Warna lain belum dirender di pi-H3.

**Angka lain** (terukur dengan graf lama di RTX 5090, RAM kontainer 39 GB, sebelum v1.1):
- pasang pod pertama kali: ±20–40 menit (unduh ±29 GB dengan UNET lama; total dengan UNET ref2va belum diukur ulang; DLSS +10 menit);
- RIFE 60 + DLSS 2x satu klip: ±5–8 menit di pod sendiri (pasca tidak berubah di v1.1);
- satu video satu warna ≈ 25 menit GPU, empat warna ≈ 1,5 jam, dengan TARA graf lama ±16 menit per warna. Dengan pi-H3 belum diukur.

## 3. Fase 0: Siapkan folder proyek

1. Bongkar lampiran (§17). Unduh font teks ke `fonts/`:
   ```
   curl -fsSL -o fonts/Poppins-Bold.ttf https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Bold.ttf
   curl -fsSL -o "fonts/PlusJakartaSans[wght].ttf" "https://github.com/google/fonts/raw/main/ofl/plusjakartasans/PlusJakartaSans%5Bwght%5D.ttf"
   ```
2. Satu produk = satu subfolder di `acuan/`, `prompt/`, `rakit/` (mis. `acuan/melda/`). Tiap warna = nama sendiri
   (`melda-putih`, `melda-hitam`). Versi baru = **nama berkas baru**; jangan menimpa hasil yang sudah dilihat pemilik.

## 4. Fase 1: Produk dan foto listing

1. Pemilik memilih produk dari marketplace (yang laku, foto listing jelas). Simpan tangkapan layar foto tampak depan
   **tiap warna** ke `acuan/<produk>/listing-<warna>.png` (±350 px cukup).
2. **Tulis ciri baju dari FOTO, bukan dari judul listing**: kerah, kancing (hitung! "brownies = 3 kancing, bukan 4"
   terbukti salah dari judul), lengan, manset, ikat pinggang/aksesori, panjang kelim, bahan. Contoh Melda: kemeja
   crinkle, lengan balon bermanset, **tali kain dengan empat mata rantai emas besar hanya di depan**, kelim panjang.
3. Catat harga, jumlah warna, ukuran, angka terjual dari listing untuk teks dan caption (§13).

## 5. Fase 2: Tokoh (sekali per tokoh)

`templat/gambar-wajah-badan.txt` → satu sesi Codex/Nano Banana, dua gambar: `acuan/wajah.png` (kepala-bahu) dan
`acuan/badan.png` (seluruh badan, kaus putih + jeans). Kunci identitas ditulis jelas: bentuk wajah, **tahi lalat**,
warna kulit, warna dan tatanan rambut, proporsi badan.
- Tokoh Indonesia: tulis **"Indonesian … a round/oval Southeast Asian face … warm light-tan sawo matang skin"**. Tanpa
  itu model memberi wajah Eropa; dengan "brown skin" saja memberi wajah India (terukur).
- Rambut berwarna dan tertata ("ash brown blow-out") membuat tokoh terlihat "niat"; pemilik menilai ini penting.
- Tunjukkan ke pemilik. Tokoh ini dipakai untuk semua produk berikutnya.

## 6. Fase 3: Acuan baju per warna

`templat/gambar-acuan-baju.txt` → **satu sesi per produk untuk semua warna** (pose, latar abu, wajah konsisten).
Lampirkan wajah, badan, dan foto listing tiap warna; ciri baju ditulis dengan kata-kata dan "only the top matters;
ignore the listing models". Periksa tiap hasil terhadap foto listing: bentuk, warna, **jumlah kancing**, aksesori.
Satu model gambar, satu gambar per langkah; jangan membuat varian ganda untuk dibandingkan.

## 7. Fase 4: Still latar per warna (= `<Picture 1>` TARA)

`templat/gambar-still-latar.txt` → tokoh memakai baju itu **di latar tujuan**, framing **kepala sampai atas lutut**
(sama dengan framing penuntun), **tiap warna di sudut/pintu berbeda** (satu latar tidak dipakai dua klip). Latar yang
terbukti: koridor bilik ruang ganti mall (pintu laminasi krem, engsel krom) dan butik dinding sage/krem. Tanpa cermin
yang memantulkan wajah. Simpan `acuan/<produk>/still-<warna>.png`. Tunjukkan ke pemilik sebelum GPU.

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

## 8. Fase 5: Penuntun gerak (video tren)

1. **Pilih tren.** Syarat: **satu penari**, seluruh badan atau kepala–lutut, **kamera HP diam**, ±15 dtk, gerak jelas
   (bahu, pinggul, tangan, setengah putar). Yang terbukti bagus: kreator affiliate baju yang joget santai, dan tren
   viral asli (mis. "Bow Bow Bow", 14 jt tayangan; "Dame Hombro" versi tutorial). Ditolak: video kelompok/klip musik,
   video dengan stiker atau teks besar menutupi penari, penari di bawah umur, stok video joget (geraknya hambar:
   "dance biasa aja, yang paling viral di tiktok"). Semua warna dalam satu produk memakai penuntun **yang sama**,
   supaya ganti baju di rakit jatuh pada gerak yang sama.
2. **Unduh tanpa cookie:** `yt-dlp -o penuntun/sumber-<nama>.mp4 "<url>"`. Jangan pakai `--cookies-from-browser` dan
   jangan unduh massal dari akun yang dipakai jualan (akun bisa ditandai "perilaku otomatis").
3. **Potong ke penuntun** 576×1024, 24 fps, **tepat 345 frame** (= 14,4 dtk; aturan H3: frame = 17k+5):
   ```
   bash alat/siapkan-penuntun.sh penuntun/sumber-bow.mp4 penuntun/bow.mp4              # membuat cek/grid-bow.jpg
   bash alat/siapkan-penuntun.sh penuntun/sumber-bow.mp4 penuntun/bow.mp4 562:1000:320:450 0.5
   ```
   Agen melihat grid (garis merah = tiap 10%), memilih crop 9:16 yang memuat penari kepala–lutut dan **membuang teks
   layar** (sisa teks yang ikut bisa muncul sebagai noda di latar hasil). **Resolusi penuntun = resolusi keluaran TARA.**
4. Video tutorial yang diperlambat (mis. "0.75x") boleh dipakai: dirakit nanti dengan kecepatan 1,33 supaya kembali normal.

## 9. Fase 6: Sewa dan pasang pod GPU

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
1. `python3 alat/vast.py cari --disk 100` menampilkan 5 RTX 5090 yang internetnya kencang (≥1000 Mbps) dan biaya bandwidth-nya
   paling murah (bukan di Tiongkok karena Hugging Face diblokir di sana). vast.ai menagih unduhan per GB, dan tarifnya beda sampai
   10x antar-host: unduhan model ±56 GB bisa ±$0,15 atau ±$2,2 (resep ini mengunduh lebih sedikit, lihat §2; `cari` menghitung
   dengan 56 GB kecuali diberi `--unduh <GB>`). Karena itu daftarnya diurutkan dari perkiraan total ($/jam × waktu kerja + biaya
   unduh/unggah), bukan dari $/jam saja. Pilih baris teratas. Kalau kosong: `cari --disk 100 --min-mbps 700`.
   **Minta izin pemilik dengan menyebut $/jam dan perkiraan totalnya.**
2. Sesudah pemilik bilang ya: `python3 alat/vast.py sewa --ya --maks <$/jam yang disetujui> --disk 100` (tawaran yang keburu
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
3. Uji pod: `ssh pod 'nvidia-smi --query-gpu=name,memory.total --format=csv; free -g; df -h /workspace'`.
4. `scp alat/pasang-pod.sh pod:/root/ && ssh pod 'DLSS=1 setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'`
   → tunggu `PASANG-SELESAI` (`ssh pod 'tail -n 30 /root/pasang.log'`). Tanpa `DLSS=1` pasca berhenti di 60 fps 576×1024
   (`pasca.py --tanpa-dlss`) dan rakit memperbesarnya biasa: lebih lunak, tapi tetap jadi.
   Skrip ini memasang mesin pi-H3: UNET ref2va dan adapter pi-H3 (ukurannya dicek per byte) dan node ComfyUI-piFlow pada
   commit yang diuji, di samping LoRA TARA dan node BFS. Ia juga mencetak versi ComfyUI (piFlow butuh 0.45.0 atau lebih baru)
   dan versi transformers/accelerate. Log harus berakhir `PASANG-SELESAI` dengan baris "semua node resep terbaca"; kalau
   `PASANG-SELESAI-DENGAN-GAGAL`, baca baris `GAGAL` dan perbaiki dulu. Molmo2 dipasang lewat `requirements-molmo.txt` (transformers 4.57.1 + accelerate); terukur 26 Nov 2026 di pod vast baru: tanpa itu render pertama gagal `No module named accelerate`. Kalau render pertama galat
   `No module named accelerate` atau `... unexpected keyword cache`, lihat §15.
5. Terowongan: `ssh -N -L 8188:localhost:18188 pod` (biarkan jalan di terminal/latar). Cek: `curl -s localhost:8188/queue`.
6. **Batas yang pernah menjatuhkan pod** (RAM kontainer ±40 GB): TARA 576×1024 paling banyak **345 frame** per job
   (566 frame → kontainer mati); jangan memuat video piksel resolusi besar ratusan frame dalam satu job; RIFE/DLSS
   selalu dipotong (sudah di `pasca.py`); **RIFE dulu, baru DLSS** (kebalikannya menghabiskan RAM). Dimensi H3 wajib
   kelipatan 32.

## 10. Fase 7: Prompt TARA dan render SATU warna

1. Salin `templat/prompt-tara-contoh-bilik.txt` (latar bilik) atau `templat/prompt-tara-contoh-butik.txt` (butik) ke
   `prompt/<produk>-<warna>.txt`, lalu tulis ulang **kalimat per kalimat** untuk tokoh, baju, dan latarmu:
   - baris pertama `motion_transfer:`, lalu enam bagian H3 (subject_definitions, summary, retention_analysis,
     detailed_description, overall_soundscape, non_diegetic_music);
   - `<Picture 1>` = still berbaju di latar, `<Picture 2>` = wajah; etnis dan ciri wajah ditulis eksplisit;
   - **baju penari penuntun diganti dengan tegas**: "The outfit of the dancer in the guide is replaced by the outfit of
     <Picture 1>, as requested: <ciri utama baju>, exactly as in <Picture 1>." Tanpa kalimat ini baju/siluet penari
     ikut terbawa (terukur 29-30 Nov 2026: lengan jadi 3/4 dan badan blus jadi ketat mengikuti kebaya/korset penari;
     tanpa penjelasan baju sama sekali, video memakai baju penari). Ciri baju lengkap tetap ditulis di kalimat sebelumnya;
   - "The setting is replaced by the … of <Picture 1>, as requested." dan "The camera framing, distance and angle of the
     guide stay exactly as they are.";
   - ciri baju lengkap dan positif (jumlah kancing, aksesori, panjang kelim); urutan gerak penuntun digambarkan singkat;
   - **nol kata negatif di seluruh prompt, termasuk soal kamera** (no/not/never/without/nothing/nobody…; aturan pemilik 27 Nov 2026: "no zoom" pasti zoom); `kirim-tara.py` menolak prompt yang memuatnya. Penuntun berhijab →
     tokoh tanpa hijab: "her head uncovered, her long … hair falling freely over her shoulders" (terbukti tidak bocor);
   - tutup dengan "Identity stays stable through every turn and gesture; she remains a single person."
2. Periksa graf tanpa GPU: `python3 alat/kirim-tara.py --guide penuntun/bow.mp4 --prompt prompt/melda-putih.txt
   --ref acuan/melda/still-putih.png --ref acuan/wajah.png --keluar mentah/melda-putih.mp4 --kering cek/graf.json`
3. Render (jalankan di latar, tunggu `JADI` atau `GAGAL`/`DITOLAK`):
   ```
   python3 alat/kirim-tara.py --guide penuntun/bow.mp4 --prompt prompt/melda-putih.txt \
     --ref acuan/melda/still-putih.png --ref acuan/wajah.png --keluar mentah/melda-putih.mp4 > mentah/melda-putih.log 2>&1
   ```
   Hasil `mentah/melda-putih.mp4` (24 fps, lossless, ±100–200 MB) + `.json` (letak di pod untuk pasca). Setelan di
   dalam graf sudah terkunci (UNET ref2va, TARA 1.0, adapter pi-H3 1.0 sesudah TARA, SigmaShift 12/3, BFS NativeTemporal
   2.0/0.2/0.25/6.0, pi-Flow Scheduler 2 langkah euler, simpan crf 0). `kirim-tara.py` menolak sebelum GPU dipakai kalau node
   piFlow, UNET ref2va, adapter pi-H3, atau LoRA TARA belum ada di pod, dan menolak `--mp` di atas 1.5 (batas aman pi-H3; di 2 MP
   adegan tangan memunculkan 3–4 tangan, uji pi-H3). **Tidak ada tahap "naik"/upscale H3 sesudahnya**: itu sumber wajah mosaik (§15).
   pi-H3 kadang membingkai lebih dekat di resep lain (3 dari 7 adegan di uji pi-H3); di klip joget uji bingkainya sama. Tetap
   cek bingkai di QA (§11).

## 11. Fase 8: QA (WAJIB sebelum pasca)

`bash alat/lembar-qa.sh mentah/melda-putih.mp4` → `cek/melda-putih-strip.jpg` + `cek/melda-putih-wajah.jpg`. Cek:
wajah sama dengan acuan (tahi lalat, bentuk), **tidak ada kotak/mosaik** di frame gerak cepat, baju sesuai listing
(kancing, aksesori), **tidak ada yang bocor dari penuntun** (hijab, baju, latar, kuku panjang, teks layar), jari wajar,
frame pertama sudah berisi tokoh, bingkai kepala sampai atas lutut seperti penuntun. Tunjukkan lembar + video ke pemilik. Lolos → warna berikutnya boleh dirantai:
`bash alat/rantai-warna.sh antrean.txt` (satu job sekali, berhenti di gagal pertama).
Gagal → ganti **satu** hal (seed ATAU satu kalimat prompt ATAU still), render ulang warna itu saja, nama berkas baru.

## 12. Fase 9: Pasca, RIFE 60 dulu, baru DLSS 2x

`python3 alat/pasca.py mentah/melda-putih.json pasca/melda-putih.mp4` (tanpa DLSS: `--tanpa-dlss`).
Dibaca langsung dari pod (tidak diunggah ulang): RIFE ×2,5 di 576×1024 per 50+1 frame → 60 fps, disambung di pod →
DLSS5 2x per 100 frame → 1152×2048, ditarik ke laptop. Hasil 60 fps **tanpa audio** (lagu dipasang di rakit).
Kalau nanti satu warna diganti, pasca ulang **warna itu saja**.
**Pod sendiri dengan RAM ≥200 GB** (`vast.py sewa --ram 200`): DLSS jangan dipotong, pakai `pasca.py ... --dlss-potong 5000`.
Terukur 30 Nov 2026 (RTX 5090, RAM 257 GB, klip 861 frame 60 fps → 2x): dipotong per 100 = 225 dtk DLSS (9 job), satu job utuh
= 130 dtk (42% lebih cepat); puncak RAM pod ±100 GB. Pod dengan RAM di bawah ±128 GB (bawaan sewa ≥40 GB) tetap dipotong.

**Opsional, ganti latar tanpa render ulang:** `python3 alat/ganti-latar-video.py pasca/x.mp4 acuan/latar-baru.png
model/rvm_mobilenetv3_fp32.torchscript pasca/x-latar.mp4` (gambar latar seukuran video, mis. 1152×2048; model RVM
diunduh dari tautan di kepala skrip). Contoh: `contoh/hasil-tamara-biru-butik-krem.mp4`.

## 13. Fase 10: Rakit

1. `mkdir -p rakit/melda && cp templat/segmen.txt templat/kartu.txt templat/teks.ass rakit/melda/`, lalu isi:
   - `segmen.txt`: satu baris per potongan `<klip> <mulai> <panjang> <kecepatan> [mulai-zoom]`. Satu warna = satu baris;
     banyak warna = ganti baju di ketukan yang sama. Zoom pelan ke kain di detik tertentu. Penuntun 0,75x → kecepatan 1.33.
     Buang awal yang penarinya belum masuk bingkai.
   - `kartu.txt`: gambar kartu akhir (grid 2×2 foto listing semua warna, buat dengan ffmpeg `xstack`) + durasi (2,5 dtk).
   - `teks.ass`: hook 0–2,6 dtk (masalah/harga yang bikin berhenti scroll), label bahan, nama/harga/terjual di kartu.
     **Teks di area dada–paha (y 1400–1760 dari 1920), tidak pernah menutupi wajah**; cek snapshot tiap teks.
     Klaim hanya dari listing.
2. `bash alat/rakit.sh rakit/melda melda-putih-v1 penuntun/bow.mp4 1.0` (lagu = audio penuntun, mulai di detik yang SAMA
   dengan mulai potongan pertama di `segmen.txt`, di contoh ini 1.0, supaya ketukan pas dengan gerak; atau tanpa
   lagu kalau akan dipasang dari library platform). Hasil `final/melda-putih-v1.mp4`, 1080×1920, 60 fps, loudnorm −16 LUFS.
   Encoder dipilih otomatis (NVIDIA → NVENC, Mac → VideoToolbox, selain itu libx264).
3. Tonton bersama pemilik: teks terbaca, tidak menutup wajah, audio tidak pecah, kartu akhir benar.

## 14. Fase 11: Serah posting dan bereskan pod

1. Folder `final/<produk>/`: `video.mp4`, `info.txt` (`templat/info.txt`), dan `caption.txt` ditulis **paling akhir**
   (`templat/caption.txt`: hook, ajakan memilih warna, tagar, "Visual dibuat dengan AI").
2. Posting: **label konten AI dinyalakan**, caption menyebut AI dan "MiniMax H3" untuk produk komersial. Satu akun
   jualan dipegang satu orang/satu sesi; jangan otomasi komentar/unggah massal.
3. **Hancurkan pod sendiri** lewat `python3 alat/vast.py hapus <id_pod> --ya` sesudah semua hasil ditarik ke laptop dan
   pemilik setuju, lalu pastikan `python3 alat/vast.py daftar` kosong (kalau alat bilang "MASIH ADA": lapor ke pemilik bahwa
   pod BELUM terhapus dan masih ditagih).

## 15. Kalau gagal (semuanya pernah terjadi di produksi)

| gejala | sebab terukur | yang dilakukan |
|---|---|---|
| wajah pecah jadi kotak-kotak/mosaik saat menoleh atau tangan lewat | render kecil (0,3 MP) lalu "naik" (upscale lanczos/UltraSharp → H3 menggambar ulang) | TARA langsung di 576×1024 satu job, tanpa naik (resep ini) |
| potongan ke-2/3 makin rusak | merantai laten 107 frame | satu job utuh 345 frame |
| riasan menebal, wajah bergeser dari acuan | upscale Regen2K | RIFE + DLSS saja |
| gerak nyaris mati / "sampah gini gerakannya" | graf reference-to-video biasa tanpa LoRA TARA + prompt "joget pelan" | `kirim-tara.py` (LoRA TARA + NativeTemporal) |
| noda blok tipis di frame gerak cepat | simpan h264 biasa | simpan crf 0 (sudah di graf) |
| ComfyUI / kontainer pod mati, antrean hilang | 566 frame satu job; video piksel 864×1536×345 dalam satu job; RIFE pada hasil DLSS | ≤345 frame, penuntun 576×1024, `pasca.py` (RIFE dulu) |
| `DITOLAK: pod belum punya minimax_h3_motion_transfer_tara…` | LoRA terhapus saat disk pod dibersihkan (terjadi dua kali) | jalankan ulang `pasang-pod.sh` (melewati yang sudah ada) |
| `DITOLAK ComfyUI (400)` / node tidak ada | node baru belum terbaca, atau ComfyUI pod terlalu lama | `PASANG-SELESAI`? restart ComfyUI; `cd /workspace/ComfyUI && git fetch origin && git checkout origin/master` kalau `MiniMaxH3SigmaShift` tidak ada |
| `DITOLAK: node belum terbaca di pod: pi-Flow Scheduler, Load LakonLab Adapter` | node ComfyUI-piFlow belum terpasang, ComfyUI belum direstart, atau ComfyUI lebih lama dari 0.45.0 | jalankan `pasang-pod.sh`, baca baris `GAGAL` (piFlow, versi ComfyUI), restart ComfyUI |
| `DITOLAK: pod belum punya pi_h3_2step_adapter.safetensors` / `minimax_h3_ref2va_pruned_int8_convrot.safetensors` | unduhan belum selesai, gagal, atau salah tempat (adapter di `models/loras`, UNET di `models/diffusion_models`) | jalankan ulang `pasang-pod.sh` (unduhan dilanjutkan, ukuran dicek per byte), restart ComfyUI |
| `GAGAL: ukuran … harus …` di log pasang | unduhan terpotong | jalankan ulang `pasang-pod.sh` |
| render galat `No module named accelerate` atau `Molmo2CausalLMOutputWithPast … unexpected keyword cache` | transformers di pod tidak cocok dengan Molmo2 (terjadi di pod uji pi-H3 dengan transformers 5.x) | `ssh pod '/venv/main/bin/python -m pip install -r /workspace/ComfyUI/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt'`, restart ComfyUI, kirim ulang |
| tangan lebih dari dua | ukuran di atas 1,5 MP (uji pi-H3: 2 MP) | `--mp` paling besar 1.5; resep ini memakai 0.9 = ukuran penuntun |
| `DITOLAK: penuntun … kelipatan 32` | ukuran bebas (mis. 848×1520) | `siapkan-penuntun.sh` (576×1024) |
| hijab/baju/latar penuntun bocor | prompt tidak menyebut kepala terbuka/baju pengganti/latar pengganti | "her head uncovered…", "The outfit of the dancer in the guide is replaced by the outfit of <Picture 1>, as requested: …", "The setting is replaced by … of <Picture 1>, as requested." |
| noda putih kecil di dinding | sisa teks layar di penuntun | crop penuntun membuang teks; atau ganti latar RVM |
| jumlah kancing salah | ciri baju diambil dari judul listing | hitung dari foto, sebut jumlahnya di prompt dan gambar acuan |
| wajah bule / India | etnis tidak ditulis, atau cuma "brown skin" | "Indonesian … Southeast Asian face … sawo matang" + acuan wajah |
| dada/badan berubah ukuran dari acuan | acuan badan tidak dilampirkan saat membuat acuan baju | lampirkan `badan.png`, tulis proporsinya |
| klip cuma 5 detik | frame penuntun dipotong pendek | 345 frame (14,4 dtk) |
| lagu dibisukan platform | lagu pihak ketiga | pasang lagu dari library platform saat unggah |
| akun ditandai "perilaku otomatis" | riset/unduh massal dengan cookie akun jualan, banyak agen membalas komentar | unduh tanpa cookie, satu akun satu sesi, jeda acak |

## 16. Simpan resep yang berhasil

Begitu satu produk jadi: tulis `RESEP.md` di proyek (penuntun + crop + detik mulai, still per warna, seed, prompt,
kecepatan rakit, teks, catatan gagal). Produk berikutnya tinggal: listing → acuan baju → still → (penuntun sama atau
baru) → TARA → QA → pasca → rakit → posting.

## 17. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke folder yang sama dengan nama `JOGET-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("JOGET-AI.md").read_text(encoding="utf-8")
for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", t, flags=re.S | re.M):
    p = pathlib.Path(jalur); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8")
    print("tulis", p)
for d in ("acuan", "penuntun", "prompt", "mentah", "pasca", "rakit", "final", "cek", "fonts", "model"):
    pathlib.Path(d).mkdir(exist_ok=True)
PY
chmod +x alat/*.sh alat/*.py
```

---

## LAMPIRAN: semua skrip dan templat

<<<BERKAS alat/pasang-pod.sh>>>
#!/bin/bash
# pasang-pod.sh: pasang semua yang dibutuhkan resep Joget AI v1.1 (TARA, mesin pi-H3 2 langkah: UNET ref2va int8 + LoRA TARA +
# adapter pi-H3 + node ComfyUI-piFlow, encoder Molmo2, node BFS) di pod GPU baru. Jalankan DI POD sebagai root:
#   scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
#   ssh pod 'tail -n 30 /root/pasang.log'        # tunggu baris PASANG-SELESAI
# Dibuat untuk template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, python di /venv/main).
# Pod lain: COMFY=/jalur/ComfyUI PY=/jalur/python bash pasang-pod.sh
# DLSS5 2x (disarankan; butuh Wine, ±10 menit tambahan): DLSS=1 bash pasang-pod.sh
# Yang diunduh: UNET ref2va 21,0 GB, adapter pi-H3 0,5 GB, Molmo2 ±9 GB, LoRA TARA, VAE. Totalnya belum diukur ulang sesudah
# ganti UNET (v1.0 dengan UNET lama: ±29 GB). Disk minimal 100 GB.
# ComfyUI inti harus versi 0.45.0 atau lebih baru (syarat ComfyUI-piFlow); skrip ini mencetak versinya.
set -u
C=${COMFY:-/workspace/ComfyUI}; PY=${PY:-/venv/main/bin/python}; M=$C/models
H=https://huggingface.co
lap() { echo "[$(date +%T)] $*"; }
GAGAL=0; gagal() { echo "GAGAL: $*"; GAGAL=1; }

# 0. matikan provisioner template vast (mengunduh model SD yang tidak dipakai dan memperlambat unduhan kita)
for p in $(ps -eo pid,args | grep "[/]provisioning.sh" | awk '{print $1}'); do kill -9 "$p"; done; rm -f /.provisioning
command -v aria2c >/dev/null || { apt-get -qq update && apt-get -qq install -y aria2 >/dev/null; }
A="aria2c -x16 -s16 -k 16M --file-allocation=none --console-log-level=warn --summary-interval=0 -c"
lap "GPU: $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader)  RAM: $(free -g | awk '/Mem/{print $2}') GB  disk: $(df -h $C | tail -1 | awk '{print $4}') bebas"

# 1. model (jalan di latar, bersamaan dengan node)
mkdir -p $M/diffusion_models $M/loras $M/vae $M/text_encoders/Molmo2-8B-Minimax-H3/projections $M/text_encoders/Molmo2-8B-Minimax-H3/quantization
(
$A -d $M/diffusion_models -o minimax_h3_ref2va_pruned_int8_convrot.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors &
$A -d $M/loras -o pi_h3_2step_adapter.safetensors \
   $H/Lakonik/pi-H3/resolve/main/pi_h3_2step_adapter/diffusion_pytorch_model.safetensors &
$A -d $M/loras -o minimax_h3_motion_transfer_tara_v1.0_ref2va.safetensors \
   $H/Alissonerdx/Minimax-H3-ComfyUI/resolve/main/loras/minimax_h3_motion_transfer_tara_v1.0_ref2va.safetensors &
$A -d $M/vae -o minimax_h3_video_vae_int8_convrot.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors &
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

# 2. custom node (BFSNodes & Molmo2 dikunci ke commit yang terbukti dengan resep ini, 23 Nov 2026)
cd $C/custom_nodes
klon() {  # klon <repo> <commit>
  local d; d=$(basename "$1")
  if [ "$(git -C "$d" rev-parse HEAD 2>/dev/null)" != "$2" ]; then
    rm -rf "$d" && git init -q "$d" && git -C "$d" fetch -q --depth 1 "https://github.com/$1" "$2" && git -C "$d" checkout -q FETCH_HEAD || gagal "node $1"
  fi
}
klon alisson-anjos/ComfyUI-BFSNodes 83199758b1027f70951820ce24265e9d23ef9aab
klon alisson-anjos/ComfyUI-Molmo2-H3 839bf51d1fd96f01a98afe87e4d6870d3f410a13
klon Kosinkadink/ComfyUI-VideoHelperSuite 4d907bee61e92c2e65af3bd6383a4e4d356126d1
# pi-H3: node ComfyUI-piFlow (Lakonik, Apache-2.0) di commit yang dipakai uji pi-H3: "Load LakonLab Adapter" dan "pi-Flow Scheduler".
# Tidak punya requirements tambahan. Butuh ComfyUI inti >= 0.45 (uji pi-H3: v0.46.0).
klon Lakonik/ComfyUI-piFlow 4355cc47944e3dbfb175d5f4be3f5af0cfdc08f1
lap "piFlow @ $(git -C ComfyUI-piFlow rev-parse --short=7 HEAD 2>/dev/null)"
CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\).*/\1/p' $C/comfyui_version.py 2>/dev/null)
if [ -z "$CV" ]; then lap "PERINGATAN: versi ComfyUI tidak terbaca ($C/comfyui_version.py); piFlow butuh >= 0.45.0"
elif [ "$(printf '%s\n0.45.0\n' "$CV" | sort -V | head -1)" != "0.45.0" ]; then
  # Terukur 26 Nov 2026: template ComfyUI resmi vast.ai berisi ComfyUI 0.11.1 dengan HEAD terlepas, jadi "git pull" tidak jalan.
  lap "ComfyUI $CV terlalu lama untuk piFlow (>= 0.45.0): dinaikkan ke versi terbaru"
  (cd $C && git fetch -q origin && git checkout -q origin/master && $PY -m pip install -q --root-user-action=ignore -r requirements.txt) \
    || gagal "menaikkan ComfyUI (cd $C && git fetch origin && git checkout origin/master)"
  CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\).*/\1/p' $C/comfyui_version.py 2>/dev/null)
  lap "ComfyUI sekarang $CV. WAJIB restart ComfyUI sesudah skrip ini selesai"
else lap "ComfyUI $CV (piFlow butuh >= 0.45.0)"; fi
# pip dikunci supaya torch/numpy/opencv bawaan pod tidak bergeser
$PY -m pip freeze | grep -iE "^(torch|torchvision|torchaudio|numpy|opencv-python|opencv-python-headless|pillow|scipy)==" > /tmp/kunci.txt
$PY -m pip install -q --root-user-action=ignore -c /tmp/kunci.txt -r ComfyUI-VideoHelperSuite/requirements.txt || gagal "pip VHS"
$PY -m pip install -q --root-user-action=ignore -c /tmp/kunci.txt librosa "scenedetect>=0.6" safetensors || gagal "pip BFSNodes"
# Molmo2: molmo_utils dipasang tanpa dependensi di sini; transformers 4.57.1 + accelerate menyusul lewat requirements-molmo.txt.
$PY -m pip install -q --root-user-action=ignore --no-deps molmo_utils || gagal "molmo_utils"
# TERUKUR 26 Nov 2026 (pod vast baru, ComfyUI 0.46, transformers 5.0): tanpa baris berikut render pertama gagal
# "No module named 'accelerate'". Dengan requirements-molmo.txt (transformers 4.57.1 + accelerate) semua resep jalan.
$PY -m pip install -q --root-user-action=ignore -r $C/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt || gagal "pip requirements-molmo"
lap "versi: $($PY -c 'import transformers; print("transformers", transformers.__version__)' 2>&1 | tail -1)  accelerate: $($PY -c 'import accelerate; print(accelerate.__version__)' 2>/dev/null || echo 'tidak ada')"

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

# 3. DLSS5 2x (DLSS=1)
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
         loras/minimax_h3_motion_transfer_tara_v1.0_ref2va.safetensors \
         vae/minimax_h3_video_vae_int8_convrot.safetensors text_encoders/Molmo2-8B-Minimax-H3/molmo2_8b_int8_convrot.safetensors \
         text_encoders/Molmo2-8B-Minimax-H3/projections/molmo2-8b-h3-tap24-phaseb-pilot.safetensors; do
  if [ ! -s "$M/$f" ]; then gagal "tidak ada: $f"
  elif [ "$(head -c 9 "$M/$f" | tail -c 1)" != "{" ]; then gagal "rusak (halaman error, bukan safetensors): $f"
  else lap "ada  $(du -h "$M/$f" | cut -f1)  $f"; fi
done
# ukuran persis (byte) dua berkas pi-H3, sama dengan yang dipakai di uji pi-H3
ukuran() { s=$(stat -c %s "$M/$1" 2>/dev/null || echo 0); [ "$s" = "$2" ] && lap "ukuran OK $s  $1" || gagal "ukuran $1: $s byte, harus $2 (unduh ulang)"; }
ukuran diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 20970379616
ukuran loras/pi_h3_2step_adapter.safetensors 503383808

# 5. muat ulang ComfyUI supaya node baru terbaca (aman: pod ini milikmu sendiri, antrean masih kosong)
supervisorctl restart comfyui >/dev/null 2>&1 || lap "restart ComfyUI manual (bukan template vast?)"
sleep 45
WAJIB="MolmoH3EncoderLoader MolmoH3ReferenceToVideo MiniMaxH3SigmaShift ModelAttentionBackend BFSH3PrepareNativeVideo BFSMiniMaxH3NativeTemporal LTXVSeparateAVLatent VHS_LoadVideoFFmpeg VHS_VideoCombine RIFE_VFI pi-Flow_Scheduler Load_LakonLab_Adapter"
[ "${DLSS:-0}" = "1" ] && WAJIB="$WAJIB RH_DLSS5Enhance"
KURANG=$(curl -s localhost:18188/object_info 2>/dev/null | WAJIB="$WAJIB" $PY -c "import json,os,sys; d=json.load(sys.stdin); \
  print(' '.join(k for k in os.environ['WAJIB'].split() if k.replace('_', ' ') not in d and k not in d) or 'TIDAK-ADA')" 2>/dev/null)
case "$KURANG" in
  TIDAK-ADA) lap "semua node resep terbaca" ;;
  "")        lap "node belum bisa dicek dari dalam pod (port internal 18188?); cek dari laptop: kirim-tara.py menolak kalau ada yang kurang" ;;
  *)         gagal "node belum terbaca: $KURANG  (MiniMaxH3SigmaShift/LTXVSeparateAVLatent hilang = ComfyUI pod terlalu lama: cd $C && git fetch origin && git checkout origin/master, lalu restart)" ;;
esac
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

<<<BERKAS alat/kirim-tara.py>>>
#!/usr/bin/env python3
"""kirim-tara.py: render SATU klip joget try-on: gerak dari video penuntun dipindah ke tokohmu (MiniMax H3 + LoRA TARA).

Resep Joget AI v1.1 (Paket Komplit AI, Nov 2026). Mesin: pi-H3 2 langkah.
  UNET minimax_h3_ref2va_pruned_int8_convrot -> LoRA motion_transfer_tara_v1.0 1.0 -> adapter pi_h3_2step_adapter 1.0
  -> pytorch attention -> SigmaShift 12/3 -> BFSMiniMaxH3NativeTemporal (2.0 / 0.2 / 0.25 / 6.0, flash partitions, struktur 1.0)
  -> CFGGuider cfg 1 + pi-Flow Scheduler 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6), euler -> decode tiled
  -> simpan LOSSLESS (crf 0) dengan audio penuntun.
  Terukur di uji sesi pi-H3 (vast RTX 5090, 26 Nov 2026, seed, penuntun, acuan sama): 345 frame 576x1024 972,4 dtk
  (graf lama 8 langkah) -> 242,7 dtk; gerak TARA sama frame demi frame dengan graf lama di 4 titik yang dicek.
  Penuntun: 576x1024, 24 fps, 345 frame (alat/siapkan-penuntun.sh). --mp 0.9 = keluaran sebesar penuntun.
  Satu job utuh, TANPA tahap "naik" (naik = wajah mosaik, terukur).

Pakai:
  python3 alat/kirim-tara.py --guide penuntun/joget.mp4 --prompt prompt/melda-putih.txt \
      --ref acuan/still-melda-putih.png --ref acuan/wajah.png --keluar mentah/melda-putih.mp4 [--seed 42]

--ref pertama = <Picture 1> (tokoh berbaju di latar tujuan), --ref kedua = <Picture 2> (wajah dekat).
Hasil: <keluar>.mp4 (24 fps, lossless, besar) + <keluar>.json (letak berkas di pod untuk pasca.py).
--kering graf.json = tulis graf API ComfyUI tanpa mengirim apa pun (untuk diperiksa atau dibuka di ComfyUI).
"""
import argparse, hashlib, json, pathlib, re, subprocess, sys, time, urllib.error, urllib.request, uuid

# pi-H3 2 langkah: adapter Lakonik/pi-H3 + node ComfyUI-piFlow ("Load LakonLab Adapter", "pi-Flow Scheduler").
UNET = "minimax_h3_ref2va_pruned_int8_convrot.safetensors"
ADAPTER = "pi_h3_2step_adapter.safetensors"
TARA = "minimax_h3_motion_transfer_tara_v1.0_ref2va.safetensors"
VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
WAJIB_MODEL = {
    "UNETLoader": ("unet_name", [UNET]),
    "LoraLoaderModelOnly": ("lora_name", [TARA]),
    "Load LakonLab Adapter": ("adapter_name", [ADAPTER]),
    "VAELoader": ("vae_name", [VAE]),
}
NODE = ("MolmoH3EncoderLoader", "MolmoH3ReferenceToVideo", "MiniMaxH3SigmaShift", "ModelAttentionBackend",
        "BFSH3PrepareNativeVideo", "BFSMiniMaxH3NativeTemporal", "LTXVSeparateAVLatent", "VHS_LoadVideoFFmpeg", "VHS_VideoCombine",
        "pi-Flow Scheduler", "Load LakonLab Adapter")
PASANG = "Jalankan alat/pasang-pod.sh di pod (§9), tunggu PASANG-SELESAI, lalu restart ComfyUI"
BAGIAN = ("subject_definitions:", "summary:", "retention_analysis:", "detailed_description:",
          "overall_soundscape:", "non_diegetic_music:")
NEGATIF = re.compile(r"\b(no|not|never|nothing|nobody|none|neither|nor|nowhere|no-one|without|avoid|cannot|\w+n['’]t)\b", re.I)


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
    kurang = [n for n in NODE if n not in info]
    if kurang:
        sys.exit(f"DITOLAK: node belum terbaca di pod: {', '.join(kurang)}. "
                 f"(pi-Flow Scheduler dan Load LakonLab Adapter = node ComfyUI-piFlow; BFS... = ComfyUI-BFSNodes.) {PASANG}")
    for node, (kolom, berkas) in WAJIB_MODEL.items():
        ada = pilihan(info, node, kolom)
        if ada is None:
            print(f"PERINGATAN: daftar {kolom} di {node} tidak terbaca dari /object_info; berkas {', '.join(berkas)} "
                  "tidak bisa dicek di depan (kalau tidak ada, ComfyUI menolak dengan 400)", flush=True)
            continue
        for b in berkas:
            if b not in ada:
                sys.exit(f"DITOLAK: pod belum punya {b} (kolom {kolom} di {node}). {PASANG}")


def unggah(url, p):
    # nama = sidik isi (md5): berkas baru dengan nama lama tidak akan memakai isi lama yang masih ada di pod
    sidik = hashlib.md5(p.read_bytes()).hexdigest()[:12]
    nama = f"joget-{sidik}{p.suffix.lower()}"
    b = uuid.uuid4().hex
    badan = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{nama}\"\r\n"
             f"Content-Type: application/octet-stream\r\n\r\n").encode() + p.read_bytes() + \
            f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    r = urllib.request.urlopen(urllib.request.Request(url + "/upload/image", data=badan,
                               headers={"Content-Type": f"multipart/form-data; boundary={b}"}), timeout=900)
    return json.loads(r.read())["name"]


def probe(p, kolom):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                           f"stream={kolom}", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout.strip()


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--guide", required=True, help="video penuntun 576x1024, 24 fps (alat/siapkan-penuntun.sh)")
    a.add_argument("--prompt", required=True)
    a.add_argument("--ref", action="append", required=True, help="Picture 1 = tokoh berbaju di latar, Picture 2 = wajah")
    a.add_argument("--keluar", required=True)
    a.add_argument("--frame", type=int, default=345, help="panjang klip dalam frame 24 fps; harus 17k+5 (345 = 14,4 dtk)")
    a.add_argument("--mp", type=float, default=0.9,
                   help="batas megapiksel; 0.9 = ukuran penuntun 576x1024 dipakai utuh; paling besar 1.5 (batas aman pi-H3)")
    a.add_argument("--seed", type=int, default=42)
    a.add_argument("--url", default="http://127.0.0.1:8188")
    a.add_argument("--kering", default="", help="tulis graf ke berkas ini tanpa mengirim")
    o = a.parse_args()
    url = o.url.rstrip("/")

    # --- gerbang: semua dicek SEBELUM GPU dipakai ---
    if not 0.1 <= o.mp <= 1.5:
        sys.exit(f"DITOLAK: --mp {o.mp}; pi-H3 aman sampai 1.5 MP (di 2 MP muncul tangan ganda, terukur di uji pi-H3)")
    teks = pathlib.Path(o.prompt).read_text().strip()
    if not teks.startswith("motion_transfer:"):
        sys.exit("DITOLAK: baris pertama prompt harus 'motion_transfer:' (pemicu tugas LoRA TARA)")
    for s in BAGIAN:
        if s not in teks:
            sys.exit(f"DITOLAK: prompt wajib punya bagian {s}")
    neg = sorted({m.group(0).lower() for m in NEGATIF.finditer(teks)})
    if neg:
        sys.exit(f"DITOLAK: prompt memuat kata negatif {neg}. Tulis semuanya dalam bentuk positif "
                 "(kata negatif justru memanggil benda yang disebut)")
    if len(o.ref) != 2:
        sys.exit("DITOLAK: --ref tepat dua: Picture 1 = tokoh berbaju di latar, Picture 2 = wajah dekat")
    for i in (1, 2):
        if f"<Picture {i}>" not in teks:
            sys.exit(f"DITOLAK: prompt tidak menyebut <Picture {i}>")
    for p in o.ref + [o.guide]:
        if not pathlib.Path(p).is_file():
            sys.exit(f"DITOLAK: berkas tidak ada: {p}")
    if (o.frame - 5) % 17:
        sys.exit(f"DITOLAK: --frame {o.frame} bukan 17k+5 (contoh 243, 311, 345)")
    if o.frame > 345:
        sys.exit("DITOLAK: lebih dari 345 frame di 576x1024 belum pernah lolos (566 frame terbukti menjatuhkan pod 40 GB RAM)")
    w, h, n_guide = probe(o.guide, "width,height,nb_read_packets").split(",")
    w, h, n_guide = int(w), int(h), int(n_guide)
    if w % 32 or h % 32:
        sys.exit(f"DITOLAK: penuntun {w}x{h}; lebar dan tinggi harus kelipatan 32 (pakai alat/siapkan-penuntun.sh)")
    if n_guide < o.frame:
        sys.exit(f"DITOLAK: penuntun cuma {n_guide} frame, kurang dari --frame {o.frame}")
    if w * h / 1e6 > o.mp + 1e-6:
        print(f"PERINGATAN: penuntun {w}x{h} lebih besar dari --mp {o.mp}; keluaran diperkecil", flush=True)

    sumber = ["1", 0]
    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET, "weight_dtype": "default"}},
        "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": sumber, "lora_name": TARA, "strength_model": 1.0}},
        # adapter pi-H3 SESUDAH LoRA TARA (4 -> 80 -> 5), seperti graf yang diuji di GPU 26 Nov 2026
        "80": {"class_type": "Load LakonLab Adapter", "inputs": {"model": ["4", 0], "adapter_name": ADAPTER, "adapter_strength": 1.0}},
        "5": {"class_type": "ModelAttentionBackend", "inputs": {"model": ["80", 0], "attention": "pytorch attention"}},
        "6": {"class_type": "MiniMaxH3SigmaShift", "inputs": {"model": ["5", 0], "shift_video": 12.0, "shift_audio": 3.0}},
        "7": {"class_type": "MolmoH3EncoderLoader", "inputs": {}},
        "8": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "9": {"class_type": "VHS_LoadVideoFFmpeg", "inputs": {"video": "<penuntun>", "force_rate": 24.0, "custom_width": 0, "custom_height": 0,
                                                             "frame_load_cap": o.frame, "start_time": 0, "format": "None"}},
        "10": {"class_type": "BFSH3PrepareNativeVideo", "inputs": {"images": ["9", 0], "source_fps": 24.0, "output_scale": 1.0, "max_megapixels": o.mp,
               "reference_scale": 1.0, "max_frames": o.frame, "frame_rounding": "pad last frame", "analysis_frames": 8,
               "request": "motion_transfer: Transfer the performance from the guide to the subject in <Picture 1>."}},
        "13": {"class_type": "MolmoH3ReferenceToVideo", "inputs": {"clip": ["7", 0], "vae": ["8", 0], "prompt": teks, "width": ["10", 2],
               "height": ["10", 3], "length": ["10", 4], "ref_image_size": "match", "ref_videos.ref_video_1": ["10", 0]}},
        "14": {"class_type": "BFSMiniMaxH3NativeTemporal", "inputs": {"model": ["6", 0], "motion_video_index": 1, "strength": 2.0, "window_seconds": 0.2,
               "falloff_seconds": 0.25, "max_penalty": 6.0, "attention_backend": "flash partitions (no compile)", "structure_guidance": 1.0,
               "structure_sigma_min": 0.0}},
        "15": {"class_type": "CFGGuider", "inputs": {"model": ["14", 0], "positive": ["13", 0], "negative": ["13", 0], "cfg": 1.0}},
        "16": {"class_type": "RandomNoise", "inputs": {"noise_seed": o.seed}},
        "17": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "18": {"class_type": "pi-Flow Scheduler", "inputs": {"model": ["14", 0], "steps": 2, "min_raw_t": 0.0,
                                                             "max_raw_t": 0.93, "final_step_size_scale": 0.6}},
        "19": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["16", 0], "guider": ["15", 0], "sampler": ["17", 0],
                                                                 "sigmas": ["18", 0], "latent_image": ["13", 1]}},
        "20": {"class_type": "LTXVSeparateAVLatent", "inputs": {"av_latent": ["19", 0]}},
        "21": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["20", 0], "vae": ["8", 0], "tile_size": 512, "overlap": 64,
                                                          "temporal_size": 64, "temporal_overlap": 8}},
        "22": {"class_type": "ImageFromBatch", "inputs": {"image": ["21", 0], "batch_index": 0, "length": ["10", 8]}},
        # crf 0: h264 biasa meninggalkan noda blok tipis di frame gerak cepat (terukur)
        "24": {"class_type": "VHS_VideoCombine", "inputs": {"images": ["22", 0], "audio": ["9", 2], "frame_rate": 24, "loop_count": 0,
               "filename_prefix": f"joget/{pathlib.Path(o.keluar).stem}-{uuid.uuid4().hex[:4]}", "format": "video/h264-mp4",
               "pix_fmt": "yuv420p", "crf": 0, "save_metadata": False, "trim_to_audio": False, "pingpong": False, "save_output": True}},
        "ref1": {"class_type": "LoadImage", "inputs": {"image": "<picture-1>"}},
        "ref2": {"class_type": "LoadImage", "inputs": {"image": "<picture-2>"}},
    }
    g["13"]["inputs"]["ref_images.ref_image_1"] = ["ref1", 0]
    g["13"]["inputs"]["ref_images.ref_image_2"] = ["ref2", 0]
    if o.kering:
        pathlib.Path(o.kering).write_text(json.dumps(g, indent=1, ensure_ascii=False))
        sys.exit(f"KERING: graf ditulis ke {o.kering}, tidak dikirim")

    info = api(url, "/object_info")
    cek_pod(info)

    g["9"]["inputs"]["video"] = unggah(url, pathlib.Path(o.guide))
    g["ref1"]["inputs"]["image"] = unggah(url, pathlib.Path(o.ref[0]))
    g["ref2"]["inputs"]["image"] = unggah(url, pathlib.Path(o.ref[1]))
    pid = api(url, "/prompt", {"prompt": g, "client_id": "joget-" + uuid.uuid4().hex[:8]}).get("prompt_id")
    if not pid:
        sys.exit("DITOLAK: ComfyUI tidak memberi prompt_id")
    print(f"kirim {pid}  {o.frame} frame ({o.frame/24:.2f} dtk)  seed {o.seed}", flush=True)

    t0 = time.time()
    while True:
        time.sleep(10)
        if time.time() - t0 > 3600:
            sys.exit(f"GAGAL: job {pid} belum selesai dalam 1 jam (ComfyUI mati? cek log pod)")
        try:
            hh = api(url, f"/history/{pid}", timeout=30).get(pid)
        except SystemExit:
            continue
        if not hh:
            continue
        st = hh.get("status", {})
        if st.get("status_str") == "error":
            e = next((m[1] for m in st.get("messages", []) if m[0] == "execution_error"), {})
            sys.exit(f"GAGAL {e.get('node_type')}: {str(e.get('exception_message'))[:1500]}")
        if not st.get("completed"):
            continue
        hasil = [x for x in hh.get("outputs", {}).get("24", {}).get("gifs", []) if x["filename"].endswith(".mp4")]
        if not hasil:
            sys.exit("GAGAL: job selesai tanpa berkas video (cek log pod)")
        f = hasil[-1]
        data = api(url, f"/view?filename={f['filename']}&subfolder={f['subfolder']}&type=output", timeout=900, mentah=True)
        k = pathlib.Path(o.keluar); k.parent.mkdir(parents=True, exist_ok=True); k.write_bytes(data)
        n = int(probe(k, "nb_read_packets"))
        if n != o.frame:
            sys.exit(f"GAGAL: unduhan {n} frame, seharusnya {o.frame}. Unduh ulang dari pod: output/{f['subfolder']}/{f['filename']}")
        ms = {m[0]: m[1].get("timestamp", 0) for m in st.get("messages", [])}
        dtk = (ms.get("execution_success", 0) - ms.get("execution_start", 0)) / 1000
        k.with_suffix(".json").write_text(json.dumps({
            "prompt_id": pid, "seed": o.seed, "frame_n": n, "ref": o.ref, "guide": o.guide, "prompt": o.prompt,
            "di_pod": f"output/{f['subfolder']}/{f['filename']}".replace("//", "/"), "detik_gpu": dtk}, indent=1))
        print(f"JADI {k}  {n} frame, {dtk:.0f} dtk GPU, {len(data)/1e6:.1f} MB")
        return


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/siapkan-penuntun.sh>>>
#!/bin/bash
# siapkan-penuntun.sh: ubah video joget sumber jadi penuntun TARA: 576x1024, 24 fps, tepat 345 frame (14,4 dtk), audio ikut.
#   1) tanpa crop  : alat/siapkan-penuntun.sh sumber.mp4 penuntun/joget.mp4
#                    -> membuat cek/grid-<nama>.jpg (3 frame bergaris 10x10) untuk menentukan crop, lalu berhenti.
#   2) dengan crop : alat/siapkan-penuntun.sh sumber.mp4 penuntun/joget.mp4 562:1000:320:450 [mulai-dtk]
#                    crop = lebar:tinggi:x:y di ukuran ASLI sumber, rasio 9:16, penari kepala sampai lutut,
#                    teks/stiker di layar sebisa mungkin terbuang.
set -e
S=$1; K=$2; CROP=${3:-}; MULAI=${4:-0}
[ -f "$S" ] || { echo "sumber tidak ada: $S"; exit 1; }
if [ -z "$CROP" ]; then
  mkdir -p cek; N=cek/grid-$(basename "${K%.*}").jpg; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$S")
  T=$(mktemp -d); i=0
  for t in $(awk -v d="$d" 'BEGIN{print d*0.2, d*0.5, d*0.8}'); do
    ffmpeg -v error -y -ss "$t" -i "$S" -frames:v 1 -vf "drawgrid=w=iw/10:h=ih/10:t=2:c=red@0.7,scale=360:-2" "$T/$i.jpg" < /dev/null; i=$((i+1))
  done
  ffmpeg -v error -y -i "$T/0.jpg" -i "$T/1.jpg" -i "$T/2.jpg" -filter_complex hstack=3 "$N"; rm -rf "$T"
  echo "ukuran sumber: $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$S")  durasi ${d} dtk"
  echo "lihat $N (garis merah = tiap 10% lebar/tinggi), tentukan crop 9:16, lalu jalankan lagi dengan crop"; exit 0
fi
IFS=: read -r cw ch cx cy <<< "$CROP"
awk -v w="$cw" -v h="$ch" 'BEGIN{r=w/h; if (r<0.54||r>0.585) {print "crop " w ":" h " bukan 9:16 (rasio " r ")"; exit 1}}'
mkdir -p "$(dirname "$K")"
ffmpeg -v error -y -ss "$MULAI" -i "$S" -vf "crop=$CROP,scale=576:1024:flags=lanczos,fps=24" -frames:v 345 \
  -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 160k -map_metadata -1 "$K" < /dev/null
n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$K")
if [ "$n" != 345 ]; then
  echo "GAGAL: penuntun cuma $n frame (sumber kurang panjang sesudah detik $MULAI)."
  echo "  Pakai sumber lebih panjang, mulai lebih awal, atau perlambat sedikit: tambah setpts=PTS*1.04 di filter dan atempo=0.9615 di audio,"
  echo "  lalu saat rakit percepat lagi 1.04x (kolom kecepatan di segmen.txt)."; exit 1
fi
echo "JADI $K  576x1024 24 fps 345 frame"
<<<AKHIR>>>

<<<BERKAS alat/lembar-qa.sh>>>
#!/bin/bash
# lembar-qa.sh: lembar periksa klip: strip 8 frame + 4 potongan wajah (bagian atas tengah, tempat kepala di framing kepala-lutut).
#   alat/lembar-qa.sh mentah/melda-putih.mp4      -> cek/melda-putih-strip.jpg, cek/melda-putih-wajah.jpg
# Yang dicek: wajah sama dengan acuan (tahi lalat, bentuk), tidak ada kotak/mosaik, baju sesuai listing (kancing, aksesori),
# tidak ada baju/hijab/latar/kuku penuntun yang bocor, tangan wajar, frame pertama sudah berisi tokoh.
set -e
V=$1; B=$(basename "${V%.*}"); mkdir -p cek; T=$(mktemp -d)
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$V")
i=0; for f in $(awk -v d="$d" 'BEGIN{for(k=0;k<8;k++) printf "%.2f ", 0.3+k*(d-0.6)/7}'); do
  ffmpeg -v error -y -ss "$f" -i "$V" -frames:v 1 -vf scale=-2:420 "$T/s$i.jpg" < /dev/null; i=$((i+1)); done
ffmpeg -v error -y $(for j in 0 1 2 3 4 5 6 7; do echo -i $T/s$j.jpg; done) -filter_complex hstack=8 "cek/$B-strip.jpg"
i=0; for k in $(awk -v n="$n" 'BEGIN{printf "%d %d %d %d", n*0.17, n*0.41, n*0.64, n*0.87}'); do
  ffmpeg -v error -y -i "$V" -vf "select=eq(n\,$k),crop=iw*0.5:ih*0.3125:iw*0.25:ih*0.02,scale=432:-2" -frames:v 1 "$T/w$i.jpg" < /dev/null; i=$((i+1)); done
ffmpeg -v error -y -i $T/w0.jpg -i $T/w1.jpg -i $T/w2.jpg -i $T/w3.jpg -filter_complex hstack=4 "cek/$B-wajah.jpg"; rm -rf "$T"
echo "JADI cek/$B-strip.jpg cek/$B-wajah.jpg"
<<<AKHIR>>>

<<<BERKAS alat/rantai-warna.sh>>>
#!/bin/bash
# rantai-warna.sh: render beberapa warna berurutan, SATU job sekali, BERHENTI di gagal pertama.
# Jalankan hanya sesudah satu warna sudah dirender dan lolos QA (lembar-qa.sh) dan pemilik setuju.
#   alat/rantai-warna.sh antrean.txt
# antrean.txt, satu baris per warna (# = komentar):
#   <nama-keluar> <prompt.txt> <still-picture1.png> <wajah-picture2.png> <penuntun.mp4>
#   melda-hitam  prompt/melda-hitam.txt  acuan/still-melda-hitam.png  acuan/wajah.png  penuntun/joget.mp4
set -u
while read -r nama pr still wajah pen; do
  [ -z "${nama:-}" ] && continue; case $nama in \#*) continue;; esac
  [ -s "mentah/$nama.mp4" ] && { echo "lewat $nama (sudah ada)"; continue; }
  echo "kirim $nama $(date +%T)"
  python3 alat/kirim-tara.py --guide "$pen" --prompt "$pr" --ref "$still" --ref "$wajah" --keluar "mentah/$nama.mp4" \
    < /dev/null > "mentah/$nama.log" 2>&1
  grep -q "^JADI" "mentah/$nama.log" || { echo "GAGAL $nama: $(tail -2 "mentah/$nama.log" | tr '\n' ' ')"; echo SELESAI-GAGAL; exit 1; }
  bash alat/lembar-qa.sh "mentah/$nama.mp4" > /dev/null
  echo "jadi $nama $(date +%T)  (cek/$nama-strip.jpg)"
done < "$1"
echo SELESAI
<<<AKHIR>>>

<<<BERKAS alat/pasca.py>>>
#!/usr/bin/env python3
"""pasca.py: haluskan klip TARA mentah jadi 60 fps (RIFE), lalu tajamkan 2x (DLSS5), semuanya DI POD.

Urutan wajib: RIFE dulu di resolusi asli, BARU DLSS. Kebalikannya (DLSS dulu lalu RIFE di 2x) menghabiskan RAM pod.
Dipotong kecil supaya RAM tidak meledak: RIFE per 50+1 frame, DLSS per 100 frame, satu job sekali.
Klip mentah dibaca langsung dari folder output pod (tidak diunggah ulang).

  python3 pasca.py mentah/shot-a.json pasca/shot-a.mp4 [--ssh pod] [--url http://127.0.0.1:8188] [--tanpa-dlss]

mentah/shot-a.json = berkas pendamping yang ditulis kirim-tara.py (berisi letak klip di pod).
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
TAG = "pasca-" + uuid.uuid4().hex[:6]; ANT = f"{C}/output/joget"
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
         "6": simpan(f"joget/{TAG}-r{i:02d}", ["3", 0])}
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
         "6": simpan(f"joget/{TAG}-d{i:02d}", ["7", 0])}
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

<<<BERKAS alat/ganti-latar-video.py>>>
#!/usr/bin/env python3
"""ganti-latar-video.py: ganti latar klip dengan foto diam, memakai Robust Video Matting (RVM), tanpa render ulang di pod.

  python3 alat/ganti-latar-video.py pasca/klip.mp4 acuan/latar-baru.png model/rvm_mobilenetv3_fp32.torchscript pasca/klip-latar.mp4

Gambar latar harus berukuran PERSIS sama dengan videonya (mis. 1152x2048). Butuh: pip install torch av numpy pillow.
Paling cepat dengan GPU NVIDIA (cuda); Mac Apple Silicon memakai mps; tanpa keduanya jalan di CPU (lambat).
Model RVM (GPL-3.0): https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.torchscript
"""

import argparse
from pathlib import Path
import subprocess
import sys

import av
import numpy as np
from PIL import Image
import torch

# encoder: NVENC kalau ada GPU NVIDIA, VideoToolbox di Mac, selain itu libx264
ENKODER = (["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "15"] if subprocess.run(
    ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "nullsrc=s=256x256", "-frames:v", "1", "-c:v", "h264_nvenc", "-f", "null", "-"],
    capture_output=True).returncode == 0 else ["-c:v", "h264_videotoolbox", "-b:v", "20M"] if sys.platform == "darwin"
    else ["-c:v", "libx264", "-preset", "medium", "-crf", "15"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("latar", type=Path)
    parser.add_argument("model", type=Path)
    parser.add_argument("keluar", type=Path)
    args = parser.parse_args()

    if args.keluar.exists():
        parser.error(f"Keluaran sudah ada: {args.keluar}")
    sementara = args.keluar.with_name(f"{args.keluar.stem}-proses.mp4")
    if sementara.exists():
        parser.error(f"Berkas proses sudah ada: {sementara}")

    alat = "cuda" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
    print("perangkat:", alat, flush=True)
    model = torch.jit.load(str(args.model), map_location=alat).eval()
    with Image.open(args.latar) as image:
        latar = np.array(image.convert("RGB"))
    latar_tensor = torch.from_numpy(latar).to(alat).permute(2, 0, 1).unsqueeze(0).float().div_(255)

    with av.open(str(args.video)) as sumber:
        trek = sumber.streams.video[0]
        trek.codec_context.thread_count = 2
        lebar, tinggi = trek.width, trek.height
        if latar.shape[:2] != (tinggi, lebar):
            parser.error("Ukuran gambar latar harus sama dengan ukuran video")
        rasio_model = min(512 / max(lebar, tinggi), 1.0)
        fps = trek.average_rate
        if not fps:
            parser.error("Frame rate video tidak terbaca")

        perintah = [
            "ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-video_size", f"{lebar}x{tinggi}", "-framerate", str(fps), "-i", "pipe:0",
            "-an", *ENKODER,
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-movflags", "+faststart", str(sementara),
        ]
        status_model = [None] * 4
        jumlah = 0
        with subprocess.Popen(perintah, stdin=subprocess.PIPE) as encoder, torch.inference_mode():
            for jumlah, frame in enumerate(sumber.decode(trek), start=1):
                rgb = frame.to_ndarray(format="rgb24")
                asli = torch.from_numpy(rgb).to(alat).permute(2, 0, 1).unsqueeze(0).float().div_(255)
                warna_tepi, alfa, *status_model = model(asli, *status_model, rasio_model)
                # Preserve the original pixels inside Mira and use the matting model's colour at the edges.
                inti = ((alfa - 0.88) / 0.10).clamp(0, 1)
                orang = torch.lerp(warna_tepi, asli, inti)
                alfa = ((alfa - 0.02) / 0.96).clamp(0, 1)
                hasil = torch.lerp(latar_tensor, orang, alfa)
                hasil = hasil[0].permute(1, 2, 0).mul(255).round().clamp(0, 255).byte().contiguous().cpu()
                encoder.stdin.write(hasil.numpy().tobytes())
                if jumlah % 120 == 0:
                    print(f"{jumlah} frame selesai", flush=True)
            encoder.stdin.close()
            if encoder.wait() or not jumlah:
                raise SystemExit("Komposit video gagal")

    sementara.rename(args.keluar)
    print(f"JADI {args.keluar} {jumlah} frame", flush=True)


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/enkoder.sh>>>
#!/bin/bash
# enkoder.sh: dipanggil rakit.sh: pilih encoder H.264 tercepat yang ADA di mesin ini (bisa dipaksa: ENC=libx264).
#   NVIDIA -> h264_nvenc · Mac -> h264_videotoolbox · selain itu -> libx264 (CPU, paling lambat tapi selalu ada)
uji() { ffmpeg -v error -f lavfi -i nullsrc=s=256x256 -frames:v 1 -c:v "$1" -f null - >/dev/null 2>&1; }
if [ -z "${ENC:-}" ]; then
  if uji h264_nvenc; then ENC=h264_nvenc; elif [ "$(uname)" = Darwin ] && uji h264_videotoolbox; then ENC=h264_videotoolbox; else ENC=libx264; fi
fi
case $ENC in
  h264_nvenc)        ANTARA=(-c:v h264_nvenc -preset p6 -rc vbr -cq 17 -b:v 12M); AKHIR=(-c:v h264_nvenc -preset p6 -rc vbr -b:v 9M -maxrate 12M -bufsize 18M) ;;
  h264_videotoolbox) ANTARA=(-c:v h264_videotoolbox -b:v 16M);                    AKHIR=(-c:v h264_videotoolbox -b:v 9M -maxrate 12M -bufsize 18M) ;;
  *)                 ANTARA=(-c:v libx264 -preset medium -crf 15);                AKHIR=(-c:v libx264 -preset medium -crf 19 -maxrate 12M -bufsize 18M) ;;
esac
echo "encoder: $ENC" >&2
<<<AKHIR>>>

<<<BERKAS alat/rakit.sh>>>
#!/bin/bash
# rakit.sh: rakit video posting 1080x1920 60 fps: potongan klip (+ zoom pelan ke kain), kartu akhir, teks overlay, lagu.
# Jalankan dari folder proyek:
#   alat/rakit.sh rakit/melda melda-putih-v1 [lagu.mp4 mulai-lagu-dtk]
# rakit/melda/ berisi (salin dari templat/ lalu isi):
#   segmen.txt : <klip> <mulai-dtk> <panjang-dtk-sumber> <kecepatan> [mulai-zoom-dtk di dalam segmen]
#                klip = path dari folder proyek (mis. pasca/melda-putih.mp4). kecepatan 1.0 = asli; 1.33 = percepat penuntun 0,75x.
#   kartu.txt  : baris 1 = gambar kartu akhir (mis. grid foto listing) ATAU kata "akhir" (= frame terakhir diburamkan); baris 2 = detik
#   teks.ass   : teks overlay dengan jam tayang FINAL (hook, label bahan, nama/harga di kartu). Font di folder fonts/.
# Lagu: biasanya video penuntun itu sendiri (audio aslinya) + detik mulai; tanpa lagu = senyap. Lagu di-fade 0,7 dtk dan loudnorm -16 LUFS.
# Hasil: final/<nama>.mp4 (tidak pernah menimpa berkas yang sudah ada).
set -e
D=${1%/}; N=$2; LAGU=${3:-}; MULAI_LAGU=${4:-0}
[ -f "$D/segmen.txt" ] && [ -f "$D/kartu.txt" ] && [ -f "$D/teks.ass" ] || { echo "$D harus berisi segmen.txt, kartu.txt, teks.ass"; exit 1; }
[ -e "final/$N.mp4" ] && { echo "final/$N.mp4 sudah ada; pakai nama baru (v2, v3, ...)"; exit 1; }
source "$(dirname "$0")/enkoder.sh"
K=$D/kerja; mkdir -p "$K" final; : > "$K/daftar.txt"
i=0
while read -r klip mulai pjg cepat zoom; do
  [ -z "$klip" ] && continue; case $klip in \#*) continue;; esac
  [ -f "$klip" ] || { echo "klip tidak ada: $klip"; exit 1; }
  filter="setpts=PTS/$cepat,fps=60,scale=1080:1935:flags=lanczos,crop=1080:1920"
  [ -n "$zoom" ] && filter+=",zoompan=z='1+0.14*min(1,max(0,(on/60-$zoom)/1.7))':x='iw/2-iw/zoom/2':y='ih*0.60-ih*0.60/zoom':d=1:s=1080x1920:fps=60"
  ffmpeg -v error -y -ss "$mulai" -t "$pjg" -i "$klip" -vf "$filter,format=yuv420p" -an "${ANTARA[@]}" "$K/s$i.mp4" < /dev/null
  echo "file 's$i.mp4'" >> "$K/daftar.txt"; i=$((i+1))
done < "$D/segmen.txt"
G=$(sed -n 1p "$D/kartu.txt"); T=$(sed -n 2p "$D/kartu.txt")
if [ "$G" = akhir ]; then
  ffmpeg -v error -y -sseof -0.1 -i "$K/s$((i-1)).mp4" -frames:v 1 "$K/akhir.png" < /dev/null
  ffmpeg -v error -y -loop 1 -t "$T" -i "$K/akhir.png" -vf "boxblur=20:2,eq=brightness=-0.08,fps=60,format=yuv420p" "${ANTARA[@]}" "$K/kartu.mp4" < /dev/null
else
  ffmpeg -v error -y -loop 1 -t "$T" -i "$G" -loop 1 -t "$T" -i "$G" -filter_complex \
    "[0]scale=1080:1920:force_original_aspect_ratio=increase:flags=bicubic,crop=1080:1920,boxblur=24:2,eq=brightness=-0.12[bg];[1]scale=860:-2:flags=bicubic[fg];[bg][fg]overlay=(W-w)/2:330,fps=60,format=yuv420p" \
    "${ANTARA[@]}" "$K/kartu.mp4" < /dev/null
fi
echo "file 'kartu.mp4'" >> "$K/daftar.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$K/daftar.txt" -c copy "$K/semua.mp4" < /dev/null
audio=(-f lavfi -i anullsrc=r=48000:cl=stereo)
if [ -n "$LAGU" ]; then
  durasi=$(for ((j=0; j<i; j++)); do ffprobe -v error -show_entries format=duration -of csv=p=0 "$K/s$j.mp4"; done | awk '{s+=$1} END {printf "%.3f", s}')
  fade=$(awk -v d="$durasi" 'BEGIN {printf "%.3f", (d > 0.7 ? d - 0.7 : 0)}')
  ffmpeg -v error -y -ss "$MULAI_LAGU" -t "$durasi" -i "$LAGU" -map 0:a:0 \
    -af "afade=t=out:st=$fade:d=0.7,apad=pad_dur=$T,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 2 -c:a aac -b:a 160k "$K/lagu.m4a" < /dev/null
  audio=(-i lagu.m4a)
fi
cp "$D/teks.ass" "$K/teks.ass"; FONTS=$(cd fonts && pwd)
( cd "$K" && ffmpeg -v error -n -i semua.mp4 "${audio[@]}" -vf "subtitles=teks.ass:fontsdir=$FONTS,format=yuv420p" -map 0:v -map 1:a -shortest \
    -r 60 "${AKHIR[@]}" -c:a aac -b:a 160k -map_metadata -1 -movflags +faststart "$OLDPWD/final/$N.mp4" < /dev/null )
echo "JADI final/$N.mp4 $(ffprobe -v error -show_entries format=duration -of csv=p=0 "final/$N.mp4") dtk $(du -h "final/$N.mp4" | cut -f1)"
<<<AKHIR>>>

<<<BERKAS templat/gambar-wajah-badan.txt>>>
First open acuan-wajah.jpg: this is the woman, her face. Then open acuan-badan-mira.png: this is the SAME woman in a character sheet, wearing a headscarf; from it take ONLY her body shape and proportions: a curvy hourglass figure with a full bust, a defined small waist and full hips, height and build exactly as in the sheet. Ignore the headscarf in acuan-badan-mira.png completely: in the new images she wears no headscarf and her own hair is visible.

Her hair in every new image: long ash brown hair (a cool, soft, slightly greyish light-to-mid brown, natural looking salon colour, darker brown at the roots), styled in a smooth glossy salon blow-out with soft loose bouncy waves, middle part, falling past her shoulders. It looks freshly done and pretty.

Keep exactly her face from acuan-wajah.jpg: the same face shape, eyes, eyebrows, nose, lips, the small mole under her left eye, warm light-tan skin, a soft friendly smile.

Make two images in this one session:
1. wajah-ash.png - vertical 9:16, a head and shoulders smartphone selfie in front of a plain light grey wall, soft even daylight, wearing a plain white crew-neck t-shirt, her new ash brown blow-out hair clearly visible.
2. badan-ash.png - vertical 9:16, a full-body photo from head to shoes, standing facing the camera, arms loose at her sides, in front of a plain light grey wall on a light grey floor, soft even daylight, wearing a plain fitted white crew-neck t-shirt tucked into high-waisted straight-leg light blue jeans and plain white sneakers, so her hourglass figure from acuan-badan-mira.png reads clearly in a modest, everyday way.

Both: real smartphone photo, dry matte skin with fine pores, natural colours, sharp focus, not retouched, not an AI portrait. No text, no watermark, no logo.
<<<AKHIR>>>

<<<BERKAS templat/gambar-acuan-baju.txt>>>
First open acuan-wajah.png (her face and her ash brown blow-out hair) and acuan-badan.png (the same woman full body: her figure, pose, jeans, sneakers, the grey wall and the light). Then open acuan-produk-broken-white.png, acuan-produk-brownies.png, acuan-produk-cream.png and acuan-produk-hitam.png: shop listing photos of ONE top in four colours. Only the top matters; ignore the listing models, their skirts, trousers and bags, and the faint watermark.

The top: a fitted short-sleeve blazer-style blouse in a smooth matte woven fabric, a notched lapel collar that opens into a modest V neckline, short sleeves ending just above the elbow, four round shiny gold buttons down the front, shaped seams that fit it to her waist, and a flared peplum below the waist that opens slightly at the centre front, ending at the hips. All buttons fastened. It is tailored to her hourglass figure: fitted over her full bust, nipped in at her small waist, the peplum flaring over her hips.

Make each image vertical 9:16, a full-body photo from head to shoes that matches acuan-badan.png in framing, pose, plain light grey wall, light grey floor and soft even daylight. In every image it is exactly the woman of acuan-wajah.png: the same face, eyes, eyebrows, nose, lips, the small mole under her left eye, warm light-tan skin, and the same long ash brown hair in a smooth glossy blow-out with soft loose waves exactly as in acuan-wajah.png. Her body is exactly as in acuan-badan.png: a curvy hourglass figure with a full bust, a small waist and full hips. She stands facing the camera, arms loose at her sides, a soft friendly smile, wearing the top with high-waisted straight-leg light blue jeans and plain white sneakers. Real smartphone photo, dry matte skin with fine pores, natural colours, sharp focus on the fabric. Modest everyday outfit. No bag, no sunglasses, no text, no watermark, no logo.

Make four images in this one session:
1. levanda-broken-white.png - the top in soft broken white, exactly like acuan-produk-broken-white.png.
2. levanda-brownies.png - the top in deep chocolate brown, exactly like acuan-produk-brownies.png.
3. levanda-cream.png - the top in warm cream, exactly like acuan-produk-cream.png.
4. levanda-hitam.png - the top in solid black, exactly like acuan-produk-hitam.png.
<<<AKHIR>>>

<<<BERKAS templat/gambar-still-latar.txt>>>
First open acuan-wajah.png (the woman: her face and her long ash brown blow-out hair). Then open acuan-baju-putih.png, acuan-baju-hitam.png, acuan-baju-biru.png and acuan-baju-marun.png: the same woman wearing ONE shirt in four colours, with her curvy hourglass figure. Then open acuan-format.jpg: a collage of viral try-on videos; take from it ONLY the kind of place and framing: girls standing in front of the beige partition doors of a mall fitting room or restroom cubicle, filmed close, from the head down to the thighs. Ignore the people, clothes and text in acuan-format.jpg.

The place: the fitting room corridor of a clean modern shopping mall in Jakarta: a row of beige-taupe laminate partition doors and walls with small chrome hinges and chrome latches, a light grey tiled floor, bright soft even ceiling light, no mirror in view, no people other than her, no text, no signs, no logos.

Make four images in this one session, each vertical 9:16, an ordinary smartphone photo, each at a DIFFERENT spot of this same corridor (a different door, a slightly different angle), so no two backgrounds are the same. In every image it is exactly the woman of acuan-wajah.png, the same face, the small mole under her left eye, warm light-tan skin and the same ash brown blow-out hair, with the same curvy hourglass figure, wearing the shirt exactly as in the matching acuan-baju image (same collar, balloon sleeves, buttoned cuffs, the narrow self-fabric belt with one short piece of four big gold chain links at the front, the long flared hem) with high-waisted light blue jeans. She is framed from the top of her head down to just above her knees, filling most of the frame, standing facing the camera with a soft happy smile, arms relaxed. Real skin, dry and matte with fine pores, natural colours, sharp focus on the fabric. Modest everyday outfit.

1. bilik-melda-putih.png - the white shirt (acuan-baju-putih.png), in front of a closed cubicle door at the left of the corridor.
2. bilik-melda-hitam.png - the black shirt (acuan-baju-hitam.png), in front of the corner where two partition walls meet.
3. bilik-melda-biru.png - the navy shirt (acuan-baju-biru.png), in front of a door with its chrome latch beside her shoulder, seen at a slight angle down the corridor.
4. bilik-melda-marun.png - the maroon shirt (acuan-baju-marun.png), in front of a plain stretch of partition wall between two doors.
<<<AKHIR>>>

<<<BERKAS templat/prompt-tara-contoh-bilik.txt>>>
motion_transfer:
subject_definitions:
<Subject 1> is Mira, the woman in <Picture 1>, whose face is also shown in <Picture 2>: a young adult Indonesian woman with a soft oval Southeast Asian face, dark almond eyes, a small mole under her left eye and warm light-tan sawo matang skin, her head uncovered, her long ash brown blow-out hair with soft loose waves falling freely over her shoulders and swinging as she moves. She has a curvy hourglass figure. She wears the white crinkle button-up shirt of <Picture 1>: a pointed collar, a white button placket, wide balloon sleeves gathered into buttoned cuffs, a narrow white fabric belt at the waist whose front centre is one short piece of four big chunky gold chain links, and a long flared hem over high-waisted light blue jeans. Preserve her identity, face, hair, body proportions and outfit exactly as in <Picture 1> and <Picture 2>.
The outfit of the dancer in the guide is replaced by the outfit of <Picture 1>, as requested: the white crinkle shirt with its balloon sleeves, gold chain-link belt and long flared hem, and the light blue jeans, exactly as in <Picture 1>.
The setting is replaced by the fitting room corridor of <Picture 1>, as requested: beige-taupe laminate partition doors with small chrome hinges and latches, a light grey tiled floor and bright soft even mall light.

summary:
[video generation + reference] Transfer the performance of the guide to <Subject 1>, keeping the action order, timing, hand gestures, arm swings, body sway, turns and head movement of the guide, in the fitting room corridor of <Picture 1>.

retention_analysis:
<Subject 1>: fully_preserved - the identity and appearance of <Picture 1> and <Picture 2> in every frame; her long ash brown hair loose over her shoulders; the white crinkle shirt with its balloon sleeves, buttoned cuffs and the four big gold chain links at the front of the white fabric belt; the light blue jeans.
The setting is replaced by the fitting room corridor of <Picture 1>, as requested. The camera framing, distance and angle of the guide stay exactly as they are.

detailed_description:
[Shot 1] <Subject 1> stands in front of the closed beige partition door of <Picture 1>, framed from the top of her head down to just above her knees exactly like the figure in the guide, and performs the guide's cheerful little try-on dance in order and at matching times: the same playful arm swings and pointing hands, the same little shoulder bounces and hip sways, the same half turn to show the side of the shirt, the same head tilts and happy smiles. Her long ash brown hair swings and settles with every turn of her head. The soft crinkled white cotton moves with her as a single layer and the four gold chain links stay at the front of her waist. Every finger clear and separate, with short natural nails. Bright even light, natural colours, real unretouched skin, dry and matte with fine pores. Identity stays stable through every turn and gesture; she remains a single person.

overall_soundscape:
Keep the source soundtrack exactly as it is.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/prompt-tara-contoh-butik.txt>>>
motion_transfer:
subject_definitions:
<Subject 1> is Mira, the adult Indonesian woman of <Picture 1> and <Picture 2>. She has the same oval Southeast Asian face, dark almond eyes, small mole beneath her left eye, light-tan sawo matang skin, long loose ash-brown waves and body proportions shown in both references. She wears exactly the chocolate-brown Levanda Karla short-sleeve top and light-blue jeans of <Picture 1>. The top has notched lapels, exactly three round gold buttons on the upper front, a fitted waist and a flared peplum with a curved split hem. The front below the third button is plain brown cloth.
The outfit of the dancer in the guide is replaced by the outfit of <Picture 1>, as requested: the chocolate-brown Levanda Karla short-sleeve top with its notched lapels, three gold buttons and flared peplum, and the light-blue jeans, exactly as in <Picture 1>.
The setting is the clothing boutique in <Picture 1>: muted sage wall, a narrow vertical oak-slat panel on camera right, pale timber floor, a brass rail with neutral garments at the far left, and soft even daylight.

summary:
[video generation + reference] Transfer the full Bow Bow Bow performance from the guide to <Subject 1>, matching its exact footwork, weight shifts, hips, shoulders, arm gestures, gaze and tempo from the first frame through the last. The performance takes place in the boutique of <Picture 1>.

retention_analysis:
<Subject 1>: fully_preserved - Mira's adult Indonesian face and ash-brown hair from <Picture 2>, and her silhouette, straight-leg jeans and exact three-button chocolate peplum blouse from <Picture 1> across every movement. Preserve the notched lapels, short sleeves, curved front split and waist shape continuously.
The setting is fully preserved from <Picture 1>: the sage wall, oak slats, brass rail and open timber floor stay fixed in the same soft daylight. The camera holds a static vertical phone shot.

detailed_description:
[Shot 1] One continuous eye-level phone shot. Mira performs the exact sequence visible in the video guide to the beat, from the first compact step and weight shift through the same shoulder pulses and paired hand accents near her head, into the side-to-side groove and the timed cross-body arm gestures in the second half. Every pose and gesture lands at the same moment as its counterpart in the guide. Her ash-brown waves move with her shoulders and the fitted chocolate blouse drapes naturally through the steps. The three gold buttons and peplum stay recognizable as she turns her torso. Soft natural colour, realistic skin and relaxed hands. The camera keeps her head, both hands and the outfit clearly in the vertical frame.

overall_soundscape:
Keep the source soundtrack exactly as it is.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/segmen.txt>>>
# <klip dari folder proyek> <mulai-dtk> <panjang-dtk-sumber> <kecepatan> [mulai-zoom-dtk]
# satu baris = satu potongan; banyak warna = banyak baris (ganti baju di ketukan yang sama)
pasca/melda-putih.mp4 1.0 13.3 1.0
<<<AKHIR>>>

<<<BERKAS templat/kartu.txt>>>
acuan/kartu-grid.jpg
2.5
<<<AKHIR>>>

<<<BERKAS templat/teks.ass>>>
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Poppins,68,&H00FFFFFF,&H00FFFFFF,&H50000000,&H50000000,1,0,0,0,100,100,0,0,3,18,0,5,40,40,0,1
Style: HookK,Poppins,68,&H0073D9FF,&H0073D9FF,&H50000000,&H50000000,1,0,0,0,100,100,0,0,3,18,0,5,40,40,0,1
Style: Label,Plus Jakarta Sans,54,&H00FFFFFF,&H00FFFFFF,&H64000000,&H64000000,1,0,0,0,100,100,1,0,3,14,0,5,40,40,0,1
Style: Nama,Poppins,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,0,3,5,40,40,0,1
Style: Harga,Poppins,96,&H0073D9FF,&H0073D9FF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,0,3,5,40,40,0,1
Style: Kecil,Plus Jakarta Sans,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,0,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.00,0:00:02.60,Hook,,0,0,0,,{\pos(540,1400)}Kemeja kerja 60 ribuan
Dialogue: 1,0:00:00.00,0:00:02.60,HookK,,0,0,0,,{\pos(540,1510)}rantai emasnya naik kelas!
Dialogue: 0,0:00:03.20,0:00:12.80,Label,,0,0,0,,{\pos(540,1760)}Bahan crinkle + rantai emas
Dialogue: 0,0:00:13.30,0:00:15.80,Nama,,0,0,0,,{\pos(540,1290)}MELDA Crinkle Kemeja
Dialogue: 0,0:00:13.30,0:00:15.80,Harga,,0,0,0,,{\pos(540,1420)}Rp60.800
Dialogue: 0,0:00:13.30,0:00:15.80,Kecil,,0,0,0,,{\pos(540,1540)}4 warna · S sampai XL · 100 rb+ terjual
<<<AKHIR>>>

<<<BERKAS templat/caption.txt>>>
Mira coba kemeja crinkle yang katanya laris 100 rb+ 👀 Ada rantai emas di pinggang, jadi gak kaku buat ngantor. Muat dipakai santai juga. Warna favorit kamu yang mana, putih, hitam, atau marun?
#racuntiktokshop #kemejawanita #ootd #tryon
(Visual dibuat dengan AI; tampilan asli bisa berbeda.)
<<<AKHIR>>>

<<<BERKAS templat/info.txt>>>
ai: ya
kanal: tiktok,ig,fb
jenis: affiliate TikTok Shop
produk: <nama produk persis dari listing>, <harga>, <jumlah warna>
nota: video <detik> dtk 1080x1920 60 fps, <MB> MB. Audio = <lagu library platform / lagu berlisensi / lagu asli penuntun (hanya kalau kamu menerima risikonya, lihat §1)>.
nota: klaim di teks dan caption hanya yang tertulis di listing (bahan, ukuran, terjual). Label konten AI wajib dinyalakan saat posting.
<<<AKHIR>>>

