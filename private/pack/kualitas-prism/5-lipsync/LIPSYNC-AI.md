> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI KUALITAS (mesin H3 Ultra: Singularity + turbo).** Paket ini punya versi CEPAT untuk resep yang sama di folder `cepat-pi-h3/`
> (mesin pi-H3 2 langkah, lebih cepat dan lebih hemat sewa GPU). SEBELUM menyewa pod, beri tahu pemilik versi mana yang
> sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi cepat: berhenti, minta ia
> memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# LIPSYNC AI, versi KUALITAS (mesin lama H3 Ultra): paket satu berkas (Paket Komplit AI, v1.1, November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop (Claude Code (di terminal atau di aplikasi Claude Desktop Mac/Windows, pilih **Code**, bukan Chat), Codex, Antigravity, atau agen lain yang bisa membaca berkas
> dan menjalankan perintah terminal), masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin video lipsync lagu pertamaku."**
> Agen yang memandu; kamu menyiapkan foto, lagu, kunci akunmu sendiri, dan menilai hasilnya.

Contoh hasil resep ini (videonya tidak disertakan di paket karena memuat wajah pribadi; yang ada di `contoh/` hanya gambar kit dan still): pasangan suami-istri berjas hujan berjalan di pantai subuh yang biru,
si suami menyanyikan lagu ke istrinya dan ke kamera. Bibirnya terkunci ke rekaman lagu. 8 shot, ±32 detik, 16:9, 24 fps. Video contoh itu dirender dengan mesin Ultra versi ini (v1.0).
Gerak, kamera, dan nyanyian semuanya ditulis di naskah; tidak ada video acuan gerak.

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu membantu pemilik laptop ini membuat **video musik lipsync**: orang sungguhan (dari foto mereka) menyanyikan lagu dengan bibir
sinkron, adegan dan kamera ditulis tangan per shot. Alurnya:
segmen lagu → potongan per frasa lirik → kit karakter + plat lokasi (gambar) → naskah H3 per shot → render di pod GPU (MiniMax H3 Ultra,
Singularity + turbo, audio dikunci T8) → cek → rakit.

**Ini versi KUALITAS.** Isinya sama dengan versi cepat (folder `cepat-pi-h3/`), kecuali mesin render: di sini mesin lama
**MiniMax H3 Ultra** (Singularity v1.3 Pruned + LoRA turbo 4-step 1.0, SageAttention, DualClockSamplerT8 6 langkah,
dual_clock_euler, beta, shift 12/3), mesin produksi Lipsync AI v1.0. Yang sama: encoder Qwen3-VL 32B int8, VAE video fp16, kunci
audio T8 mode lock 0,35, 1,5 MP 16:9. Semua shot contoh s01–s08 dan temuan "Kalau gagal" di §7 berasal dari mesin ini.
Alat pod (pemilih pod, penjaga pod, image ComfyUI 0.46 + CUDA 13.2) sama dengan versi cepat; susunan itu sudah diuji dengan
resep ini (vast RTX 5090, 27 Nov 2026): SageAttention 2 terbangun untuk sm120, shot s01 jadi dalam 111,1 detik GPU, dan audio
keluarannya berkorelasi 0,9975 dengan lagu di 0 ms. Periksa shot pertama dengan teliti (§6).

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.**
2. **Bongkar lampiran** (bagian terakhir, di antara `<<<BERKAS jalur>>>` dan `<<<AKHIR>>>`). Tanyakan folder proyeknya (usul `~/lipsync-ai`),
   lalu jalankan pembongkar §9.
3. **Fase berurutan (§3–§6).** Satu fase selesai dan dinilai pemilik, baru lanjut.
4. **Kunci dan kata sandi** disimpan pemilik sendiri (variabel lingkungan atau `~/.<layanan>_key`). Jangan pernah menampilkan,
   mencetak, atau menulis isinya ke log/berkas proyek.
5. **Yang berbayar minta izin dulu** dengan perkiraan biayanya (pod GPU, gambar). Pod yang selesai dipakai: **hancurkan sendiri lewat `alat/vast.py hapus`** sesudah pemilik setuju
    (bukan cuma dimatikan; disk tetap ditagih).
6. **Satu dulu, baru banyak.** Render satu shot, periksa, baru sisanya. `render.sh` berhenti di shot gagal pertama.
7. **Naskah ditulis tangan**, kalimat per kalimat (Write/Edit). Jangan dibangkitkan dengan skrip: penomoran `<Picture N>` dan jam lirik
   gampang tergeser tanpa ketahuan.
8. **Patuhi §1.**

## 1. Aturan isi dan lisensi (wajib)

**MiniMax H3** dipakai di bawah *MiniMax H3 Community License Agreement* (https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE).
Ringkasan (bukan nasihat hukum):
- Syarat pemakaian lengkap ada di teks lisensi di atas; pemilik yang membacanya dan memutuskan. **Lokasi pod GPU bebas**, di
  negara mana pun. Pilih penawaran dengan internet kencang dan biaya bandwidth murah (§6).
- Komersial boleh selama omzet < 20 juta dolar AS/tahun; produk komersial menampilkan tulisan **"MiniMax H3"**.
- NOTICE: *"MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved."*

| model / node | sumber | lisensi |
|---|---|---|
| Singularity ref2va v1.3 (Pruned int8) | huggingface.co/WarmBloodAban/Minimax-h3_Singularity | lihat kartu model (turunan H3) |
| LoRA ref2v turbo 4-step, encoder qwen3vl 32B int8, VAE video fp16, VAE audio | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| comfyui-minimax-h3-audio-T8 (DualClockSampler, kunci audio) | github.com/T8mars/comfyui-minimax-h3-audio-T8 | lihat repo |
| SageAttention 2 | github.com/thu-ml/SageAttention | Apache-2.0 |
| ComfyUI-KJNodes, ComfyUI-VideoHelperSuite | github.com/kijai, github.com/Kosinkadink | lihat repo |

**Lagu:** pakai lagu yang **boleh kamu pakai** (lagu sendiri, lagu berlisensi, musik library platform). Contoh di paket ini memakai
"Yellow" (Coldplay) hanya sebagai contoh cara; berkas lagunya tidak disertakan. Lagu terkenal yang diunggah tanpa izin kena klaim hak cipta.

**Wajah:** hanya wajah orang yang sudah memberi izin (dirimu, pasanganmu atas persetujuannya). Dilarang wajah/suara orang nyata lain,
anak di bawah umur, konten seksual, hoaks, atau video AI yang disamarkan sebagai rekaman asli. **Selalu beri label AI** saat posting.
Wajah di contoh paket ini milik pembuat paket dan istrinya, dipakai atas izin mereka.

## 2. Yang dibutuhkan

**Di laptop:** agen AI, Python 3.10+, ffmpeg (kalau ada GPU NVIDIA, `h264_nvenc` dipakai otomatis), OpenSSH, curl.
Agen: periksa satu per satu dan bantu pasang yang belum ada.

| akun | untuk | perkiraan (cek harga resmi) |
|---|---|---|
| langganan agen AI | menjalankan langkah-langkah ini | ±$20/bulan |
| Codex **atau** Nano Banana (Gemini) | lembar karakter + plat lokasi | ikut langganan |
| vast.ai | pod RTX 5090 32 GB, RAM ≥128 GB, disk ≥100 GB | tarif per jam dan biaya bandwidth tampil di `alat/vast.py cari` |
| WhisperX (gratis, lokal) atau transkrip manual | jam tiap kata lirik | gratis |

**Waktu render (mesin Ultra, versi kualitas):** shot contoh s01 (1632×912 = 1,5 MP, 107 frame, 3 acuan, seed 81701) = **116,3 detik
GPU** (log Oktober 2026). Versi cepat pi-H3 untuk shot yang sama: 82,3 detik di vast RTX 5090 (uji sesi pi-H3, 26 Nov 2026; pod lain,
jadi bukan banding di pod yang sama). Perkiraan satu video 30 detik (8 shot): pasang pod ±15–25 menit sekali, render ±1,5–3 menit per
shot → **±45 menit GPU**. Waktu antre, unggah, dan rakit tidak termasuk.

## 3. Fase 1: Lagu, segmen, potongan

1. Pemilik memilih lagu dan **segmen 20–40 detik** (reff atau bait yang paling dikenal). Taruh berkasnya di `sumber/` (audio saja boleh;
   video musik yang boleh dipakai juga boleh, warnanya nanti disamakan).
2. Ambil jam tiap kata: `whisperx sumber/lagu.mp3 --language en --output_format json` (atau tulis manual sambil mendengar).
3. Pecah segmen jadi **shot per frasa lirik**, 2,4–5,9 detik per shot (batas `maksframe 141` = 5,875 dtk). Tulis `potong.txt`
   (`templat/potong.txt`): baris 1 berkas lagu, baris 2 detik potongan absolut (awal shot 1 … akhir shot terakhir). Contoh Yellow:
   `27.00 31.00 34.90 38.40 44.05 49.90 52.30 55.10 59.40`.
4. `python3 alat/siapkan.py .` → `audio/kunci/sNN.wav` (potongan lagu tiap shot) + `rujukan/frame.txt` (jumlah frame, `n mod 17 == 5`).

## 4. Fase 2: Kit karakter dan plat lokasi

1. Dari pemilik: per orang **satu foto wajah jelas** + **satu foto badan penuh**. Tanyakan tinggi badan.
2. Rancang **kostum dan lokasi** yang cocok dengan rasa lagunya. Contoh Yellow: pantai kosong subuh biru, pria jas hujan hijau zaitun,
   wanita jas hujan **kuning mustard** (satu-satunya warna hangat).
3. Lembar karakter: `templat/kit/karakter-pria.txt`, `karakter-wanita.txt` (lampirkan foto wajah lalu foto badan; tulis ulang ciri
   wajah, umur, tinggi, dan kostum per orang). Hasil: badan penuh berbaju, latar dinding polos → `kit/karakter-pria.png` dst.
   Potong juga wajah dekatnya → `kit/wajah-pria.png`, `kit/wajah-wanita.png`.
4. Plat lokasi kosong tanpa orang: `templat/kit/plat.txt` → `kit/plat.png`.
5. Tunjukkan ke pemilik: wajah harus langsung dikenali. Contoh: `contoh/lembar-kit.jpg`, `contoh/plat.jpg`, `contoh/karakter-*.jpg`.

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

## 5. Fase 3: Naskah per shot (inti resep)

Contoh lengkap 8 shot: `templat/naskah/s01.txt … s08.txt`. Tiap naskah enam bagian H3: `subject_definitions`, `summary`,
`retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music`. Tabel acuan per shot ada di `templat/render.txt`
(urutan acuan = `<Picture 1>, <Picture 2>, …`; Picture 1 selalu plat lokasi).

Yang membuat bibir dan geraknya jadi (terbukti di contoh):
- Lirik per frasa dengan jam **relatif awal shot** (jam WhisperX − detik awal shot):
  `At 00:00.180 <Subject 1> (S1) sings: <d>[English] …</d>`. Nada panjang: "sings one long word (and holds it)".
- `<Audio 1>: fully_copy - <Audio 1> is reused 1:1 … and the singer's mouth is matched to it.`
  `overall_soundscape: The only sound is <Audio 1>.`
- Yang tidak menyanyi: "keeps her mouth closed". Shot tanpa nyanyian (intro): "Both mouths stay closed for the whole shot."
- Penyanyi "is already singing along to <Audio 1>, his lips moving to every word" dari frame pertama.
- **Nol kata negatif di seluruh prompt, termasuk soal kamera** (no/not/never/without/nothing/nobody; aturan pemilik 27 Nov 2026: "no zoom" pasti zoom). Tulis keadaan positifnya. `kirim` menolak prompt yang memuatnya; dialog di `<d>…</d>` dikecualikan.
- Kamera ditulis eksplisit: "The camera moves steadily backwards in front of them at their walking pace for the whole shot, keeping the
  same distance." Orang tetap sama besar sambil melangkah.
- Dua wajah dalam satu shot: "The face in <Picture 3> belongs to <Subject 1> only, the face in <Picture 5> belongs to <Subject 2> only; each keeps their own face from the first frame to the last."
- Dinding polos dan pose berdiri lembar karakter: "only the face and clothes come from <Picture N>; the place is always <Picture 1>".
- Variasi shot: lebar berdua (intro) → dua-shot sedang → close-up penyanyi → reaksi pasangan → dua-shot penutup.
- Wajah orang Indonesia: sebut "Indonesian … light-brown skin" dan ciri wajah di `subject_definitions`.

## 6. Fase 4: Pod, render, cek, rakit

**Sewa dan pasang pod** (lewat API vast.ai):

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
1. `python3 alat/vast.py cari --ram 128 --disk 100 --unduh 44` menampilkan 5 RTX 5090 (RAM ≥128 GB, disk 100 GB) yang internetnya
   kencang (≥1000 Mbps) dan biaya bandwidth-nya paling murah (bukan di Tiongkok, karena Hugging Face diblokir di sana). vast.ai menagih
   unduhan per GB, dan tarifnya bisa beda sampai 10x antar-host: unduhan model resep ini ±44 GB (perkiraan dari mesin ini) bisa ±$0,11 atau ±$1,7. Daftarnya diurutkan dari perkiraan total ($/jam × waktu kerja + biaya unduh/unggah), bukan
   dari $/jam saja. Pilih baris teratas. Kalau daftarnya kosong: `cari --ram 128 --disk 100 --unduh 44 --min-mbps 700`.
   **Minta izin pemilik dengan menyebut $/jam dan perkiraan totalnya.**
2. Sesudah pemilik bilang ya: `python3 alat/vast.py sewa --ya --maks <$/jam yang disetujui> --ram 128 --disk 100 --unduh 44` (tawaran yang keburu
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
3. Pasang:
```
scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
ssh pod 'tail -n 30 /root/pasang.log'      # ulangi sampai PASANG-SELESAI
ssh -f -N -L 8188:localhost:18188 pod      # terowongan; ComfyUI jadi http://127.0.0.1:8188
```
   Skrip ini memasang mesin Ultra: UNET Singularity v1.3 Pruned (ukurannya dicek per byte), LoRA turbo 4-step, SageAttention 2
   (dibangun dari sumber), encoder Qwen3-VL int8, VAE video fp16 dan VAE audio, T8, KJNodes, VideoHelperSuite. Ia juga memeriksa
   versi ComfyUI (dinaikkan kalau di bawah 0.45.0) dan membaca ulang semua node resep sesudah restart (`node ok ...`).
   Ada baris `GAGAL` → perbaiki dulu sebelum render.

**Render:** `bash alat/render.sh s01` dulu (satu shot), periksa, lalu `bash alat/render.sh` untuk sisanya.
Setelan (di `alat/kirim.py` + `alat/graf-ultra.json`): Singularity v1.3 + LoRA turbo 1.0, DualClockSamplerT8 6 langkah, dual_clock_euler,
beta, shift video 12 / audio 3, SageAttention, **kunci audio T8 mode lock 0,35** (audio keluaran = potongan lagu), 1,5 MP 16:9
(1632×912), seed `817NN`. `kirim.py` memeriksa pod sebelum GPU dipakai (node Ultra, UNET Singularity, LoRA turbo, encoder, VAE).
Pemasangan sage gagal → render dengan `KIRIM_OPSI="--tanpa-sage" bash alat/render.sh` (lebih lambat ±2x).

**Cek tiap shot** (lembar frame 2 fps: `ffmpeg -i plat/s05-a.mp4 -vf fps=2,scale=320:-2,tile=6x2 cek/s05.jpg`):
wajah sama dengan acuan, mulut bergerak hanya di baris nyanyian, tangan tidak menutup wajah, warna kostum tetap, tidak ada orang ketiga.
Gagal → ubah **satu** hal (satu kalimat naskah ATAU seed), simpan hasil lama dengan nama lain, render shot itu saja.

**Rakit:** `python3 alat/rakit.py . nama-video` → `jadi/nama-video.mp4` (shot dipotong tepat, disambung, lagu ditempel utuh, pudar
0,8 dtk, loudnorm -16 LUFS). Kalau sumbernya video musik: warna tiap shot disamakan ke sumber + video banding. Angka di `cek/angka.txt`
(patokan: korelasi audio ke lagu > 0,99 pada 0 ms, tidak ada beku).

Selesai: **hancurkan pod sendiri** lewat `python3 alat/vast.py hapus <id_pod> --ya` sesudah semua hasil ditarik ke laptop dan
   pemilik setuju, lalu pastikan `python3 alat/vast.py daftar` kosong (kalau alat bilang "MASIH ADA": lapor ke pemilik bahwa
   pod BELUM terhapus dan masih ditagih). Posting dengan label AI dan tulisan "MiniMax H3".

## 7. Kalau gagal

| gejala | sebab | yang dilakukan |
|---|---|---|
| tangan menyeka dahi / menutup wajah di nada panjang (terjadi di contoh, s05) | naskah tidak mengatur tangan di ujung shot | tulis tangan "rests at his side" / pegang sesuatu; render ulang shot itu |
| wajah dua orang tertukar/tercampur | acuan wajah tidak diikat ke subjek | kalimat "belongs to <Subject N> only; each keeps their own face from the first frame to the last" |
| orang mengecil/menjauh walau "jalan ke kamera" | gerak kamera tidak ditulis | "camera moves steadily backwards … keeping the same distance" |
| bibir tidak bergerak / bergerak di luar lirik | jam lirik meleset atau baris nyanyian tidak ada | jam dari WhisperX dikurangi awal shot; satu baris `At …` per frasa |
| `GAGAL ComfyUI menolak /prompt (400)` | node/model belum terbaca | `PASANG-SELESAI` tanpa GAGAL? restart ComfyUI; nama model di `graf-ultra.json` sama dengan isi pod |
| `DITOLAK: node belum terbaca di pod: MiniMaxH3MemoryEfficientSageAttentionPatch` | SageAttention 2 gagal dibangun / KJNodes belum termuat | baca `/root/sage.log`; render dengan `--tanpa-sage` (lebih lambat ±2x) |
| `sageattention is not new enough version` | sage 1.x dari PyPI | biarkan pemasang membangun sage 2, atau `--tanpa-sage` |
| `DITOLAK: node belum terbaca di pod: MiniMaxH3DualClockSamplerT8` | node T8 tidak termuat di pod | baca log ComfyUI dan baris `GAGAL` di log pasang; lapor ke pemilik dengan pesan galatnya |
| `DITOLAK: pod belum punya Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors` / `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` | unduhan belum selesai, gagal, atau salah tempat (UNET di `models/diffusion_models`, LoRA di `models/loras`) | jalankan ulang `pasang-pod.sh` (unduhan dilanjutkan, ukuran dicek per byte), restart ComfyUI |
| `GAGAL: ukuran … harus …` di log pasang | unduhan terpotong | jalankan ulang `pasang-pod.sh` |
| `GAGAL --frame`: harus n mod 17 == 5 | jumlah frame dibuat manual | pakai angka dari `rujukan/frame.txt` |
| pod mati / OOM saat render | RAM pod kurang (model di-offload ke RAM) | sewa RAM ≥128 GB, atau turunkan `--mp` ke 1.2 |

## 8. Simpan resep

Begitu jadi, tulis `RESEP.md` di folder proyek: lagu + segmen, potongan, kostum/lokasi, acuan per shot, seed, shot yang diulang dan sebabnya.
Video berikutnya cukup ganti lagu (§3), kit (§4), dan naskah (§5).

## 9. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke sana dengan nama `LIPSYNC-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("LIPSYNC-AI.md").read_text(encoding="utf-8")
for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", t, flags=re.S | re.M):
    p = pathlib.Path(jalur); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8")
    print("tulis", p)
for d in ("sumber", "kit", "naskah", "audio", "rujukan", "plat", "jadi", "cek"):
    pathlib.Path(d).mkdir(exist_ok=True)
PY
cp templat/potong.txt templat/render.txt .
chmod +x alat/*.sh alat/*.py
```
Naskah contoh ada di `templat/naskah/`; naskah proyekmu ditulis di `naskah/`.

---

## LAMPIRAN: semua skrip dan templat

<<<BERKAS alat/pasang-pod.sh>>>
#!/bin/bash
# pasang-pod.sh: pasang semua yang dibutuhkan resep Lipsync AI versi KUALITAS (mesin lama MiniMax H3 Ultra: Singularity v1.3 +
# LoRA turbo 4-step + SageAttention + DualClockT8, encoder Qwen3-VL 32B int8, VAE video fp16, kunci audio T8) di pod GPU baru.
# Jalankan DI POD sebagai root:
#   scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
#   ssh pod 'tail -n 30 /root/pasang.log'        # ulangi sampai muncul PASANG-SELESAI
# Dibuat untuk template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, python di /venv/main, port internal 18188).
# Pod lain: COMFY=/jalur/ComfyUI PY=/jalur/python PORT=8188 bash pasang-pod.sh
# Kartu: RTX 5090 32 GB (atau lebih besar). RAM pod ≥128 GB disarankan (model di-offload ke RAM). Disk ≥100 GB.
# Unduhan ±44 GB.
# ComfyUI inti di bawah 0.45.0 dinaikkan otomatis (template resmi vast.ai berisi ComfyUI 0.11.1, terukur 26 Nov 2026).
set -u
C=${COMFY:-/workspace/ComfyUI}; PY=${PY:-/venv/main/bin/python}; PORT=${PORT:-18188}; M=$C/models
H=https://huggingface.co; B=$H/Comfy-Org/MiniMax-H3/resolve/main
lap() { echo "[$(date +%T)] $*"; }
GAGAL=0; gagal() { echo "GAGAL: $*"; GAGAL=1; }

# 0. tunggu template menyalin ComfyUI ke /workspace, BARU matikan provisioner-nya
#    (provisioner mengunduh model SD yang tidak dipakai dan mencekik unduhan kita; dibunuh terlalu cepat, pod tidak punya ComfyUI)
for i in $(seq 1 36); do [ -f $C/main.py ] && break; sleep 5; done
[ -f $C/main.py ] || { echo "GAGAL: $C/main.py tidak ada. Pod disewa dengan template ComfyUI vast.ai TANPA onstart sendiri?"; exit 1; }
for p in $(ps -eo pid,args | grep -E "[p]rovisioning.sh|python -m [p]rovisioner" | awk '{print $1}'); do kill -9 "$p"; done; rm -f /.provisioning
command -v aria2c >/dev/null || { apt-get -qq update && apt-get -qq install -y aria2 >/dev/null; }
A="aria2c -x16 -s16 -k 16M --file-allocation=none --console-log-level=warn --summary-interval=0 -c"
lap "GPU: $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader)  RAM: $(free -g | awk '/Mem/{print $2}') GB  disk bebas: $(df -h $C | tail -1 | awk '{print $4}')"

# 1. model (latar, bersamaan dengan node)
mkdir -p $M/diffusion_models $M/text_encoders $M/vae/Minimax $M/loras
(
# Singularity v1.3 versi Pruned (21 GB; versi penuh 34 GB lebih besar dari VRAM 5090), disimpan dengan nama tanpa "Pruned"
$A -d $M/diffusion_models -o Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors \
   $H/WarmBloodAban/Minimax-h3_Singularity/resolve/main/Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors &
$A -d $M/text_encoders -o qwen3vl_32b_minimax_h3_int8_convrot.safetensors $B/text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors &
$A -d $M/vae/Minimax -o minimax_h3_video_vae_fp16.safetensors $B/vae/minimax_h3_video_vae_fp16.safetensors &
$A -d $M/vae -o minimax_h3_audio_vae_fp32.safetensors $B/vae/minimax_h3_audio_vae_fp32.safetensors &
$A -d $M/loras -o minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors $B/loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors &
wait
) > /root/unduh-model.log 2>&1 &
PID_MODEL=$!
lap "unduhan model jalan di latar (log /root/unduh-model.log)"

# 2. custom node: KJNodes (patch SageAttention), VideoHelperSuite (simpan mp4 + audio), T8 (DualClockSampler + kunci audio)
cd $C/custom_nodes
for r in kijai/ComfyUI-KJNodes Kosinkadink/ComfyUI-VideoHelperSuite T8mars/comfyui-minimax-h3-audio-T8; do
  d=$(basename $r); [ -d "$d" ] || git clone -q --depth 1 https://github.com/$r || gagal "clone $r"
done
for d in ComfyUI-KJNodes ComfyUI-VideoHelperSuite comfyui-minimax-h3-audio-T8; do
  [ -f "$d/requirements.txt" ] && { grep -viE "^\s*(torch|torchvision|torchaudio|transformers)\b" "$d/requirements.txt" > /tmp/req.txt
    $PY -m pip install -q --root-user-action=ignore -r /tmp/req.txt || gagal "pip $d"; }
done
$PY -m pip install -q --root-user-action=ignore imageio-ffmpeg
# ComfyUI inti: versi cepat butuh >= 0.45; versi kualitas memakai pemeriksaan yang sama supaya pod kedua versi sama.
CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\)["'"'"'].*/\1/p' $C/comfyui_version.py 2>/dev/null)
if [ -z "$CV" ]; then lap "PERINGATAN: versi ComfyUI tidak terbaca ($C/comfyui_version.py); resep ini diuji di >= 0.45.0"
elif [ "$(printf '%s\n0.45.0\n' "$CV" | sort -V | head -1)" != "0.45.0" ]; then
  # Terukur 26 Nov 2026: template ComfyUI resmi vast.ai berisi ComfyUI 0.11.1 dengan HEAD terlepas, jadi "git pull" tidak jalan.
  lap "ComfyUI $CV terlalu lama (< 0.45.0): dinaikkan ke versi terbaru"
  (cd $C && git fetch -q origin && git checkout -q origin/master && $PY -m pip install -q --root-user-action=ignore -r requirements.txt) \
    || gagal "menaikkan ComfyUI (cd $C && git fetch origin && git checkout origin/master)"
  CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\).*/\1/p' $C/comfyui_version.py 2>/dev/null)
  lap "ComfyUI sekarang $CV. WAJIB restart ComfyUI sesudah skrip ini selesai"
else lap "ComfyUI $CV (>= 0.45.0)"; fi

# 3. SageAttention 2 (node patch sage di KJNodes butuh 2.x; PyPI cuma 1.x) - dibangun dari sumber, ±3-10 menit, sambil model turun.
#    Kalau gagal: render tetap bisa dengan `kirim.py --tanpa-sage` (lebih lambat ±2x).
#    Terbukti di image vast lama (CUDA 12.9) dan di image ComfyUI 0.46 + CUDA 13.2 (27 Nov 2026: sage 2.x untuk sm120, ±3 menit).
SP=$($PY -c "import site; print(site.getsitepackages()[0])")
CU=$(ls -d $SP/nvidia/cu1* 2>/dev/null | head -1)
export CUDA_HOME=/usr/local/cuda PATH=/usr/local/cuda/bin:$PATH
export CPATH="${CU:+$CU/include:}$SP/nvidia/cudnn/include:$SP/nvidia/nccl/include${CPATH:+:$CPATH}"
export LIBRARY_PATH="${CU:+$CU/lib}${LIBRARY_PATH:+:$LIBRARY_PATH}"
export TORCH_CUDA_ARCH_LIST="$(nvidia-smi --query-gpu=compute_cap --format=csv,noheader | head -1)" MAX_JOBS=$(nproc) NVCC_APPEND_FLAGS="--threads 8"
$PY -c "from sageattention.core import get_cuda_arch_versions" 2>/dev/null && lap "sage 2.x sudah ada" || {
  $PY -m pip uninstall -y -q sageattention 2>/dev/null
  cd /workspace && { [ -d SageAttention ] || git clone -q --depth 1 https://github.com/thu-ml/SageAttention; }
  cd /workspace/SageAttention && $PY -m pip install -q --root-user-action=ignore --no-build-isolation . > /root/sage.log 2>&1
  # dicek dari luar folder sumber: kalau dari dalam /workspace/SageAttention, Python mengimpor folder sumber (tanpa modul
  # terkompilasi) lalu galat "cannot import name '_fused'" walau pembangunan berhasil (terukur 27 Nov 2026, image CUDA 13.2)
  (cd /root && $PY -c "from sageattention.core import get_cuda_arch_versions; print('sage 2.x OK', get_cuda_arch_versions())") \
    || echo "PERINGATAN: SageAttention 2 gagal dibangun (lihat /root/sage.log). Pakai kirim.py --tanpa-sage."
}

lap "node terpasang"

cd /root

# 4. tunggu unduhan, periksa tiap .safetensors bukan halaman error
lap "menunggu unduhan model ..."
wait $PID_MODEL 2>/dev/null; while kill -0 $PID_MODEL 2>/dev/null; do sleep 5; done
for f in diffusion_models/Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors \
         vae/Minimax/minimax_h3_video_vae_fp16.safetensors vae/minimax_h3_audio_vae_fp32.safetensors \
         loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors; do
  if [ ! -s "$M/$f" ]; then gagal "tidak ada: $f"
  elif [ "$(head -c 9 "$M/$f" | tail -c 1)" != "{" ]; then gagal "rusak (halaman error, bukan safetensors): $f"
  else lap "ada  $(du -h "$M/$f" | cut -f1)  $f"; fi
done
# ukuran persis (byte) UNET Singularity Pruned
ukuran() { s=$(stat -c %s "$M/$1" 2>/dev/null || echo 0); [ "$s" = "$2" ] && lap "ukuran OK $s  $1" \
  || gagal "ukuran $1: $s byte, harus $2 (unduhan belum utuh? jalankan ulang skrip ini, aria2c melanjutkan)"; }
ukuran diffusion_models/Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors 20967647456

# 5. muat ulang ComfyUI supaya node baru terbaca (pod milikmu sendiri, antrean masih kosong)
supervisorctl restart comfyui >/dev/null 2>&1 || lap "restart ComfyUI manual (bukan template vast?)"
for i in $(seq 1 36); do curl -sf localhost:$PORT/system_stats >/dev/null && break; sleep 5; done
WAJIB="MiniMaxH3ReferenceToVideo MiniMaxH3DualClockSamplerT8 MiniMaxH3AudioLatentControlT8 MiniMaxH3MemoryEfficientSageAttentionPatch VHS_VideoCombine ComfyMathExpression LoadAudio"
for n in $WAJIB; do
  curl -sf "localhost:$PORT/object_info/$(printf '%s' "$n" | sed 's/ /%20/g')" | grep -q "\"$n\"" && lap "node ok   $n" || gagal "node tidak terbaca: $n"
done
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



# Image ComfyUI: template resmi vast.ai masih ComfyUI 0.11 + torch 2.9/CUDA 12.9 (Feb 2026). Di image itu klip panjang
# (joget 345 frame, komika 311 frame) kehabisan VRAM dan render 2-3x lebih lambat (terukur 26 Nov 2026). Uji 26-27 Nov memakai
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
"""Kirim SATU shot lipsync ke ComfyUI di pod. VERSI KUALITAS: mesin lama MiniMax H3 Ultra (Singularity v1.3 + LoRA turbo
4-step + SageAttention, DualClockT8 6 langkah, graf alat/graf-ultra.json, resep produksi Lipsync AI v1.0), encoder Qwen3-VL
32B int8, VAE video fp16, dengan audio DIKUNCI ke lagu (MiniMaxH3AudioLatentControlT8 mode lock 0,35): trek audio keluaran =
trek yang dikirim, bibir mengikutinya.

    python3 alat/kirim.py naskah/s04.txt kit/plate.png kit/karakter-pria.png kit/wajah-pria.png \
        --kunci audio/kunci/s04.wav --frame 141 --mp 1.5 --rasio 16:9 --seed 81704 --keluar plat/s04-a.mp4

Acuan berurutan = <Picture 1>, <Picture 2>, ... di naskah. Naskah dibaca apa adanya dari berkas (ditulis tangan).
ComfyUI: --url, atau $COMFY_URL, bawaan http://127.0.0.1:8188 (terowongan: ssh -N -L 8188:localhost:18188 pod).
Galat = keluar dengan kode bukan 0 dan baris "GAGAL ..." / "DITOLAK ...". Berhasil = baris "JADI <berkas>".
--kering <berkas>: tulis graf ke berkas itu tanpa mengirim (acuan tetap diunggah dan pod tetap diperiksa).
"""
import argparse, hashlib, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request, uuid, re

# Nol kata negatif di prompt H3, termasuk soal kamera (aturan user 27 Nov 2026: "no zoom" itu pasti zoom; kata yang disebut
# justru dipanggil). Dialog di dalam <d>...</d> dikecualikan karena itu ucapan tokoh.
NEGATIF = re.compile(r"\b(no|not|never|nothing|nobody|none|neither|nor|nowhere|no-one|without|avoid|cannot|\w+n['’]t)\b", re.I)


def cek_negatif(teks):
    bersih = re.sub(r"<d>.*?</d>", " ", teks, flags=re.S)
    neg = sorted({m.group(0).lower() for m in NEGATIF.finditer(bersih)})
    if neg:
        sys.exit(f"DITOLAK: prompt memuat kata negatif {neg}. Tulis semuanya dalam bentuk positif, termasuk kamera "
                 "(mis. 'the frame stays exactly the same from the first frame to the last frame'). Kata yang disebut justru dipanggil.")

GRAF = pathlib.Path(__file__).resolve().parent / "graf-ultra.json"
N_UNET, N_SAGE, N_TURBO, N_REF2V, N_SAMPLER = "192", "58", "53", "265", "332"
N_NOISE, N_DURASI, N_SIMPAN, N_ACUAN0, N_TEXT = "256", "259", "264", "51", "263"
WAJIB_MODEL = {
    "UNETLoader": ("unet_name", ["Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors"]),
    "LoraLoaderModelOnly": ("lora_name", ["minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors"]),
    "CLIPLoader": ("clip_name", ["qwen3vl_32b_minimax_h3_int8_convrot.safetensors"]),
    "VAELoader": ("vae_name", ["Minimax/minimax_h3_video_vae_fp16.safetensors", "minimax_h3_audio_vae_fp32.safetensors"]),
}
WAJIB_NODE = ("MiniMaxH3ReferenceToVideo", "MiniMaxH3AudioLatentControlT8", "MiniMaxH3DualClockSamplerT8",
              "VHS_VideoCombine", "ComfyMathExpression", "LoadAudio")
NODE_SAGE = "MiniMaxH3MemoryEfficientSageAttentionPatch"   # dilewati dengan --tanpa-sage
PASANG = "Jalankan alat/pasang-pod.sh di pod (§6), tunggu PASANG-SELESAI, lalu restart ComfyUI"


def ukuran(mp, rasio):
    a, b = (int(x) for x in rasio.split(":"))
    k = (mp * 1e6 / (a * b)) ** 0.5
    return max(16, round(a * k / 16) * 16), max(16, round(b * k / 16) * 16)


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


def cek_pod(info, sage=True):
    """Gerbang sebelum GPU: semua node dan berkas model resep ini ada di pod."""
    kurang = [n for n in WAJIB_NODE + ((NODE_SAGE,) if sage else ()) if n not in info]
    if kurang:
        sys.exit(f"DITOLAK: node belum terbaca di pod: {', '.join(kurang)}. "
                 f"(SageAttention gagal dipasang? kirim ulang dengan --tanpa-sage, ±2x lebih lambat.) {PASANG}")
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


def main():
    p = argparse.ArgumentParser()
    p.add_argument("naskah"); p.add_argument("acuan", nargs="+")
    p.add_argument("--kunci", required=True, help="potongan lagu untuk shot ini (wav), dari siapkan.py")
    p.add_argument("--frame", type=int, required=True, help="jumlah frame shot (n mod 17 == 5), dari rujukan/frame.txt")
    p.add_argument("--mp", type=float, default=1.5)
    p.add_argument("--rasio", default="16:9")
    p.add_argument("--seed", type=int, default=817)
    p.add_argument("--langkah", type=int, default=6)
    p.add_argument("--kuat-kunci", type=float, default=0.35, help="strength T8 lock (resep: 0.35)")
    p.add_argument("--tanpa-sage", action="store_true", help="lewati patch SageAttention (kalau sage gagal dipasang; ±2x lebih lambat)")
    p.add_argument("--kering", default="", help="tulis graf ke berkas ini tanpa mengirim (untuk memeriksa)")
    p.add_argument("--url", default=os.environ.get("COMFY_URL", "http://127.0.0.1:8188"))
    p.add_argument("--keluar", required=True)
    p.add_argument("--batas-menit", type=float, default=40, help="anggap macet kalau belum selesai sesudah sekian menit")
    a = p.parse_args()
    if a.frame % 17 != 5:
        sys.exit(f"GAGAL --frame {a.frame}: harus n mod 17 == 5 (mis. 73, 90, 107, 124, 141)")
    for f in [a.naskah, a.kunci] + a.acuan:
        if not pathlib.Path(f).is_file():
            sys.exit(f"DITOLAK: berkas tidak ada: {f}")
    if not 1 <= len(a.acuan) <= 9:
        sys.exit("DITOLAK: acuan 1 sampai 9 gambar, urut sesuai <Picture 1..N> (Picture 1 = plat lokasi)")
    api = a.url.rstrip("/")

    def minta(path, data=None, jenis="application/json", batas=180):
        r = urllib.request.Request(api + path, data=data, headers={"Content-Type": jenis} if data else {})
        try:
            with urllib.request.urlopen(r, timeout=batas) as f:
                return f.read()
        except urllib.error.HTTPError as e:
            sys.exit(f"GAGAL ComfyUI menolak {path} ({e.code}): " + e.read().decode(errors="replace")[:3000])
        except urllib.error.URLError as e:
            sys.exit(f"GAGAL menghubungi {api}{path}: {e.reason}  (cek terowongan SSH ke pod)")

    def unggah(fp):
        # nama unggahan = sidik isi (md5): berkas baru tidak pernah tertukar dengan berkas lama yang namanya sama
        fp = pathlib.Path(fp); isi = fp.read_bytes()
        nm = hashlib.md5(isi).hexdigest()[:16] + fp.suffix.lower()
        b = "b" + uuid.uuid4().hex
        body = (f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{nm}"\r\n'
                f'Content-Type: application/octet-stream\r\n\r\n').encode() + isi + \
               (f'\r\n--{b}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n--{b}--\r\n').encode()
        d = json.loads(minta("/upload/image", body, "multipart/form-data; boundary=" + b, 600))
        return "/".join(x for x in [d.get("subfolder", ""), d["name"]] if x)

    # --- gerbang pod: node Ultra, UNET Singularity, LoRA turbo, encoder Qwen, VAE (sebelum ada yang diunggah) ---
    naskah = pathlib.Path(a.naskah).read_text(encoding="utf-8")
    cek_negatif(naskah)
    cek_pod(json.loads(minta("/object_info", batas=120)), sage=not a.tanpa_sage)

    # --- isi graf ---
    g = json.loads(GRAF.read_text())
    for i in range(1, len(a.acuan) + 1):
        if f"<Picture {i}>" not in naskah:
            print(f"PERINGATAN: naskah tidak menyebut <Picture {i}> ({a.acuan[i-1]})", flush=True)
    g[N_REF2V]["inputs"]["prompt"] = naskah
    g.pop(N_TEXT, None)
    g[N_ACUAN0]["inputs"]["image"] = unggah(a.acuan[0])
    for i, f in enumerate(a.acuan[1:], start=1):
        nid = f"97{i:02d}"
        g[nid] = {"class_type": "LoadImage", "inputs": {"image": unggah(f), "upload": "image"}}
        g[N_REF2V]["inputs"][f"ref_images.ref_image_{i}"] = [nid, 0]
    # lagu: jadi <Audio 1> sekaligus dikunci (T8 lock) -> audio keluaran = lagu ini, bibir digerakkan olehnya
    au = unggah(a.kunci)
    g["8001"] = {"class_type": "LoadAudio", "inputs": {"audio": au}}
    g[N_REF2V]["inputs"]["ref_audios.ref_audio_0"] = ["8001", 0]
    g["8901"] = {"class_type": "LoadAudio", "inputs": {"audio": au}}
    g["710"] = {"class_type": "MiniMaxH3AudioLatentControlT8", "inputs": {
        "av_latent": [N_REF2V, 1], "source_audio": ["8901", 0], "audio_vae": ["37", 0], "mode": "lock", "strength": a.kuat_kunci}}
    g[N_SAMPLER]["inputs"]["av_latent"] = ["710", 0]
    g["226"]["inputs"]["latent_image"] = ["710", 0]
    g[N_SIMPAN]["inputs"]["audio"] = ["710", 1]
    g.pop("254", None)

    if a.tanpa_sage:
        g[N_TURBO]["inputs"]["model"] = [N_UNET, 0]; g.pop(N_SAGE, None)
    w, h = ukuran(a.mp, a.rasio)
    g[N_REF2V]["inputs"]["width"], g[N_REF2V]["inputs"]["height"] = w, h
    g.pop("252", None)   # ResolutionSelector tidak dipakai lagi (ukuran diisi langsung)
    g[N_DURASI]["inputs"]["value"] = a.frame / 24
    g[N_SAMPLER]["inputs"]["steps"] = a.langkah
    g[N_NOISE]["inputs"]["noise_seed"] = a.seed
    g[N_SIMPAN]["inputs"]["filename_prefix"] = "lipsync/" + pathlib.Path(a.keluar).stem
    if a.kering:
        pathlib.Path(a.kering).write_text(json.dumps(g, indent=1))
        sys.exit(f"KERING: graf ditulis ke {a.kering}, tidak dikirim")
    print(f"  {pathlib.Path(a.naskah).name}: {w}x{h} ({w*h/1e6:.2f} MP) · {a.frame} frame · {len(a.acuan)} acuan · seed {a.seed}", flush=True)
    r = json.loads(minta("/prompt", json.dumps({"prompt": g, "client_id": uuid.uuid4().hex}).encode()))
    pid = r.get("prompt_id")
    if not pid or r.get("node_errors"):
        sys.exit("GAGAL node_errors: " + json.dumps(r.get("node_errors"))[:3000])
    print("  prompt_id", pid, flush=True)

    t0 = time.time()
    while True:
        try:
            h = json.loads(minta("/history/" + pid, batas=30)).get(pid)
        except (Exception, SystemExit):
            h = None
        if h and h.get("status", {}).get("status_str") in ("success", "error"):
            break
        if time.time() - t0 > a.batas_menit * 60:
            sys.exit(f"GAGAL belum selesai sesudah {a.batas_menit:.0f} menit (cek antrean: curl {api}/queue). prompt_id {pid}")
        time.sleep(8)
    st = h["status"]
    if st["status_str"] != "success":
        for m in st.get("messages", []):
            if m[0] == "execution_error":
                print("  GALAT:", m[1].get("node_type"), str(m[1].get("exception_message", ""))[:800])
        sys.exit("GAGAL render error")
    ts = {m[0]: m[1].get("timestamp", 0) for m in st.get("messages", [])}
    for o in h["outputs"].values():
        for f in o.get("gifs", []) + o.get("videos", []):
            if f["filename"].endswith(".mp4"):
                q = "/view?" + urllib.parse.urlencode({"filename": f["filename"], "subfolder": f.get("subfolder", ""), "type": f.get("type", "output")})
                pathlib.Path(a.keluar).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(a.keluar).write_bytes(minta(q, batas=600))
                print(f"  JADI {a.keluar} · eksekusi {(ts.get('execution_success', 0) - ts.get('execution_start', 0)) / 1000:.1f} dtk")
                return
    sys.exit("GAGAL tidak ada video keluaran")


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/graf-ultra.json>>>
{
 "36": {
  "inputs": {
   "vae_name": "Minimax/minimax_h3_video_vae_fp16.safetensors"
  },
  "class_type": "VAELoader",
  "_meta": {
   "title": "Load VAE"
  }
 },
 "37": {
  "inputs": {
   "vae_name": "minimax_h3_audio_vae_fp32.safetensors"
  },
  "class_type": "VAELoader",
  "_meta": {
   "title": "Load VAE"
  }
 },
 "38": {
  "inputs": {
   "clip_name": "qwen3vl_32b_minimax_h3_int8_convrot.safetensors",
   "type": "minimax",
   "device": "default"
  },
  "class_type": "CLIPLoader",
  "_meta": {
   "title": "Load CLIP"
  }
 },
 "254": {
  "inputs": {
   "samples": [
    "226",
    1
   ],
   "vae": [
    "37",
    0
   ]
  },
  "class_type": "VAEDecodeAudio",
  "_meta": {
   "title": "VAE Decode Audio"
  }
 },
 "253": {
  "inputs": {
   "samples": [
    "226",
    1
   ],
   "vae": [
    "36",
    0
   ]
  },
  "class_type": "VAEDecode",
  "_meta": {
   "title": "VAE Decode"
  }
 },
 "265": {
  "inputs": {
   "ref_image_size": "max",
   "clip": [
    "38",
    0
   ],
   "prompt": [
    "263",
    0
   ],
   "width": [
    "252",
    0
   ],
   "height": [
    "252",
    1
   ],
   "length": [
    "250",
    1
   ],
   "vae": [
    "36",
    0
   ],
   "audio_vae": [
    "37",
    0
   ],
   "ref_images.ref_image_0": [
    "51",
    0
   ]
  },
  "class_type": "MiniMaxH3ReferenceToVideo",
  "_meta": {
   "title": "MiniMax H3 Reference to Video"
  }
 },
 "250": {
  "inputs": {
   "expression": "max(5, round(a * 24)) + (5 - (max(5, round(a * 24)) % 17)) % 17",
   "values.a": [
    "259",
    0
   ]
  },
  "class_type": "ComfyMathExpression",
  "_meta": {
   "title": "Math Expression"
  }
 },
 "226": {
  "inputs": {
   "noise": [
    "256",
    0
   ],
   "guider": [
    "223",
    0
   ],
   "sampler": [
    "332",
    1
   ],
   "sigmas": [
    "332",
    2
   ],
   "latent_image": [
    "265",
    1
   ]
  },
  "class_type": "SamplerCustomAdvanced",
  "_meta": {
   "title": "SamplerCustomAdvanced"
  }
 },
 "223": {
  "inputs": {
   "model": [
    "332",
    0
   ],
   "conditioning": [
    "265",
    0
   ]
  },
  "class_type": "BasicGuider",
  "_meta": {
   "title": "Basic Guider"
  }
 },
 "256": {
  "inputs": {
   "noise_seed": 117230014615860
  },
  "class_type": "RandomNoise",
  "_meta": {
   "title": "RandomNoise"
  }
 },
 "192": {
  "inputs": {
   "unet_name": "Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors",
   "weight_dtype": "default"
  },
  "class_type": "UNETLoader",
  "_meta": {
   "title": "Load Diffusion Model"
  }
 },
 "58": {
  "inputs": {
   "model": [
    "192",
    0
   ]
  },
  "class_type": "MiniMaxH3MemoryEfficientSageAttentionPatch",
  "_meta": {
   "title": "MiniMax H3 Memory Efficient Sage Attention Patch"
  }
 },
 "264": {
  "inputs": {
   "frame_rate": 24,
   "loop_count": 0,
   "filename_prefix": "PM_H3_UltraSpeed",
   "format": "video/h264-mp4",
   "pingpong": false,
   "save_output": true,
   "images": [
    "253",
    0
   ],
   "audio": [
    "254",
    0
   ],
   "pix_fmt": "yuv420p",
   "crf": 19,
   "save_metadata": true,
   "trim_to_audio": false
  },
  "class_type": "VHS_VideoCombine",
  "_meta": {
   "title": "Video Combine 🎥🅥🅗🅢"
  }
 },
 "53": {
  "inputs": {
   "lora_name": "minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors",
   "strength_model": 1,
   "model": [
    "58",
    0
   ]
  },
  "class_type": "LoraLoaderModelOnly",
  "_meta": {
   "title": "Load LoRA"
  }
 },
 "252": {
  "inputs": {
   "aspect_ratio": "16:9 (Widescreen)",
   "megapixels": 1.0,
   "multiple": 24
  },
  "class_type": "ResolutionSelector",
  "_meta": {
   "title": "Resolution - keep megapixels at 1.0"
  }
 },
 "263": {
  "inputs": {
   "text": "TYPE THE PROMPT HERE:\n\n"
  },
  "class_type": "Text",
  "_meta": {
   "title": "Text"
  }
 },
 "51": {
  "inputs": {
   "image": "acuan.png"
  },
  "class_type": "LoadImage",
  "_meta": {
   "title": "Load Image"
  }
 },
 "259": {
  "inputs": {
   "value": 2
  },
  "class_type": "PrimitiveFloat",
  "_meta": {
   "title": "Video Duration (sec)"
  }
 },
 "332": {
  "inputs": {
   "steps": 6,
   "shift_video": 12.0,
   "shift_audio": 3.0,
   "sampler_name": "dual_clock_euler",
   "scheduler": "beta",
   "model": [
    "53",
    0
   ],
   "av_latent": [
    "265",
    1
   ]
  },
  "class_type": "MiniMaxH3DualClockSamplerT8",
  "_meta": {
   "title": "* SET YOUR STEPS HERE - Dual Clock (steps / shift_audio)"
  }
 }
}
<<<AKHIR>>>

<<<BERKAS alat/siapkan.py>>>
#!/usr/bin/env python3
"""Siapkan audio kunci dan jumlah frame per shot dari potong.txt. Jalankan dari folder proyek:  python3 alat/siapkan.py .

potong.txt:
    baris 1 = berkas sumber lagu (audio saja, atau video musik yang boleh kamu pakai)
    baris 2 = detik potongan absolut: awal shot 1, awal shot 2, ..., akhir shot terakhir
render.txt "maksframe 141" = batas frame per shot (bawaan 141 = 5,875 dtk; terbukti di resep ini).
Hasil:
    audio/kunci/sNN.wav   potongan lagu sepanjang n frame (48 kHz stereo) -> <Audio 1> + kunci T8 shot itu
    rujukan/frame.txt     sNN mulai panjang n_frame   (n mod 17 == 5, syarat H3)
    rujukan/lembar.jpg    bingkai tengah tiap shot (hanya kalau sumbernya video)
"""
import pathlib, subprocess, sys

d = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
src, potong = [x.strip() for x in (d / "potong.txt").read_text().splitlines()[:2]]
src = str((d / src).expanduser()) if not src.startswith(("/", "~")) else str(pathlib.Path(src).expanduser())
c = [float(x) for x in potong.split()]
MAKS = 141
rt = d / "render.txt"
if rt.exists():
    for ln in rt.read_text().splitlines():
        if ln.startswith("maksframe "): MAKS = int(ln.split()[1])
ada_video = bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_type",
                                 "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
(d / "audio/kunci").mkdir(parents=True, exist_ok=True); (d / "rujukan").mkdir(exist_ok=True)


def nfr(L):
    n = max(5, round(L * 24)); n = n + (5 - (n % 17)) % 17
    while n > MAKS: n -= 17
    return n


baris = []
for i in range(len(c) - 1):
    s, e = c[i], c[i + 1]; L = e - s; n = nfr(L); nm = f"s{i+1:02d}"
    if n / 24 < L - 0.05:
        print(f"PERINGATAN {nm}: shot {L:.2f} dtk lebih panjang dari {n} frame ({n/24:.2f} dtk); ujungnya ditahan saat rakit. Pecah shot ini?")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{n/24:.4f}", "-i", src, "-vn", "-ar", "48000", "-ac", "2",
                    str(d / f"audio/kunci/{nm}.wav")], check=True)
    baris.append(f"{nm} {s:.2f} {L:.2f} {n}")
(d / "rujukan/frame.txt").write_text("\n".join(baris) + "\n")
if ada_video:
    k = len(c) - 1; masuk = []; f = []
    for i in range(k):
        masuk += ["-ss", f"{(c[i] + c[i + 1]) / 2:.3f}", "-i", src]
        f.append(f"[{i}:v]scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2[v{i}]")
    lay = "|".join(f"{(i % 4) * 480}_{(i // 4) * 270}" for i in range(k))
    fc = ";".join(f) + ";" + "".join(f"[v{i}]" for i in range(k)) + f"xstack=inputs={k}:layout={lay}:fill=black[o]" if k > 1 else f[0].replace("[v0]", "[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *masuk, "-filter_complex", fc, "-map", "[o]", "-frames:v", "1", "-q:v", "4",
                    str(d / "rujukan/lembar.jpg")], check=True)
print("\n".join(baris)); print("total", f"{c[-1]-c[0]:.2f}", "dtk,", sum(int(b.split()[3]) for b in baris), "frame render")
<<<AKHIR>>>

<<<BERKAS alat/render.sh>>>
#!/bin/bash
# render.sh: render semua shot (atau shot yang disebut) satu per satu, BERHENTI di shot gagal pertama.
#   alat/render.sh                 # semua shot di render.txt yang belum ada di plat/
#   alat/render.sh s05             # satu shot saja (mis. ulang s05: hapus/ganti nama plat/s05-a.mp4 dulu)
#   KIRIM_OPSI="--tanpa-sage" alat/render.sh   # opsi tambahan untuk tiap kirim.py (mis. --tanpa-sage di versi kualitas)
# Dijalankan dari folder proyek. Membaca render.txt (satu baris per shot: sNN <MP> <acuan1> <acuan2> ...; acuan di kit/,
# urutan = <Picture 1..N>), rujukan/frame.txt (jumlah frame per shot, dari siapkan.py) dan audio/kunci/sNN.wav.
# ComfyUI: $COMFY_URL atau bawaan http://127.0.0.1:8188 (terowongan: ssh -N -L 8188:localhost:18188 pod).
set -u
cd "$(dirname "$0")/.." || exit 1
RS=$(awk '$1=="rasio"{print $2}' render.txt); RS=${RS:-16:9}
SD=$(awk '$1=="seed"{print $2}' render.txt); SD=${SD:-817}
mkdir -p plat
[ $# -gt 0 ] || set -- $(awk '$1 ~ /^s[0-9]+$/{print $1}' render.txt)
for s in "$@"; do
  o=plat/$s-a.mp4; [ -f "$o" ] && { echo "$s: sudah ada ($o), dilewati"; continue; }
  read -r -a b <<< "$(awk -v s="$s" '$1==s' render.txt)"
  [ ${#b[@]} -ge 3 ] || { echo "GAGAL $s: tidak ada di render.txt"; exit 1; }
  ac=(); for x in "${b[@]:2}"; do ac+=("kit/$x"); done
  n=$(awk -v s="$s" '$1==s{print $4}' rujukan/frame.txt)
  [ -n "$n" ] || { echo "GAGAL $s: tidak ada di rujukan/frame.txt (jalankan siapkan.py dulu)"; exit 1; }
  echo "$s: ${b[1]} MP · $n frame · acuan: ${ac[*]}"
  python3 alat/kirim.py "naskah/$s.txt" "${ac[@]}" --kunci "audio/kunci/$s.wav" --frame "$n" --mp "${b[1]}" \
    --rasio "$RS" --seed "$SD${s#s}" --keluar "$o" ${KIRIM_OPSI:-} > "plat/$s-a.log" 2>&1
  r=$?; tail -n 1 "plat/$s-a.log"
  [ $r -eq 0 ] && [ -f "$o" ] || { echo "GAGAL $s (lihat plat/$s-a.log). Render berhenti."; exit 1; }
done
echo RENDER-SELESAI
<<<AKHIR>>>

<<<BERKAS alat/rakit.py>>>
#!/usr/bin/env python3
"""Rakit video lipsync dari plat/sNN-a.mp4. Jalankan dari folder proyek:  python3 alat/rakit.py . <nama>

Tiap shot dipotong tepat sepanjang shot di potong.txt (frame bulat 24 fps) dan disambung (concat demuxer, satu per satu),
lagu dari sumber ditempel UTUH dari awal segmen (bukan audio per shot, supaya sambungan audio tidak terdengar),
lalu pudar keluar 0,8 dtk. Kalau sumbernya video musik dan render.txt TIDAK berisi "tanpawarna", warna tiap shot
disamakan ke shot yang sama di sumber (alat/warna-mv.py) dan dibuat video banding berdampingan.
Encode: h264_nvenc kalau ada GPU NVIDIA di laptop, kalau tidak libx264. Angka cek ditulis ke cek/angka.txt.
Hasil: jadi/<nama>.mp4 (1920x1080 untuk 16:9, 1080x1920 untuk 9:16).
"""
import math, pathlib, re, struct, subprocess, sys

d = pathlib.Path(sys.argv[1]).resolve(); nama = sys.argv[2]
src, potong = [x.strip() for x in (d / "potong.txt").read_text().splitlines()[:2]]
src = str((d / src).expanduser()) if not src.startswith(("/", "~")) else str(pathlib.Path(src).expanduser())
c = [float(x) for x in potong.split()]
tanpawarna = False; tegak = False; FPS = 24
for ln in (d / "render.txt").read_text().splitlines():
    if ln.startswith("tanpawarna"): tanpawarna = True
    if ln.startswith("rasio 9:16"): tegak = True
W, H = (1080, 1920) if tegak else (1920, 1080)
ada_video = bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_type",
                                 "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
nv = "h264_nvenc" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
ENC = ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "17"] if nv else ["-c:v", "libx264", "-crf", "16", "-preset", "medium"]
T = d / "jadi/_kerja"; T.mkdir(parents=True, exist_ok=True); (d / "cek").mkdir(exist_ok=True)


def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], text=True))


ns = []; daftar = []
for i in range(len(c) - 1):
    s = f"s{i+1:02d}"; n = round((c[i + 1] - c[i]) * FPS); ns.append(n)
    ff("-i", str(d / f"plat/{s}-a.mp4"), "-vf", f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=1,"
       f"trim=end_frame={n},setpts=PTS-STARTPTS", "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(FPS), str(T / f"{s}.mp4"))
    daftar.append(f"file '{T / (s + '.mp4')}'")
(T / "daftar.txt").write_text("\n".join(daftar) + "\n")
ff("-f", "concat", "-safe", "0", "-i", str(T / "daftar.txt"), "-c", "copy", str(T / "sambung.mp4"))
D = sum(ns) / FPS
pakai = T / "sambung.mp4"
if ada_video and not tanpawarna:
    ff("-ss", f"{c[0]:.3f}", "-t", f"{D:.4f}", "-i", src, "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}",
       "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(FPS), str(T / "ruj.mp4"))
    o = subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parent / "warna-mv.py"), str(T / "sambung.mp4"), str(T / "ruj.mp4"), "0",
                        str(T / "poles.mp4"), *[f"{n/FPS:.5f}" for n in ns], "--fps", str(FPS)], capture_output=True, text=True, check=True).stdout
    (d / "cek/warna-mv.txt").write_text(o); pakai = T / "poles.mp4"
ff("-ss", f"{c[0]:.3f}", "-t", f"{D:.4f}", "-i", src, "-vn", "-ar", "48000", "-ac", "2", str(T / "lagu.wav"))
jadi = d / f"jadi/{nama}.mp4"
ff("-i", str(pakai), "-i", str(T / "lagu.wav"), "-map", "0:v:0", "-map", "1:a:0",
   "-vf", f"setsar=1,fade=t=out:st={D-0.8:.3f}:d=0.8", "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st={D-1.0:.3f}:d=1.0",
   *ENC, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-map_metadata", "-1", "-movflags", "+faststart", str(jadi))
if ada_video:
    ff("-ss", f"{c[0]:.3f}", "-t", f"{D:.4f}", "-i", src, "-i", str(jadi), "-filter_complex",
       f"[0:v]fps={FPS},scale={W//2}:{H//2}:force_original_aspect_ratio=increase,crop={W//2}:{H//2},setsar=1[a];[1:v]scale={W//2}:{H//2},setsar=1[b];[a][b]hstack[v]",
       "-map", "[v]", "-map", "1:a:0", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", f"{D:.4f}", str(d / f"jadi/{nama}-banding.mp4"))

# ---- cek angka
L = [f"{nama}: {dur(jadi):.3f} dtk (target {D:.3f}), {sum(ns)} frame, {len(ns)} shot"]
fz = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(jadi), "-vf", "freezedetect=n=0.001:d=0.25", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
L.append("beku (>=0,25 dtk) mulai di: " + (", ".join(re.findall(r"freeze_start: ([0-9.]+)", fz)) or "tidak ada"))
ln = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(jadi), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[0-9.]+) LUFS", ln); P = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", ln)
L.append(f"audio {I[-1] if I else '?'} LUFS, puncak {P[-1] if P else '?'} dBTP")


def pcm(p, ss=None):
    a = ["ffmpeg", "-v", "error", "-y"] + (["-ss", f"{ss:.3f}", "-t", f"{D:.4f}"] if ss is not None else []) + ["-i", str(p), "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"]
    b = subprocess.run(a, capture_output=True).stdout; return struct.unpack(f"<{len(b)//2}h", b)


x = pcm(jadi); y = pcm(src, c[0]); best = (-2, 0)
def kor(lag):
    n = min(len(x), len(y)) - abs(lag) - 1; a = x[max(0, lag):max(0, lag) + n:4]; b = y[max(0, -lag):max(0, -lag) + n:4]
    sa = math.sqrt(sum(v * v for v in a)); sb = math.sqrt(sum(v * v for v in b)); return sum(p * q for p, q in zip(a, b)) / (sa * sb + 1e-9)
for lag in range(-400, 401, 8):
    k = kor(lag)
    if k > best[0]: best = (k, lag)
L.append(f"korelasi audio ke lagu sumber {best[0]:.4f} pada geseran {best[1]/8:.0f} ms (patokan resep: >0,99 pada 0 ms)")
L.append(f"hasil: jadi/{nama}.mp4" + (f"  |  banding: jadi/{nama}-banding.mp4" if ada_video else ""))
(d / "cek/angka.txt").write_text("\n".join(L) + "\n"); print("\n".join(L))
<<<AKHIR>>>

<<<BERKAS alat/warna-mv.py>>>
#!/usr/bin/env python3
"""Samakan warna tiap shot ke shot yang sama di video rujukan (8 Okt 2026, Raindance: "jangan terlalu kuning, biar kayak aslinya biru").

    python3 warna-mv.py <masuk.mp4> <rujukan.mp4> <mulai-rujukan-dtk> <keluar.mp4> <dtk-shot-1> <dtk-shot-2> ... [--terang 0.5]

Per shot: rata-rata Y/U/V masukan vs rujukan (rujukan di-crop tengah ke rasio masukan) diukur, lalu lutyuv:
U dan V digeser ke rujukan (kuning→biru, maks ±10), Y dikali sebagian (--terang 0..1, bawaan 0.5 = setengah jalan),
supaya tidak ikut segelap rujukan. Shot dipotong per frame, dikoreksi, disambung lagi (24 fps, crf 14).
"""
import subprocess, sys, tempfile, pathlib

a = sys.argv[1:]
terang = 0.5
if "--terang" in a:
    i = a.index("--terang"); terang = float(a[i + 1]); del a[i:i + 2]
seperti = {}   # --seperti 10=6,11=6 : shot 10 dan 11 memakai koreksi shot 6 (shot buatan sendiri yang tidak ada padanannya di rujukan)
if "--seperti" in a:
    i = a.index("--seperti"); seperti = {int(x.split("=")[0]): int(x.split("=")[1]) for x in a[i + 1].split(",")}; del a[i:i + 2]
FPS = 24   # --fps 60 : masukan dan keluaran 60 fps (13 Okt 2026, render H3 langsung 60 fps)
if "--fps" in a:
    i = a.index("--fps"); FPS = int(a[i + 1]); del a[i:i + 2]
hasil = {}
masuk, ruj, mulai, keluar, *dtk = a
mulai = float(mulai); dtk = [float(x) for x in dtk]
w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                          "-of", "csv=p=0", masuk], text=True).strip().split(","))


def rata(fp, ss, t, crop=None):
    vf = (f"crop=ih*{w}/{h}:ih," if crop else "") + "fps=6,scale=64:48,signalstats,metadata=print:file=-"
    o = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(t), "-i", fp, "-vf", vf, "-f", "null", "-"],
                       capture_output=True, text=True).stdout
    v = {"YAVG": [], "UAVG": [], "VAVG": []}
    for ln in o.splitlines():
        for k in v:
            if f".{k}=" in ln:
                v[k].append(float(ln.split("=")[1]))
    return [sum(v[k]) / len(v[k]) for k in ("YAVG", "UAVG", "VAVG")]


tmp = pathlib.Path(tempfile.mkdtemp())
# lintasan 1: ukur tiap shot; lintasan 2: terapkan (supaya --seperti boleh menunjuk shot SESUDAHNYA, mis. 1=2)
ukur, t0 = [], 0.0
for i, d in enumerate(dtk):
    ym, um, vm = rata(masuk, t0, d)
    yr, ur, vr = rata(ruj, mulai + t0, d, crop=True)
    g = 1 + terang * (yr / ym - 1)
    # geser chroma dibatasi ±10: +13 di pasir senja (shot 03) membuat pasir ungu
    du, dv = max(-10, min(10, ur - um)), max(-10, min(10, vr - vm))
    hasil[i + 1] = (g, du, dv); ukur.append((ym, um, vm, yr, ur, vr))
    t0 += round(d * FPS) / FPS
daftar, t0 = [], 0.0
for i, d in enumerate(dtk):
    n = round(d * FPS)
    ym, um, vm, yr, ur, vr = ukur[i]
    g, du, dv = hasil[seperti.get(i + 1, i + 1)]
    print(f"shot {i + 1:02d}: masuk Y{ym:.0f} U{um:.1f} V{vm:.1f} · rujukan Y{yr:.0f} U{ur:.1f} V{vr:.1f} · Y×{g:.3f} U{du:+.1f} V{dv:+.1f}"
          + (f" (seperti shot {seperti[i + 1]})" if i + 1 in seperti else ""), flush=True)
    o = tmp / f"{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", masuk, "-vf",
                    f"trim=start_frame={round(t0 * FPS)}:end_frame={round(t0 * FPS) + n},setpts=PTS-STARTPTS,"
                    f"lutyuv=y='clip(val*{g:.4f},0,255)':u='clip(val+{du:.2f},0,255)':v='clip(val+{dv:.2f},0,255)'",
                    "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(FPS), str(o)], check=True)
    daftar.append(f"file '{o}'")
    t0 += n / FPS
(tmp / "d.txt").write_text("\n".join(daftar) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "d.txt"), "-c", "copy", keluar], check=True)
print("JADI", keluar)
<<<AKHIR>>>

<<<BERKAS templat/potong.txt>>>
sumber/lagu.mp4
27.00 31.00 34.90 38.40 44.05 49.90 52.30 55.10 59.40
<<<AKHIR>>>

<<<BERKAS templat/render.txt>>>
rasio 16:9
seed 817
maksframe 141
s01 1.5 plat.png karakter-pria.png karakter-wanita.png
s02 1.5 plat.png karakter-pria.png wajah-pria.png karakter-wanita.png wajah-wanita.png
s03 1.5 plat.png karakter-pria.png wajah-pria.png
s04 1.5 plat.png karakter-pria.png wajah-pria.png karakter-wanita.png wajah-wanita.png
s05 1.5 plat.png karakter-pria.png wajah-pria.png
s06 1.5 plat.png karakter-wanita.png wajah-wanita.png
s07 1.5 plat.png karakter-pria.png wajah-pria.png
s08 1.5 plat.png karakter-pria.png wajah-pria.png karakter-wanita.png wajah-wanita.png
<<<AKHIR>>>

<<<BERKAS templat/kit/karakter-pria.txt>>>
Make one vertical 2:3 real full-body photograph, from the top of his hair to his boots, of the man in the first attached photo: exactly the same face, eyes, eyebrows, nose, mouth, thin moustache and small chin beard, and the same thick, messy black hair falling over his forehead, kept exactly, not beautified, instantly recognisable; use the first attached photo only for his face, hair and identity, and the second attached photo only for his slim body and his height of 168 cm. He is a slim Indonesian man of about 38 with light-brown skin with visible pores.

He is dressed for a cold, wet early morning on a beach: a dark olive-green waterproof rain anorak that reaches his hips, zipped up to the chest, with a hood that hangs down behind his neck, the fabric matte and a little damp; loose black waterproof trousers; dark brown walking boots. His hair is a little damp. He wears no hat and no glasses.

He stands relaxed alone on a plain grey floor against a plain off-white wall, soft even daylight, his hands loose at his sides, looking slightly off to the side with a calm, open expression, lips closed, his whole body in frame with his boots near the bottom edge. Real photograph, real waterproof fabric with creases, not a model, not plastic. No text, no logo, no watermark.
<<<AKHIR>>>

<<<BERKAS templat/kit/karakter-wanita.txt>>>
Make one vertical 2:3 real full-body photograph, from the top of her head to her boots, of the woman in the first attached photo: exactly the same face, eyes, eyebrows, nose, lips, skin tone and the same long dark-brown hair falling loose past her shoulders, kept exactly, instantly recognisable; use the first attached photo only for her face, hair and identity, and the second attached photo only for her slim, petite body and her height of 153 cm. She is a slim, petite Indonesian woman of about 30 with warm light skin with visible pores.

She is dressed for a cold, wet early morning on a beach, modest and warm: a mustard-yellow waterproof raincoat that reaches the middle of her thighs, zipped up to her chin, with long sleeves and a hood that hangs down behind her neck; under it a cream knitted turtleneck that shows at her neck; loose dark-navy trousers that reach her ankles; dark brown walking boots. Her long hair is loose and a little damp.

She stands relaxed alone on a plain grey floor against a plain off-white wall, soft even daylight, her hands loose at her sides, looking slightly off to the side with a calm, gentle expression, lips closed, her whole body in frame with her boots near the bottom edge. Real photograph, real waterproof fabric with soft creases, not a model, not plastic. No text, no logo, no watermark.
<<<AKHIR>>>

<<<BERKAS templat/kit/plat.txt>>>
Make one landscape 16:9 real film still of a wide, empty beach just before sunrise, with no people in it, seen at eye level looking along the beach. The whole lower half of the picture is flat, wet, dark sand with long shallow ripples and thin sheets of water that reflect the sky; nothing stands on the sand. At the right the calm grey sea comes in with low, slow lines of pale foam. At the far left, very far away, a low dark line of sand dunes with grass runs to the horizon. The upper half of the picture is a heavy overcast sky.

It is the blue hour before dawn on a cold, damp morning: everything is tinted deep blue and blue-grey, the sky a little lighter than the sand, a faint paler band of light low on the horizon. The light is dim, soft and even, with no sun, no shadows and no lamps, but the sand, the sea and the dunes can all be seen clearly. A fine drizzle hangs in the air.

Real photograph from a music video shot on film, fine film grain, the horizon level and a little above the middle. No people, no footprints, no boats, no birds, no text, no watermark.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s01.txt>>>
subject_definitions:
<Subject 1> is the man: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2>: a dark olive-green waterproof rain anorak with its hood pulled up over his head, loose black waterproof trousers and dark walking boots.
<Subject 2> is his wife: the slim, petite Indonesian woman of about 30 whose whole body and clothes come from <Picture 3>: long dark-brown hair loose past her shoulders, a mustard-yellow raincoat that reaches the middle of her thighs, dark-navy trousers and dark walking boots.
<Subject 3> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand with thin sheets of water, a calm grey sea with low lines of foam at the right, a far low line of dunes at the left, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: the quiet guitar opening of a rock ballad.

summary:
[reference generation + audio reuse] A live-action music-video wide shot in 16:9 on the beach of <Subject 3> in the blue hour before dawn: far away, <Subject 1> and <Subject 2> walk hand in hand along the wet sand towards the camera, small in the frame.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his dark olive rain anorak with the hood up, black trousers and boots follow <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - her long dark hair, mustard-yellow raincoat, navy trousers and boots follow <Picture 3>.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing and pitch.
Only their bodies and clothes come from <Picture 2> and <Picture 3>; the place is always the beach of <Picture 1>. They are the only two people on the beach.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue, a fine drizzle in the air, fine film grain.
[Shot 1] A wide shot along the beach of <Subject 3>, the camera at eye height: the wet dark sand fills the lower half of the frame and the heavy blue sky the upper half, the sea at the right. Far away in the middle of the frame, small and seen whole from head to boots, <Subject 1>, the man in the dark olive rain anorak with the hood up, and <Subject 2>, the woman in the mustard-yellow raincoat, walk side by side straight towards the camera, hand in hand, she on the left and he on the right, her yellow coat the only warm colour in the blue. From the first frame they are already walking at an easy, unhurried pace, their boots splashing a little in the thin water, and they come slowly closer and larger for the whole shot. Both mouths stay closed for the whole shot. The camera moves slowly and steadily backwards in front of them for the whole shot.

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s02.txt>>>
subject_definitions:
<Subject 1> is the man: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: light-brown skin, thick messy black hair falling over his forehead, a thin moustache and a small chin beard, a dark olive-green waterproof rain anorak zipped to the chest, loose black waterproof trousers and dark walking boots. His face in the video is exactly this face.
<Subject 2> is his wife: the slim, petite Indonesian woman of about 30 whose whole body and clothes come from <Picture 4> and whose face comes from <Picture 5>: warm light skin, long dark-brown hair loose past her shoulders, a mustard-yellow raincoat zipped to her chin that reaches the middle of her thighs, a cream turtleneck at her neck, dark-navy trousers. Her face in the video is exactly this face.
<Subject 3> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam at the right, a far low line of dunes at the left, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: the quiet guitar opening of a rock ballad.

summary:
[reference generation + audio reuse] A live-action music-video full-length shot in 16:9 on the beach of <Subject 3> in the blue hour before dawn: <Subject 1> and <Subject 2> walk hand in hand towards the camera, and <Subject 1> pushes the hood of his anorak back off his head.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his face, messy black hair, moustache and chin beard follow <Picture 3> exactly and his dark olive rain anorak, black trousers and boots follow <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - her face and long dark hair follow <Picture 5> exactly and her mustard-yellow raincoat, cream turtleneck and navy trousers follow <Picture 4>. The face in <Picture 3> belongs to <Subject 1> only and the face in <Picture 5> belongs to <Subject 2> only; each keeps their own face from the first frame to the last.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing and pitch.
Only their bodies and clothes come from <Picture 2> and <Picture 4>; the place is always the beach of <Picture 1>. They are the only two people on the beach.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but their faces clearly readable, a fine drizzle in the air, damp hair and damp jackets, fine film grain.
[Shot 1] A full-length shot on the beach of <Subject 3>, the camera at chest height a few paces in front of them: <Subject 2>, the woman in the mustard-yellow raincoat, on the left and <Subject 1>, the man in the dark olive rain anorak, on the right walk side by side straight towards the camera, hand in hand, both seen whole from head to boots in the middle of the frame, the wet sand around them, the sea at the right and the heavy blue sky above. At the first frame the hood of his anorak is still up over his head. From the first frame they are already walking at an easy, unhurried pace; after a few steps he lifts his free hand, pushes the hood back off his head so that it falls behind his neck and his damp black hair is free, and runs his hand once through his hair, looking ahead into the lens. She looks sideways at him with a small smile. Both mouths stay closed for the whole shot. The camera moves steadily backwards in front of them at their walking pace for the whole shot, keeping the same distance.

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s03.txt>>>
subject_definitions:
<Subject 1> is the singer: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: light-brown skin, thick messy black hair falling over his forehead, a thin moustache and a small chin beard, a dark olive-green waterproof rain anorak zipped to the chest with its hood down behind his neck. His face in the video is exactly this face.
<Subject 2> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam, a far low line of dunes, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: a rock ballad with a man's singing voice and an acoustic guitar.

summary:
[reference generation + audio reuse] A live-action music-video medium close-up in 16:9 on the beach of <Subject 2> in the blue hour before dawn: <Subject 1> walks towards the camera and sings along to <Audio 1>, lifting his eyes to the sky and then looking straight into the lens.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his face, messy black hair, moustache and chin beard follow <Picture 3> exactly and his dark olive rain anorak follows <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, soft behind him, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing, wording, voice and pitch, and the singer's mouth is matched to it.
Only his body and clothes come from <Picture 2>; the place is always the beach of <Picture 1>.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but his face clearly readable, a fine drizzle in the air, damp hair and a damp jacket, fine film grain, real skin with visible pores.
[Shot 1] A medium close-up of <Subject 1>, the man in the dark olive rain anorak with damp black hair, from a little above his head down to his chest, in the middle of the frame, walking straight towards the camera on the beach of <Subject 2>, the horizon of the sea and the dunes behind his shoulders and the heavy blue sky behind his head. From the first frame he is already walking, his shoulders moving a little with each step, and <Subject 1> (S1) is already singing along to <Audio 1>, his lips moving to every word; on the first words he lifts his eyes to the sky above the camera, and on the long last word he brings them down and looks straight into the lens with a soft, open face. The camera moves steadily backwards in front of him at his walking pace for the whole shot, keeping the same distance.

At 00:00.160 <Subject 1> (S1) sings: <d>[English] Look at the</d>

At 00:01.960 <Subject 1> (S1) sings one long word: <d>[English] stars</d>

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s04.txt>>>
subject_definitions:
<Subject 1> is the singer: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: light-brown skin, thick messy black hair falling over his forehead, a thin moustache and a small chin beard, a dark olive-green waterproof rain anorak zipped to the chest with its hood down behind his neck. His face in the video is exactly this face.
<Subject 2> is his wife: the slim, petite Indonesian woman of about 30 whose whole body and clothes come from <Picture 4> and whose face comes from <Picture 5>: warm light skin, long dark-brown hair loose past her shoulders, a mustard-yellow raincoat zipped to her chin, a cream turtleneck at her neck. Her face in the video is exactly this face.
<Subject 3> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam, a far low line of dunes, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: a rock ballad with a man's singing voice and an acoustic guitar.

summary:
[reference generation + audio reuse] A live-action music-video medium two-shot in 16:9 on the beach of <Subject 3> in the blue hour before dawn: <Subject 1> and <Subject 2> walk towards the camera side by side, he turns his face to her and sings along to <Audio 1> to her, and she looks at him and her smile grows.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his face, messy black hair, moustache and chin beard follow <Picture 3> exactly and his dark olive rain anorak follows <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - her face and long dark hair follow <Picture 5> exactly and her mustard-yellow raincoat and cream turtleneck follow <Picture 4>. The face in <Picture 3> belongs to <Subject 1> only and the face in <Picture 5> belongs to <Subject 2> only; each keeps their own face from the first frame to the last.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, soft behind them, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing, wording, voice and pitch, and the singer's mouth is matched to it.
Only their bodies and clothes come from <Picture 2> and <Picture 4>; the place is always the beach of <Picture 1>.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but their faces clearly readable, a fine drizzle in the air, damp hair and damp jackets, fine film grain, real skin with visible pores.
[Shot 1] A medium two-shot from the waist up on the beach of <Subject 3>: <Subject 2>, the woman in the mustard-yellow raincoat, on the left half of the frame and <Subject 1>, the man in the dark olive rain anorak, on the right half walk side by side towards the camera, their shoulders close, she holding his arm with both her hands, the sea and the heavy blue sky behind them. From the first frame they are already walking at an easy pace, and <Subject 1> (S1) is already singing along to <Audio 1>, his lips moving to every word; he turns his face to her as he sings and sings the words to her, his eyebrows lifting on the long last word. <Subject 2> keeps her mouth closed, looks up at his face, and her small smile slowly grows; the wind moves a few strands of her hair across her cheek. After the last word he looks ahead again and they walk on, both smiling a little. The camera moves steadily backwards in front of them at their walking pace for the whole shot, keeping the same distance.

At 00:00.180 <Subject 1> (S1) sings: <d>[English] look how they shine for</d>

At 00:02.860 <Subject 1> (S1) sings one long word: <d>[English] you</d>

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s05.txt>>>
subject_definitions:
<Subject 1> is the singer: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: light-brown skin, thick messy black hair falling over his forehead, a thin moustache and a small chin beard, a dark olive-green waterproof rain anorak zipped to the chest with its hood down behind his neck. His face in the video is exactly this face.
<Subject 2> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam, a far low line of dunes, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: a rock ballad with a man's singing voice and an acoustic guitar.

summary:
[reference generation + audio reuse] A live-action music-video medium close-up in 16:9 on the beach of <Subject 2> in the blue hour before dawn: <Subject 1> walks towards the camera and sings along to <Audio 1> straight into the lens with feeling, closing his eyes on the long last word.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his face, messy black hair, moustache and chin beard follow <Picture 3> exactly and his dark olive rain anorak follows <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, soft behind him, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing, wording, voice and pitch, and the singer's mouth is matched to it.
Only his body and clothes come from <Picture 2>; the place is always the beach of <Picture 1>.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but his face clearly readable, a fine drizzle in the air, damp hair and a damp jacket, fine film grain, real skin with visible pores.
[Shot 1] A medium close-up of <Subject 1>, the man in the dark olive rain anorak with damp black hair, from a little above his head down to his chest, a little left of the middle of the frame, walking straight towards the camera on the beach of <Subject 2>, the sea at the right behind him and the heavy blue sky behind his head. From the first frame he is already walking, his shoulders moving a little with each step, and <Subject 1> (S1) sings along to <Audio 1> straight into the lens, his lips moving to every word, his head tilting a little to one side; on the long last word he opens his mouth wide, closes his eyes and lifts his chin, holding the note with his whole face to the last frame, both his hands down at his sides the whole time. The camera moves steadily backwards in front of him at his walking pace for the whole shot, keeping the same distance.

At 00:00.250 <Subject 1> (S1) sings: <d>[English] And everything you</d>

At 00:02.130 <Subject 1> (S1) sings: <d>[English] do</d>

At 00:03.110 <Subject 1> (S1) sings one long word and holds it to the end of the shot: <d>[English] Yeah</d>

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s06.txt>>>
subject_definitions:
<Subject 1> is the woman: the slim, petite Indonesian woman of about 30 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: warm light skin, long dark-brown hair loose past her shoulders, a mustard-yellow raincoat zipped to her chin with its hood down behind her neck, a cream turtleneck at her neck. Her face in the video is exactly this face.
<Subject 2> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam, a far low line of dunes, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: a rock ballad with a man's singing voice and an acoustic guitar.

summary:
[reference generation + audio reuse] A live-action music-video close-up in 16:9 on the beach of <Subject 2> in the blue hour before dawn: <Subject 1> walks along in her mustard-yellow raincoat, looks sideways at the man who sings beside her out of the frame and then up at the sky, with a soft smile.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - her face and long dark hair follow <Picture 3> exactly and her mustard-yellow raincoat and cream turtleneck follow <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - the same sea, far dunes and heavy sky, soft behind her, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing, wording, voice and pitch.
Only her body and clothes come from <Picture 2>; the place is always the beach of <Picture 1>. She is the only person in the frame.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but her face clearly readable, the yellow of her coat the only warm colour, a fine drizzle in the air, damp hair, fine film grain, real skin with visible pores.
[Shot 1] A close-up of <Subject 1>, the woman in the mustard-yellow raincoat with long dark hair, from a little above her head down to her chest, a little right of the middle of the frame, walking towards the camera on the beach of <Subject 2>, the sea and the heavy blue sky soft behind her. From the first frame she is already walking, her shoulders moving a little with each step, her face turned to the right edge of the frame where the man who sings walks beside her out of the frame, looking at him with a soft, quiet smile; the wind lifts a few damp strands of her hair across her cheek, she tucks them behind her ear with one hand, and then she lifts her eyes to the sky above her and her smile grows. Her mouth stays closed for the whole shot; the voice in <Audio 1> belongs to the man beside her out of the frame. The camera moves steadily backwards in front of her at her walking pace for the whole shot, keeping the same distance.

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s07.txt>>>
subject_definitions:
<Subject 1> is the singer: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: light-brown skin, thick messy black hair falling over his forehead, a thin moustache and a small chin beard, a dark olive-green waterproof rain anorak zipped to the chest with its hood down behind his neck. His face in the video is exactly this face.
<Subject 2> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam, a far low line of dunes, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: a rock ballad with a man's singing voice and an acoustic guitar.

summary:
[reference generation + audio reuse] A live-action music-video medium close-up in 16:9 on the beach of <Subject 2> in the blue hour before dawn: <Subject 1> walks towards the camera and sings along to <Audio 1> straight into the lens with a small, shy smile.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his face, messy black hair, moustache and chin beard follow <Picture 3> exactly and his dark olive rain anorak follows <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, soft behind him, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing, wording, voice and pitch, and the singer's mouth is matched to it.
Only his body and clothes come from <Picture 2>; the place is always the beach of <Picture 1>.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but his face clearly readable, a fine drizzle in the air, damp hair and a damp jacket, fine film grain, real skin with visible pores.
[Shot 1] A medium close-up of <Subject 1>, the man in the dark olive rain anorak with damp black hair, from a little above his head down to his chest, in the middle of the frame, walking straight towards the camera on the beach of <Subject 2>, the sea and the heavy blue sky behind him. From the first frame he is already walking, his shoulders moving a little with each step, and <Subject 1> (S1) is already singing along to <Audio 1> straight into the lens, his lips moving to every word, with a small, shy smile, shrugging one shoulder a little as he sings and nodding once on the last long word. The camera moves steadily backwards in front of him at his walking pace for the whole shot, keeping the same distance.

At 00:00.100 <Subject 1> (S1) sings: <d>[English] I came</d>

At 00:00.920 <Subject 1> (S1) sings one long word: <d>[English] along</d>

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

<<<BERKAS templat/naskah/s08.txt>>>
subject_definitions:
<Subject 1> is the singer: the slim Indonesian man of about 38 whose whole body and clothes come from <Picture 2> and whose face comes from <Picture 3>: light-brown skin, thick messy black hair falling over his forehead, a thin moustache and a small chin beard, a dark olive-green waterproof rain anorak zipped to the chest with its hood down behind his neck. His face in the video is exactly this face.
<Subject 2> is his wife: the slim, petite Indonesian woman of about 30 whose whole body and clothes come from <Picture 4> and whose face comes from <Picture 5>: warm light skin, long dark-brown hair loose past her shoulders, a mustard-yellow raincoat zipped to her chin, a cream turtleneck at her neck. Her face in the video is exactly this face.
<Subject 3> is the wide empty beach before sunrise in <Picture 1>: flat wet dark sand, a calm grey sea with low lines of foam, a far low line of dunes, a heavy overcast sky, everything deep blue.
<Audio 1> is the complete and final audio track: a rock ballad with a man's singing voice and an acoustic guitar.

summary:
[reference generation + audio reuse] A live-action music-video medium two-shot in 16:9 on the beach of <Subject 3> in the blue hour before dawn: <Subject 1> and <Subject 2> walk towards the camera side by side, he sings along to <Audio 1> to her, and she rests her head against his shoulder as they walk, both faces towards the lens.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - his face, messy black hair, moustache and chin beard follow <Picture 3> exactly and his dark olive rain anorak follows <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - her face and long dark hair follow <Picture 5> exactly and her mustard-yellow raincoat and cream turtleneck follow <Picture 4>. The face in <Picture 3> belongs to <Subject 1> only and the face in <Picture 5> belongs to <Subject 2> only; each keeps their own face from the first frame to the last.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same wet sand, sea, far dunes and heavy sky, soft behind them, in the same deep blue light.
<Audio 1>: fully_copy - <Audio 1> is reused 1:1 as this video's complete final audio track, unchanged in timing, wording, voice and pitch, and the singer's mouth is matched to it.
Only their bodies and clothes come from <Picture 2> and <Picture 4>; the place is always the beach of <Picture 1>.

detailed_description:
Live-action music video shot on film in the blue hour before dawn: dim, soft, even deep-blue light from the overcast sky before sunrise, everything tinted blue but their faces clearly readable, a fine drizzle in the air, damp hair and damp jackets, fine film grain, real skin with visible pores.
[Shot 1] A medium two-shot from the waist up on the beach of <Subject 3>: <Subject 2>, the woman in the mustard-yellow raincoat, on the left half of the frame and <Subject 1>, the man in the dark olive rain anorak, on the right half walk side by side towards the camera, their shoulders touching, her arm through his, the sea and the heavy blue sky behind them. From the first frame they are already walking at an easy pace, and <Subject 1> (S1) is already singing along to <Audio 1>, his lips moving to every word, glancing at her and then looking into the lens with a warm, proud smile. <Subject 2> keeps her mouth closed, smiles, and on his last long word she rests the side of her head against his shoulder as they walk, both their faces towards the lens, and closes her eyes for a moment. They are still walking at the last frame. The camera moves steadily backwards in front of them at their walking pace for the whole shot, keeping the same distance.

At 00:00.140 <Subject 1> (S1) sings: <d>[English] I wrote a song for</d>

At 00:02.600 <Subject 1> (S1) sings one long word and holds it: <d>[English] you</d>

overall_soundscape:
The only sound is <Audio 1>.

non_diegetic_music:
<Audio 1> is the song itself, reused unchanged.
<<<AKHIR>>>

