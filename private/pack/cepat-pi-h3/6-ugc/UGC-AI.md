> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI CEPAT (mesin pi-H3 2 langkah).** Paket ini punya versi KUALITAS untuk resep yang sama di folder `kualitas-prism/`
> (mesin PRISM 8 langkah, lebih lambat). SEBELUM menyewa pod, beri tahu pemilik versi
> mana yang sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi kualitas: berhenti, minta
> ia memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# UGC AI: paket satu berkas (Paket Komplit AI, v1.3, November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop (Claude Code di terminal atau di aplikasi Claude Desktop Mac/Windows,
> pilih **Code**, bukan Chat; atau Codex, Antigravity, atau agen lain yang bisa membaca berkas dan menjalankan perintah
> terminal), masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin video review UGC AI pertamaku."**
> Selebihnya agen yang memandu. Kamu cukup memilih produk, memasukkan kunci akunmu sendiri, mendengar suaranya, dan menilai hasilnya.

Hasil resep ini: **tokoh AI buatanmu sendiri mereview satu produk seperti rekaman HP sendiri.** Empat shot pendek di empat
tempat (ragu, bukti pertama, hasil, rekomendasi), masing-masing satu kalimat bahasa gaul, bibir sinkron dengan suara,
HP seolah disandarkan di meja, subtitle, tag kecil, jam di layar, dan suasana ruangan. Tanpa musik, tanpa narator.
9:16, 1080×1920, 60 fps, ±26 detik. Untuk konten affiliate (TikTok Shop, Shopee Video, Reels).

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu membantu pemilik laptop ini membuat **video review UGC** dengan tokoh AI rekaan mereka, memakai resep yang dipakai
produksi sungguhan oleh Paket Komplit AI (tokoh "Nadia", produk tumbler es kopi, November 2026):
produk + naskah 4 kalimat → kit gambar (wajah, badan, produk, 4 plat lokasi) → suara ElevenLabs satu take (dicek kata
demi kata) + efek suara → trek kunci per shot (tepat 158 frame) → **MiniMax H3 reference-to-video dengan audio dikunci**,
mesin **pi-H3 2 langkah**, di pod GPU → cek bibir (saat bicara DAN di jeda) → RIFE 60 fps hanya untuk shot yang lolos → rakit
di laptop (warna, goyang HP, suara diolah per ruangan, subtitle) → posting berlabel AI.
Resep ini sudah dijalankan ulang dari awal sampai video jadi oleh agen penguji (26 Nov 2026, produk kipas genggam). Versi 1.2
memperbaiki temuan uji itu; angka "terukur di uji" di bawah berasal dari sana.
**Versi 1.3 mengganti mesin render** dari graf lama 8 langkah ke pi-H3 2 langkah (UNET ref2va int8 + adapter pi-H3 + node
piFlow; susunan lain tetap: realism 0,5, Molmo2, SigmaShift 12/3, euler, audio dikunci T8). Dengan mesin baru baru SATU shot
yang dirender dan diukur (u2 dari uji kipas, seed dan bahan sama). Uji ulang dan temuan bibir, seed, dan cek lembar di bawah
berasal dari graf lama; rantai penuh empat shot di pi-H3 belum diuji. Karena itu periksa shot pertama dengan teliti (§9).

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.** Aturan penting tersebar (terutama §1, §8, §13);
   yang terlewat baru ketahuan sesudah GPU dibayar.
2. **Bongkar lampiran** (bagian terakhir, di antara `<<<BERKAS jalur>>>` dan `<<<AKHIR>>>`). Tanyakan folder proyeknya
   (usul: `~/ugc-ai`), lalu jalankan pembongkar §15.
3. **Kerjakan fase demi fase (§3 sampai §12), berurutan.** Satu fase selesai dan dinilai pemilik, baru lanjut.
4. **Kunci dan kata sandi:** pemilik menyimpannya sendiri (`~/.elevenlabs_key` atau variabel `ELEVENLABS_API_KEY`;
   `~/.vast_api_key`). Jangan pernah menampilkan, mencetak, mengulang, atau menulis isi kunci ke log atau berkas proyek.
5. **Yang berbayar selalu minta izin dulu**, dengan perkiraan pemakaiannya (pod GPU per jam, karakter suara, efek suara).
   Pod yang sudah tidak dipakai: **hancurkan sendiri lewat `alat/vast.py hapus`** sesudah pemilik setuju (bukan cuma
   dimatikan; disk tetap ditagih).
6. **Satu dulu, baru banyak.** Render shot pertama di depan, periksa (§9), tunjukkan ke pemilik, baru rantai shot sisanya.
   Semua skrip berhenti di galat pertama.
7. **Periksa hasil sendiri sebelum melapor**, dengan ukuran (frame, durasi, LUFS, lembar frame dari `alat/lembar.sh`), bukan
   tebakan. Kalau kamu tidak bisa melihat gambar atau mendengar suara, katakan begitu; yang menilai rasa tetap pemilik.
8. **Patuhi §1.** Versi baru = nama berkas baru; jangan menimpa hasil yang sudah dilihat pemilik.

## 1. Aturan isi dan lisensi (wajib)

**MiniMax H3** dipakai di bawah *MiniMax H3 Community License Agreement*
(https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE). Ringkasan (bukan nasihat hukum; teks lisensi yang berlaku):
- Lokasi pod GPU bebas, di negara mana pun (termasuk AS dan Eropa). Pilih penawaran termurah dengan internet cepat.
- Komersial boleh selama omzet di bawah 20 juta dolar AS per tahun. Produk komersial menampilkan tulisan **"MiniMax H3"**.
- Hasil video milik pembuatnya; pembuat yang bertanggung jawab atas isinya. Berkas ini tidak membagikan bobot model.
  NOTICE: *"MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved."*

| model / node | sumber | lisensi |
|---|---|---|
| minimax_h3_ref2va_pruned_int8_convrot (UNET) | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| pi-H3 2-step adapter (`pi_h3_2step_adapter`) | huggingface.co/Lakonik/pi-H3 | lisensi H3 (MiniMax H3 Community License) |
| ComfyUI-piFlow (node adapter + pi-Flow Scheduler) | github.com/Lakonik/ComfyUI-piFlow | Apache-2.0 |
| Realism People LoRA | huggingface.co/fal/MiniMax-H3-Realism-People-LoRA | lisensi H3 |
| Molmo2-8B H3 encoder | huggingface.co/Alissonerdx/Molmo2-8B-Minimax-H3 | Apache-2.0 |
| VAE video & audio H3 | huggingface.co/Comfy-Org/MiniMax-H3 | lisensi H3 |
| comfyui-minimax-h3-audio-T8 (audio dikunci) | github.com/T8mars/comfyui-minimax-h3-audio-T8 | lihat repo |
| RIFE 4.7 (60 fps) | github.com/Fannovel16/ComfyUI-Frame-Interpolation | lihat repo |
| Lato | fonts.google.com | SIL Open Font License |

`pasang-pod.sh` juga memasang node lain (KJNodes, VideoHelperSuite, Molmo2-H3, FaceRefine, Impact Pack), masing-masing
dengan lisensi repositorinya. FaceRefine dan DLSS tidak dipakai resep ini.

**Suara:** pakai suara dari Voice Library ElevenLabs atau Voice Design, dengan paket ElevenLabs yang mengizinkan pemakaian
komersial (cek syarat ElevenLabs). **Jangan** mengklon suara orang nyata, artis, atau kreator lain tanpa izin tertulisnya.

**Format review dengan tokoh AI.** Tokoh di video ini rekaan dan tidak pernah membeli produkmu. Gaya rekaman HP, kalimat
orang pertama, dan tag kecil "review pembeli" di `templat/teks.ass` adalah gaya penyajian; **label konten AI platform selalu
dinyalakan** dan caption menyebut AI (`templat/caption.txt`). Jangan menulis di caption atau komentar bahwa ini rekaman atau
testimoni pembeli asli. Kalau ingin lebih aman, ganti tag jadi "review" saja.
**Klaim produk** (tahan dingin berapa jam, bahan, ukuran, isi) hanya yang tertulis di listing atau yang sudah kamu buktikan
sendiri. Naskah contoh ("jam 7 isi es, jam 5 sore esnya masih ada") hanya boleh dipakai kalau produkmu memang begitu.

**Isi yang tidak boleh dibuat** (Acceptable Use Policy H3 dan aturan platform): wajah, nama, atau suara orang nyata tanpa
izin tertulisnya (termasuk wajah model di foto listing; dari listing hanya produknya yang dipakai); anak di bawah umur;
konten seksual; hoaks, fitnah, SARA; video AI tanpa label AI. Tokoh di paket ini (Nadia) tokoh rekaan; pemilik membuat
tokohnya sendiri, wajah fiktif yang tidak mirip artis.

## 2. Yang dibutuhkan

**Di laptop:** agen AI, Python 3.10+ (tanpa paket tambahan), ffmpeg dengan libass (`ffmpeg -filters | grep -E " ass | aecho "`
harus menampilkan dua baris), OpenSSH, curl. Agen: periksa satu per satu dan bantu pasang yang belum ada.

**Akun:**

| akun | untuk | biaya |
|---|---|---|
| satu langganan agen AI | menjalankan langkah-langkah ini | lihat situs resminya |
| Codex (ChatGPT) **atau** Nano Banana Pro (aplikasi Gemini) | 7 gambar kit dalam satu sesi, lewat skill `gambar-codex` atau `nano-banana` (§5) | ikut langganan yang ada |
| ElevenLabs, paket berbayar | suara eleven_v3 + efek suara | lihat halaman harga ElevenLabs |
| vast.ai | pod RTX 5090 32 GB, RAM ≥40 GB, disk 150 GB | tarif per jam tampil di `alat/vast.py cari`; isi kredit minimal $5 |

**Angka render H3 (mesin pi-H3 2 langkah, v1.3):**
- Satu shot (u2 uji kipas: 158 frame, 608×1056 dari `--mp 0.6`, 4 acuan, audio dikunci, seed 2612): **30,3 detik GPU** di vast.ai
  RTX 5090 32 GB. Graf lama 8 langkah di pod yang sama, shot dan seed sama: 69,7 detik. Sumber: uji sesi pi-H3 Paket Komplit AI,
  26 Nov 2026. Shot u1, u3, u4 belum dirender di pi-H3, jadi waktu empat shot belum diukur.
- Graf lama di pod 32 GB milik Paket Komplit AI (produksi 25 Nov 2026): ±61–62 detik GPU per shot. Sekadar pembanding; v1.3 tidak
  memakai graf itu.

**Angka lain yang terukur di produksi (25 Nov 2026):**
- RIFE 60 fps satu klip: ±1 menit (5–37 detik per potongan) ketika pod tidak sedang antre.
- Pemakaian ElevenLabs per video: ±400 karakter suara + ±5 efek suara (1 efek pendek, 4 suasana ruangan) + audisi suara.
  Terukur di uji (26 Nov, riwayat akun ElevenLabs): satu take 4 baris = 350 karakter teks, tertagih 154 kredit; audisi 3 calon
  108 kredit; 1 efek 1 dtk + 3 suasana 7 dtk = 244 kredit; satu suasana 7 dtk dibuat ulang = 77 kredit. Uji itu memakai
  3 take (dua ditolak) dan total ±891 kredit. Cek kata per take (`suara.py cek`, Speech-to-Text) belum diukur biayanya.
- Rakit di komputer kami: 26 detik video dirakit dalam ±35 detik dengan encoder NVIDIA; satu shot dengan libx264 ±21 detik.
- Waktu dinding satu video beserta perbaikan: **±1–2 jam**.

**Belum terukur:** lama memasang pod vast.ai untuk resep ini (unduhan model: perkiraan ±55 GB di `pasang-pod.sh`, dihitung
waktu UNET-nya masih graf lama; UNET ref2va 21,0 GB ditambah adapter 0,5 GB, total belum diukur ulang), biaya vast.ai per video
(dugaan di bawah $0,2, belum diukur), dan biaya ElevenLabs dalam rupiah.

## 3. Fase 0: Siapkan folder proyek

1. Bongkar lampiran (§15).
2. Unduh font ke `fonts/` (dipakai subtitle, tag, dan jam):
   ```
   curl -fsSL -o fonts/Lato-Black.ttf https://github.com/google/fonts/raw/main/ofl/lato/Lato-Black.ttf
   curl -fsSL -o fonts/Lato-Bold.ttf https://github.com/google/fonts/raw/main/ofl/lato/Lato-Bold.ttf
   ```
3. Satu video = satu set nama (`u1`..`u4`). Versi baru = nama berkas baru (`-v2`, `-v3`); jangan menimpa.

## 4. Fase 1: Produk dan naskah 4 kalimat

**Produk:** satu **benda kaku** sehari-hari yang bisa dipegang satu tangan sejak frame pertama (tumbler, toples, botol, kotak).
Dari listing, catat bentuk, warna, ukuran, dan klaim yang tertulis. Hindari untuk resep ini (terukur gagal atau berisiko di H3):
produk yang dioles ke wajah atau dipakai di wajah (jari tembus wajah), kain/baju yang dipakai, unboxing kardus dan lakban
(bentuk benda berubah), produk dengan cermin atau layar yang memantulkan wajah (H3 menggambar orang kedua), dan kemasan
dengan tulisan panjang (huruf rusak).

**Format yang terbukti** (riset dari render sendiri, diterima sebagai rekaman HP asli):
- **HP disandarkan** di meja, konter, atau monitor, bukan dipegang. Framing pinggang ke atas, sedikit tidak di tengah.
  HP dipegang = kamera merayap ke wajah (3 dari 3 gagal di resep testimonial kami). Goyang tangan ditambahkan saat rakit.
- **4 shot × 1 kalimat, 4 tempat:** ragu → bukti pertama (buka, isi, cium, kocok) → hasil → rekomendasi. Tiap shot 6,55 detik
  di video jadi; kalimatnya ±4–6 detik saat diucapkan.
- Kalimat pendek dan gaul, ada kail di kalimat pertama. Kalimat iklan yang rapi = paling cepat ketahuan AI.
- Gerak sudah jalan di frame pertama, 2–3 gerak kecil per shot. Senyum kecil, bukan tawa.
- **Tanpa musik, tanpa narator.** Cuma suara tokoh dan suasana ruangan (kipas, kulkas, AC). Musik/VO = terasa iklan.
- Grafis minim: tag kecil, subtitle kata-kata tokoh, jam di layar kalau naskahnya menyebut jam.

Isi `templat/dialog.json` → `suara/dialog.json` (tokoh, produk, 4 baris berikut tag ekspresi pendek bahasa Inggris di depannya).
Tunjukkan ke pemilik.

## 5. Fase 2: Kit gambar (satu sesi)

`templat/gambar-kit.txt` = prompt yang dipakai di produksi: **tujuh gambar dalam SATU sesi** Codex atau Nano Banana
(supaya wajah dan ruangannya konsisten):
1. wajah 1:1 menatap kamera, bibir tertutup, dinding polos;
2. badan penuh 9:16 memegang produk;
3. produk sendirian 9:16;
4. sampai 7. **plat lokasi kosong tanpa orang**, satu per shot, dilihat dari posisi HP yang disandarkan (kamar pagi, dapur,
   meja kantor, kamar yang sama malam hari).

Tulis ulang untuk tokoh, produk, dan tempatmu, kalimat demi kalimat. Wajib:
- Tokoh Indonesia: tulis **"Indonesian … a round Southeast Asian face, a low flat nose bridge, dark almond eyes, warm light-tan
  sawo matang skin"**. Tanpa itu model memberi wajah Eropa; dengan "brown skin" saja memberi wajah India (terukur di resep lain).
- "real, unedited phone photos … normal exposure, natural colours … everything in sharp focus", tanpa tulisan, tanpa logo.
- Produk affiliate sungguhan: lampirkan foto produk dari listing (tanpa model listing) dan tulis bentuk serta warnanya. Label
  dan logo yang rumit bisa rusak di video. *Belum diuji: produk kami di produksi adalah tumbler polos tanpa merek.*
- **Jalur tokoh dan tangan menuju kamera bebas dari benda dekat lensa.** Benda dekat HP yang memotong jalur gerak (tiang,
  sandaran kursi, gelas di depan HP) akan ditembus atau dihapus model; kalimat prompt seperti "passing to the right of …" tidak
  menolong (terukur 26 Nov di resep lain). Periksa tiap plat sebelum render. Kalau ada yang menghalangi: buang benda itu dari
  plat, geser sudut kamera, atau ubah aksi supaya tokoh berhenti sebelum garis benda itu. Klip yang tampak bersih belum
  membuktikan platnya aman: model bisa diam-diam membuang benda itu sejak frame pertama (bandingkan frame pertama dengan plat).
- **Isi plat tidak boleh bertentangan dengan naskah.** Uji 26 Nov: plat kantor dengan AC dinding ("flap closed") untuk naskah
  "AC kantor lagi mati"; "flap closed" di prompt plat tidak cukup, di video bilah AC tampak terbuka. Lebih aman: jangan taruh
  benda itu di plat. Kalau harus ada, tulis keadaannya juga di prompt H3 (mis. "the wall air conditioner is switched off, its
  flap shut"; belum diuji apakah ini cukup), lalu periksa di strip.

**Alat gambarnya: skill di folder `skill/` paket ini** (pakai salah satu; cara memasang ada di `skill/BACA-skill.txt`:
untuk Claude Code, salin foldernya ke `~/.claude/skills/`; agen lain diberi `SKILL.md`-nya). Baca `SKILL.md` skill yang
dipilih sampai habis sebelum membuat gambar.
- **`gambar-codex`** (langganan ChatGPT dengan Codex). Tulis prompt kit ke berkas, lalu satu panggilan untuk ketujuh gambar,
  di latar, dan tunggu sampai prosesnya selesai:
  ```
  nohup bash ~/.claude/skills/gambar-codex/alat/gambar.sh kit/codex-1 kit/gambar-kit.txt > kit/codex-1.log 2>&1 < /dev/null & P=$!
  while kill -0 $P 2>/dev/null; do sleep 20; done; tail -n 3 kit/codex-1.log
  ```
  Baris terakhir harus `OK model=… gambar=7 …`; `GAGAL …` = jangan dipakai, baca pesannya. Terukur di uji: 7 gambar dalam
  satu sesi, 285 dtk. Folder keluar baru untuk tiap percobaan (`kit/codex-2`, …).
- **`nano-banana`** (langganan Google AI): lewat aplikasi Gemini di browser atau `agy`, ketujuh gambar dalam SATU percakapan
  (lihat SKILL.md-nya). Unduh ukuran penuh, bukan tangkapan layar.
Plat malam: di uji, "night … lit by an ordinary white ceiling lamp" keluar terang merata seperti siang. Usul yang **belum
diuji**: tambahkan "dim, only the single ceiling lamp lights the room, darker corners", lalu periksa hasilnya.

Ganti baju tanpa membuat ulang wajah: `templat/gambar-ganti-baju.txt` (lampirkan wajah lama dan foto produk). Di produksi,
pemilik meminta baju "lebih rapi dan cantik"; wajah dan badan baru dibuat dari wajah lama, plat tetap.
Simpan ke `kit/` dengan nama tetap (ganti nama berkas dari prompt saat menyimpan, mis. `wajah-nadia.png` → `kit/wajah.png`,
`tumbler.png` → `kit/produk.png`): `wajah.png`, `badan.png`, `produk.png`, `plat-<tempat>.png`. Buat lembar kontak dan
tunjukkan ke pemilik sebelum lanjut:
```
bash alat/kontak.sh cek/kontak-kit.jpg kit/wajah.png kit/badan.png kit/produk.png kit/plat-*.png
```

## 6. Fase 3: Suara (dibuat DULU, sebelum GPU)

1. **Kunci ElevenLabs.** Pemilik membuat kunci API di pengaturan akun ElevenLabs (bagian API Keys), lalu menyimpannya SENDIRI,
   jangan ditempel ke obrolan. Mac/Linux: `read -s K && echo "$K" > ~/.elevenlabs_key && chmod 600 ~/.elevenlabs_key`.
   Windows: Notepad, tempel kuncinya saja, simpan sebagai `.elevenlabs_key` di folder pengguna.
2. **Pilih suara (audisi).** Cari 2–3 calon di Voice Library ElevenLabs. Agen bisa mencarinya lewat API (gratis, tanpa
   karakter), atau pemilik mencari di situs dan menyalin `voice_id`-nya:
   ```
   python3 alat/suara.py cari --bahasa id --jenis perempuan --usia muda          # gaya bawaan: conversational
   python3 alat/suara.py cari --bahasa id --jenis laki-laki --usia muda --unduh  # --unduh: contoh suara bawaan tiap calon
   ```
   Terukur di uji: suara Voice Library bisa langsung dipakai lewat `voice_id`-nya di audisi dan take, tanpa "Add to My Voices"
   (3 calon, ketiganya jadi). *`suara.py cari` belum diuji dengan API sungguhan (penguji memakai kodenya sendiri dengan saringan
   bahasa, jenis kelamin, dan gaya). Kalau alat mencetak "0 calon" atau ditolak, longgarkan saringannya, atau cari di situs
   Voice Library.* Kriteria:
   bahasa Indonesia, perempuan atau laki-laki seumur tokoh, gaya **ngobrol santai** (conversational), bukan narator, penyiar,
   atau suara iklan; logat Jakarta wajar mengucapkan "gue"; tidak terlalu bersih seperti studio. Suara orang nyata dilarang (§1).
   ```
   python3 alat/suara.py audisi suara/dialog.json <voice_id_1> <voice_id_2> --baris 3
   ```
   Baris 3 (kaget, ada jeda di tengah) paling cepat membongkar suara yang kaku. **Pemilik mendengar** semua calon dan memilih
   satu; tulis `voice_id` itu di `suara/dialog.json`. Agen yang tidak bisa mendengar tidak memilih sendiri. Agen yang punya
   model pendengar (mis. Gemini yang bisa menonton/mendengar berkas) boleh menyaring calon dan take lebih dulu (kaku, logat,
   kata hilang, salah ucap); keputusannya tetap di telinga pemilik.
3. **Satu take untuk keempat baris** (eleven_v3, stability 0, similarity 0,8; terukur di produksi):
   `python3 alat/suara.py take suara/dialog.json suara/take.mp3` → alat mencetak bagian bicara di take. Pemilik mendengar take-nya.
   **Periksa kata demi kata pada take UTUH**, bukan pada potongan pendek: eleven_v3 kadang salah ucap satu kata (terukur di uji:
   "kantor" terdengar "kantar"):
   ```
   python3 alat/suara.py cek suara/dialog.json suara/take.mp3     # Speech-to-Text ElevenLabs (berbayar kecil), bandingkan dengan naskah
   python3 alat/suara.py cek suara/dialog.json suara/take.mp3 --transkrip <transkrip.json|.txt>   # transkrip yang sudah ada, tanpa API
   ```
   Alat menandai kata yang beda beserta detiknya; dengarkan detik itu. Transkripsi bisa salah sendiri dan bisa "membetulkan"
   kata yang salah ucap, jadi `COCOK` bukan jaminan. Di uji, transkripsi atas *potongan* pendek menandai kata akhir "terpotong"
   (bunyi k akhir yang tertahan) padahal take utuhnya lengkap, dan satu take yang baik ikut ditolak; karena itu cek di take utuh.
   *Jalur Speech-to-Text (`suara.py cek` tanpa `--transkrip`) belum diuji dengan API sungguhan; kalau nama modelnya ditolak, lihat
   dokumentasi ElevenLabs dan pakai `--model <nama>`.*
   Kalau ada kata yang salah ucap, buat take baru (nama baru, mis. `suara/take-v2.mp3`), jangan menambal per kata.
4. **Efek suara dan suasana ruangan** (`templat/sfx.txt`, berbayar kecil): satu efek pendek untuk shot bukti/hasil (di contoh:
   es dikocok, 1,4 dtk) dan satu suasana per lokasi (7 dtk). Suasana minta bunyi **ajek** sepanjang 7 dtk, dan sebut hanya
   sumber bunyi yang ada di plat dan naskahmu. `alat/sfx.py` menolak suasana yang nyaris senyap dari **median** keras per 0,5 dtk
   (batas -48 dB), bukan rata-rata: di uji, suasana "motor lewat sekali" rata-ratanya -37,7 dB (lolos gerbang lama) padahal
   sisanya -50 s.d. -56 dB, dan di video jadi jedanya senyap. Berkas yang sudah ada bisa dicek: `python3 alat/sfx.py --cek <berkas>`.
   Bunyi ajek yang menyala sambil tokoh bicara (dengung kipas): buat sebagai efek terpisah, campur saat rakit (§11, `"efek"`).
   Bunyi yang harus pas dengan gerak tangan (klik, kocok): sisipkan di trek kunci (`sfx:` di langkah 5).
5. **Trek kunci per shot, tepat 158 frame (6,583 dtk)**, dengan jeda awal 0,30 dtk:
   ```
   python3 alat/potong-kunci.py batas suara/take.mp3 --dialog suara/dialog.json              # bagian bicara (hening >= 0,35 dtk)
   python3 alat/potong-kunci.py batas suara/take.mp3 --dialog suara/dialog.json --min 0.25   # juga jeda pendek di tengah kalimat
   python3 alat/potong-kunci.py buat suara/take.mp3 suara/kunci-u1.wav hening:0.30 take:0:5.76
   python3 alat/potong-kunci.py buat suara/take.mp3 suara/kunci-u3.wav hening:0.30 take:11.22:12.94 hening:0.34 \
       take:13.24:13.86 hening:0.15 sfx:suara/es-kocok.mp3:0.8 hening:0.20 take:14.17:16.03
   ```
   (Angka di atas angka take produksi; angkamu dari perintah `batas`. Beri kelonggaran ±0,02 dtk ke luar supaya ujung kata
   tidak terpotong.) **Ambang hening dipilih otomatis:** `batas` mencoba -40, -35, -30, -25 dB dan memakai yang pertama yang
   memecah take sebanyak baris naskah atau lebih tanpa bagian yang lebih panjang dari satu shot (6,28 dtk). Take dengan derau di
   jeda (lantai -39 s.d. -49 dB, terukur di uji; suara "tidak terlalu bersih seperti studio" justru begini) tidak punya jeda di
   bawah -40 dB, dan di v1.1 `batas` hanya mencetak satu bagian sepanjang take. Di ketiga take uji itu ambang otomatis jatuh
   di -30 dB; untuk take yang dipakai (take ketiga), `--min 0.25` memberi enam batas yang sama dengan potongan penguji. Kalau alat mencetak `BELUM KETEMU`, coba ambang lain sendiri
   (`--ambang -28`, `--ambang -22`) dan/atau `--min 0.25`; kalau tetap gagal, dengarkan dan tulis detik potongnya sendiri.
   Alat mencetak **jam bicara** di tiap trek, misalnya `0.368 - 5.732`, dengan ambang yang sama dengan take (dicetak di baris
   `JADI`). Jam itu yang ditulis di prompt H3 dan subtitle. Catat ambangnya: `rakit.json` memakainya lagi (`"ambang"`, §11).
   Di uji, ambang -40 pada take berderau membuat ekor derau dan klik efek ikut terhitung bicara (kalimat pertama u2 "selesai"
   1,67 dtk; dengan -30, 1,38 dtk, sesuai yang terdengar). Shot yang mengisi isi kalimat dengan aksi (kocok, buka tutup): sisipkan efeknya di trek kunci, supaya
   tangan dan suaranya dikunci bersama.

## 7. Fase 4: Sewa dan pasang pod GPU

Pod disewa, disambungkan, dan dihancurkan oleh agen lewat `alat/vast.py` (API resmi vast.ai). Pemilik cukup sekali membuat
akun dan kunci API.

**A. Sekali saja: akun dan kunci API.** Pandu pemilik langkah demi langkah, satu langkah sekali:
1. Daftar di **https://cloud.vast.ai** (email atau akun Google).
2. Isi saldo: menu **Billing** → **Add Credit**, minimal $5. Sewa ditolak kalau kreditnya nol (kartu tersambung saja tidak cukup).
3. Buat kunci API: ikon akun di kanan atas → **Keys** (https://cloud.vast.ai/manage-keys/) → tab **API Keys** → **+ New**
   → beri nama, mis. `agen-video` → **Create** → salin kuncinya (hanya tampil sekali).
4. Pemilik menyimpan kunci itu SENDIRI, jangan ditempel ke obrolan. Mac/Linux:
   `read -s K && echo "$K" > ~/.vast_api_key && chmod 600 ~/.vast_api_key`.
   Windows: Notepad, tempel kuncinya saja, simpan sebagai `.vast_api_key` di folder pengguna (`C:\Users\<nama>\`).
   Kalau terlanjur ditempel di obrolan: sarankan menghapus kunci itu di vast.ai dan membuat yang baru.
5. `python3 alat/vast.py cek` → harus "KUNCI OK". Lalu `python3 alat/vast.py kunci-ssh` (belum punya kunci SSH:
   `ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519` dulu).

**B. Tiap kali butuh GPU** (sesudah kit dan trek kunci siap, supaya pod tidak menganggur):
1. `python3 alat/vast.py cari` → 5 RTX 5090 yang **internetnya kencang (≥1000 Mbps) dan biaya bandwidth-nya paling murah**
   (RAM ≥40 GB, disk 150 GB, keandalan ≥98%, bukan di Tiongkok karena Hugging Face diblokir di sana). vast.ai menagih unduhan
   per GB dan tarifnya beda sampai 10x antar-host: unduhan model ±56 GB bisa ±$0,15 atau ±$2,2. Karena itu daftarnya diurutkan
   dari **perkiraan total** ($/jam × waktu kerja + biaya unduh/unggah), bukan dari $/jam saja. Pilih baris teratas.
   Kalau kosong: `cari --min-mbps 700`. **Minta izin pemilik dengan menyebut $/jam dan perkiraan totalnya.**
2. Sesudah pemilik bilang ya: `python3 alat/vast.py sewa --ya --maks <$/jam yang disetujui>` → `python3 alat/vast.py tunggu <id_pod>`.
   Alat memakai template **ComfyUI resmi vast.ai** dengan image ComfyUI terbaru, menguji login SSH, lalu menulis `Host pod` ke `~/.ssh/config`.
  Image yang diminta `vastai/comfy:v0.46.0-cuda-13.2-py312` (bukan image bawaan template, yang masih ComfyUI 0.11): terukur 26 Nov 2026, di image lama joget 345 frame dan komika 311 frame kehabisan VRAM, di image ini keduanya jalan.
   Catat `id_pod` di catatan proyek.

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
3. Uji: `ssh pod 'nvidia-smi --query-gpu=name,memory.total --format=csv; free -g; df -h /workspace'`.
4. `scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'`
   → tunggu `PASANG-SELESAI` (`ssh pod 'tail -n 20 /root/pasang.log'`). Tanpa `DLSS=1` (resep ini tidak memakai DLSS).
   Skrip ini memasang mesin pi-H3: UNET ref2va dan adapter pi-H3 (ukurannya dicek per byte), node ComfyUI-piFlow pada commit
   yang diuji, dan `requirements-molmo.txt` Molmo2. Ia juga mencetak versi ComfyUI (piFlow butuh 0.45.0 atau lebih baru).
   Kalau log berakhir `PASANG-SELESAI-DENGAN-GAGAL`, baca baris `GAGAL` dan perbaiki dulu sebelum render. Baris
   "node resep yang terbaca" harus 12 dari 12.
5. Terowongan: `ssh -N -L 8188:localhost:18188 pod` (biarkan jalan). Cek: `curl -s localhost:8188/queue`.

## 8. Fase 5: Prompt H3 dan render SHOT PERTAMA

Salin keempat contoh ke `prompt/`: `templat/prompt-u1-ragu.txt` → `prompt/u1.txt`, `prompt-u2-bukti.txt` → `prompt/u2.txt`,
`prompt-u3-hasil.txt` → `prompt/u3.txt`, `prompt-u4-rekomendasi.txt` → `prompt/u4.txt`. Keempatnya **persis prompt yang
dirender** untuk contoh tumbler. Tulis ulang **tangan, kalimat demi kalimat**, untuk tokoh, produk, tempat, kalimat, dan jam
bicaramu. Jangan membuat atau menyunting prompt dengan skrip (cari-ganti otomatis gagal diam-diam dan merusak susunannya).

Susunan yang wajib dipertahankan:
- **Nol kata negatif di seluruh prompt, termasuk soal kamera** (no/not/never/without/nothing/nobody; aturan pemilik 27 Nov 2026: "no zoom" pasti zoom). Tulis keadaan positifnya. `kirim` menolak prompt yang memuatnya; dialog di `<d>…</d>` dikecualikan.
- Baris pertama `r34l1sm` (`kirim.py` menolak tanpa itu), lalu kalimat bahasa dialog, lalu enam bagian: subject_definitions,
  summary, retention_analysis, detailed_description, overall_soundscape, non_diegetic_music (`N/A`).
- `<Picture 1>` = plat lokasi shot itu, `<Picture 2>` = wajah, `<Picture 3>` = badan + baju, `<Picture 4>` = produk.
  `<Subject 1>` tokoh (etnis dan ciri wajah ditulis), `<Subject 2>` produk "held in her right hand", `<Subject 3>` tempat,
  `<Audio 1>` suara tokoh, `fully_copy`.
- "There is exactly one of her." dan "only her face, clothes and accessories come from <Picture 3>, and the place is always the room of <Picture 1>."
- "looks like a real phone recording … normal exposure, natural colours, everything in sharp focus …, a little phone noise.
  Everything looks ordinary and lived-in. Her skin is dry and matte with real pores and small blemishes. She has exactly two hands."
- "A medium shot from a phone propped on the … at her chest height", framing pinggang ke atas, dan penutup
  "The phone is propped on the … and holds a static shot, the same framing from the first frame to the last."
- "At the first frame she is already …" (gerak sudah jalan di frame pertama), lalu jam bicara dari `potong-kunci.py`:
  "At 00:00.370 <Subject 1> (S1) talks straight to the phone …: <d>[Indonesian] …</d>".
- **Tokoh menatap HP selama bicara, dan baris Lip-sync ditulis di setiap shot:**
  "Lip-sync: every word comes from her own unobstructed mouth at that exact moment, with clear phoneme articulation; her jaw
  and lips open and close on every syllable of the line, her teeth showing on the open vowels, from 00:00.370 to 00:05.730."
  Sesudah kalimat: "her lips close and stay closed".
  *Yang terukur:* shot u1 versi pertama (tokoh melirik produk, tanpa baris Lip-sync) bibirnya diam; versi kedua (menatap HP
  sepanjang kalimat + baris Lip-sync, seed sama) bibirnya bergerak. Dua hal diubah sekaligus, jadi mana yang menentukan belum
  dipisahkan. Contoh u2–u4 dirender tanpa baris itu tetapi menatap HP, dan bibirnya bergerak. Karena itu tulis keduanya.
- Hindari kata yang terukur memancing tampilan iklan: cinematic, moody, golden, glowing, bokeh, shallow depth of field;
  dan aksi: mata terpejam menikmati, tawa besar, kiss, whisper, lean in. Jangan menulis kamera dipegang atau bergoyang.

**Render shot pertama di depan** (resep di `kirim.py` dan `graf-render.json`: pi-H3 2 langkah = UNET ref2va int8 + realism 0,5 +
adapter pi-H3, Molmo2, SigmaShift 12/3, pi-Flow Scheduler 2 langkah, euler, audio dikunci T8, `--mp 0.6` = 608×1056; panjang
klip diambil dari trek kunci). `kirim.py` menolak sebelum GPU dipakai kalau node piFlow, UNET ref2va, atau adapter pi-H3 belum
ada di pod.
```
python3 alat/kirim.py --prompt prompt/u1.txt --kunci suara/kunci-u1.wav \
  --ref kit/plat-kamar-pagi.png --ref kit/wajah.png --ref kit/badan.png --ref kit/produk.png \
  --seed 2611 --keluar mentah/u1.mp4 > mentah/u1.log 2>&1
```
Tunggu `JADI` atau `GAGAL`/`DITOLAK` di log. Kalau `kirim.py` mati di tengah (terowongan putus), job tetap jalan di pod;
ambil hasilnya tanpa mengirim ulang: `python3 alat/ambil.py <prompt_id dari baris "kirim"> mentah/u1.mp4 158`.

Dua watak pi-H3 dari uji sesi pi-H3 (26 Nov 2026):
- **Kadang membingkai lebih dekat** (tokoh tampak lebih besar daripada yang ditulis prompt): terjadi di 3 dari 7 adegan yang
  diuji. Cek bingkai di render pertama (pinggang ke atas, ruang di sekitar tokoh, produk tetap masuk bingkai).
- **Batas aman ukuran ≤1,5 MP.** Di 2 MP, adegan dengan tangan memunculkan 3–4 tangan; di 1,0 dan 1,5 MP normal. `kirim.py`
  menolak `--mp` di atas 1.5. Resep UGC memakai 0.6.

## 9. Fase 6: Cek tiap klip (UKUR)

```
KUNCI=suara/kunci-u1.wav bash alat/lembar.sh mentah/u1.mp4 0.6 1.5 2.5 3.5 4.5 5.4     # detik di dalam jam bicara shot itu
```
→ `cek/u1-strip.jpg` (8 frame), `cek/u1-mulut.jpg` (wajah di detik bicara), dan `cek/u1-jeda.jpg` (wajah di dalam tiap jeda
trek kunci: sebelum kalimat pertama, di antara kalimat, di sekitar efek, sesudah kalimat terakhir). Lembar kedua untuk klip
yang sama: `AKHIR=-b` (nama baru, tidak menimpa). Mulut tokoh duduk terlalu kecil: `WAJAH=...` (contoh di kepala `lembar.sh`). Cek:
- **bibir terbuka-tertutup berbeda di tiap detik bicara**;
- **bibir diam dan tertutup di setiap jeda** (`-jeda.jpg`), termasuk jeda SEBELUM kalimat dan SESUDAH kalimat terakhir. Cacat
  nyata di uji: u2 mulut bergerak ±0,6 dtk tanpa suara sebelum "Wih" (di jeda tempat efek klik); u3 mulut masih bergerak ±1 dtk
  sesudah suara habis. Cacat u2 itu muncul SAMA di graf lama dan di pi-H3 (seed dan bahan sama, uji sesi pi-H3), jadi sebabnya
  bukan mesin atau jumlah langkah; dugaan ada di jam prompt atau trek kunci, belum dicek. Ancang-ancang ±0,15 dtk tepat sebelum kata pertama masih wajar (terukur di u1), jadi tidak ikut dipotong;
- wajah sama dengan acuan, **satu orang saja**, dua tangan, produk tetap bentuk dan warnanya sejak frame pertama;
- **bingkai sesuai prompt** (pinggang ke atas); pi-H3 kadang membingkai lebih dekat (§8);
- latar sesuai plat, **kamera diam** (bingkai di strip sama dari awal sampai akhir); benda dekat lensa di plat masih ada di
  frame pertama dan tidak ditembus tangan atau badan (§5);
- **isi latar tidak bertentangan dengan naskah** (uji: bilah AC tampak terbuka padahal naskahnya "AC mati"). Perbaikan: buang
  benda itu dari plat atau tulis keadaannya di prompt (§5), render ulang;
- tidak ada tulisan atau logo karangan.
Kalau agenmu bisa menonton video (mis. Gemini), boleh dipakai sebagai cek tambahan; cek utama tetap lembar ini dan mata
pemilik. Tunjukkan lembar + video ke pemilik.
Gagal → ganti **satu** hal (satu kalimat prompt ATAU seed), render ulang shot itu saja, nama berkas baru.

## 10. Fase 7: Shot sisanya dan pasca 60 fps

Sesudah shot pertama disetujui, isi `templat/antrean.txt` → `rakit/antrean.txt`. Tiga langkah terpisah, **pasca hanya untuk
shot yang sudah lolos cek** (di uji, render dan pasca satu rantai membuat shot cacat ikut dipasca sebelum ketahuan):
1. **Render** sisanya di latar (satu job sekali, berhenti di galat pertama; tiap shot langsung dibuatkan lembar periksa):
   ```
   nohup bash alat/rantai.sh render rakit/antrean.txt > rantai.log 2>&1 < /dev/null & P=$!
   while kill -0 $P 2>/dev/null; do sleep 30; done; tail -n 20 rantai.log
   ```
2. **Cek** lembar tiap shot (`cek/<nama>-strip.jpg`, `-mulut.jpg`, `-jeda.jpg`) seperti §9 dan tunjukkan ke pemilik. Shot gagal:
   tambah baris baru di antrean dengan nama baru (mis. `u3-v2`, seed lain), jalankan langkah 1 lagi (shot yang sudah ada dilewati).
3. **Pasca** hanya nama yang lolos:
   ```
   nohup bash alat/rantai.sh pasca rakit/antrean.txt u1 u2 u3-v2 u4 > pasca.log 2>&1 < /dev/null & P=$!
   while kill -0 $P 2>/dev/null; do sleep 30; done; tail -n 20 pasca.log
   ```
Pasca satu shot saja: `python3 alat/pasca.py mentah/u2.json pasca/u2-60.mp4 --tanpa-dlss` (RIFE di pod, membaca klip langsung
dari folder output pod, per potongan 50+1 frame). Hasilnya 393 frame = **6,55 dtk** (bukan 6,583); `rakit.py` memotong suara
mengikuti panjang ini. Kalau nanti satu shot diganti, pasca ulang shot itu saja.

## 11. Fase 8: Rakit (di laptop)

1. `cp templat/rakit.json templat/teks.ass rakit/`, isi `rakit/rakit.json` (klip, trek kunci, ruang, suasana per shot;
   `keluar` nama baru; `"ambang"` = ambang yang dicetak `potong-kunci.py buat`, supaya jam subtitle sama dengan jam prompt).
2. `python3 alat/rakit.py rakit/rakit.json --jam` → jam mulai tiap shot dan jam bicara di video jadi. Isi `rakit/teks.ass`:
   - **Sub**: kata-kata tokoh persis, satu kalimat dipecah jadi 1–2 baris, jamnya dari angka "bicara";
   - **Tag**: tag kecil sepanjang video (lihat §1 soal kata "review pembeli");
   - **Jam**: jam di pojok hanya di shot yang naskahnya menyebut jam (contoh: "07.02" di shot 2, "17.04" di shot 3).
   Subtitle duduk di dada/produk (MarginV 470 dari bawah). **Tidak boleh menutupi wajah**: cek snapshot di tengah tiap teks.
3. Rakit penuh: `python3 alat/rakit.py rakit/rakit.json` (bawaan libx264; `ENC=auto python3 alat/rakit.py …` memakai NVIDIA
   atau Mac VideoToolbox kalau ada). Isinya, sesuai produksi:
   - naik 1080×1920, warna (gamma 1,08 + hitam sedikit diangkat), "goyang HP" pelan + ketajaman dan noise HP;
   - suara per shot: EQ mikrofon HP + pantulan ruang (kamar/dapur/kantor) + suasana ruangan (0,22; kantor 0,08), disambung,
     -16 LUFS. Tanpa langkah ini suara terdengar "ngomong di studio" (keluhan pemilik di produksi);
   - opsional per shot, **efek ajek di bawah ucapan** (`"efek"` di rakit.json: berkas, detik mulai/sampai di dalam shot,
     volume, `"ulang"`), mis. dengung kipas yang menyala sambil tokoh bicara. H3 tidak mendengar efek ini saat render, jadi bunyi
     yang harus pas dengan gerak tangan (klik, kocok) tetap masuk trek kunci (§6.5);
   - subtitle/tag/jam, lalu versi kirim `<nama>-kirim.mp4` (±17–18 MB untuk 26 dtk).
   *Catatan jujur:* video contoh Paket Komplit AI memakai satu LUT warna internal yang tidak ikut dijual. Warna di resep ini adalah
   warna versi pertama produksi (tanpa LUT), jadi tampilannya sedikit berbeda dari contoh.
4. Alat mencetak angka cek: 1080,1920,60/1; ±26,2 dtk; loudness ±-16 LUFS; **jeda nyaris senyap 0; bagian beku di klip
   masuk 0**. Cek hening mengukur keras suara per 0,1 dtk: jeda di bawah -55 dB selama 0,3 dtk atau lebih dilaporkan dengan
   detik dan nomor shotnya (0,4 dtk pembuka video tidak dinilai). Terukur di uji: video v1 (suasana kamar nyaris senyap)
   jedanya -62 dB dan lolos cek v1.1 (angka 0); cek baru menandai 4,9–6,5 dan 24,5–26,2 dtk. Video v2 (suasana kamar baru,
   jeda -45 dB) dan video contoh paket tidak ditandai. Video yang sudah jadi bisa dicek ulang tanpa merakit:
   `python3 alat/rakit.py --cek final/<nama>.mp4`. Lalu
   `bash alat/lembar.sh final/<nama>.mp4` dan tonton bersama pemilik: teks terbaca, tidak menutup wajah, bibir sinkron di
   semua shot, suasana tidak putus di sambungan.

## 12. Fase 9: Posting dan bereskan pod

1. `final/`: video, `info.txt` (`templat/info.txt`), dan `caption.txt` ditulis paling akhir (`templat/caption.txt`).
2. Posting: **label konten AI dinyalakan**, caption menyebut AI dan, untuk produk komersial, "MiniMax H3". Satu akun jualan
   dipegang satu orang/satu sesi; jangan otomasi komentar atau unggah massal.
3. **Hancurkan pod sendiri** lewat `python3 alat/vast.py hapus <id_pod> --ya` sesudah semua hasil ditarik ke laptop dan
   pemilik setuju, lalu pastikan `python3 alat/vast.py daftar` kosong (kalau alat bilang "MASIH ADA": lapor ke pemilik bahwa
   pod BELUM terhapus dan masih ditagih).

## 13. Kalau gagal

| gejala | sebab | yang dilakukan |
|---|---|---|
| bibir diam / tokoh tidak bicara | terukur di u1: tokoh melirik produk + tanpa baris Lip-sync | tatap HP selama bicara + baris Lip-sync (§8) |
| kamera merayap ke wajah | HP "dipegang" di prompt (3 dari 3 gagal di resep testimonial) | HP disandarkan, "holds a static shot"; goyang ditambah saat rakit |
| produk muncul tiba-tiba lalu lenyap | produk tidak dipegang sejak frame 1 / tidak ada di acuan | "At the first frame she is already holding …" + `<Picture 4>` produk |
| jari tembus wajah | tangan menyentuh wajah (skincare dioles, kacamata) | pilih produk dan aksi yang tidak menyentuh wajah |
| orang kedua muncul | cermin atau layar memantulkan wajah | plat tanpa cermin |
| huruf kemasan rusak | tulisan panjang di kemasan | label polos/sederhana di gambar produk |
| tampilan seperti iklan | kata cinematic/moody/golden/glowing/bokeh di prompt | kata-kata rekaman HP biasa (§8), rumah biasa yang agak berantakan |
| wajah bule / India | etnis tidak ditulis, atau cuma "brown skin" (terukur di resep lain) | "Indonesian … Southeast Asian face … sawo matang" + acuan wajah |
| suara "ngomong di studio" | vokal kering, jeda hening total | `rakit.py` (EQ HP, pantulan ruang, suasana) |
| suasana putus mendadak di ujung shot | file suasana nyaris senyap (kamar malam: rata-rata -58 dB; uji: satu motor lewat lalu senyap, median -54 dB) | `sfx.py` menolak (median per 0,5 dtk); buat ulang dengan bunyi ajek atau pakai suasana lokasi mirip; `rakit.py` menyambung suasana yang pendek dan menandai jeda nyaris senyap |
| `batas` hanya mencetak satu bagian sepanjang take | jeda take berderau (lantai -39 s.d. -49 dB), tidak turun di bawah -40 dB | ambang otomatis (§6.5); kalau `BELUM KETEMU`: `--ambang -28`/`-22`, `--min 0.25` |
| satu kata salah ucap ("kantor" jadi "kantar") | eleven_v3 sesekali salah ucap | `suara.py cek` pada take utuh + telinga pemilik; take baru dengan nama baru |
| mulut bergerak di jeda tanpa suara | sebelum kalimat (u2, di jeda efek) atau sesudah kalimat (u3) | lihat `-jeda.jpg` (§9); render ulang shot itu dengan seed lain (u3: seed lain menutup bibir) |
| benda di latar bertentangan dengan naskah (AC "mati" tampak menyala) | benda itu ada di plat | buang dari plat, atau tulis keadaannya di prompt (§5) |
| tangan/badan menembus benda dekat lensa, atau benda itu lenyap | benda dekat HP memotong jalur gerak | bersihkan jalur di plat, geser sudut, atau tokoh berhenti sebelum garis benda (§5) |
| suasana kantor terlalu ramai | obrolan kantor 8–10 dB di atas lokasi lain | volume 0,08 (bawaan ruang kantor) |
| bibir makin bergeser ke belakang | trek 6,583 dtk dipasang ke klip 60 fps 6,55 dtk | `rakit.py` memotong trek per shot sepanjang klipnya |
| `DITOLAK: trek … bukan 17k+5` | trek kunci tidak tepat 158 frame | buat ulang dengan `potong-kunci.py buat` |
| `DITOLAK: isi potongan … lebih panjang` | kalimat + jeda > 6,58 dtk | pendekkan kalimat atau jedanya, take baru |
| ujung kata terpotong | potongan take terlalu mepet | beri kelonggaran ±0,02 dtk; cek dengan telinga |
| `kirim.py` diam lalu mati, job tetap jalan | terowongan SSH putus (terjadi di produksi) | `alat/ambil.py <prompt_id>`; jangan kirim ulang |
| `DITOLAK ComfyUI (400)` / node tidak ada | node baru belum terbaca | tunggu `PASANG-SELESAI`, restart ComfyUI |
| `DITOLAK: node belum terbaca di pod: pi-Flow Scheduler, Load LakonLab Adapter` | node ComfyUI-piFlow belum terpasang, ComfyUI belum direstart, atau ComfyUI lebih lama dari 0.45.0 | jalankan `pasang-pod.sh`, baca baris `GAGAL` (clone/checkout piFlow, versi ComfyUI), restart ComfyUI |
| `DITOLAK: pod belum punya pi_h3_2step_adapter.safetensors` / `minimax_h3_ref2va_pruned_int8_convrot.safetensors` | unduhan belum selesai, gagal, atau salah tempat (adapter harus di `models/loras`, UNET di `models/diffusion_models`) | jalankan ulang `pasang-pod.sh` (unduhan dilanjutkan, ukuran dicek per byte), restart ComfyUI |
| `GAGAL: ukuran … harus …` di log pasang | unduhan terpotong | jalankan ulang `pasang-pod.sh` |
| render galat `No module named accelerate` atau `Molmo2CausalLMOutputWithPast … unexpected keyword cache` | `requirements-molmo.txt` Molmo2 belum terpasang (transformers 5.x) | baca baris `GAGAL pip requirements-molmo` di log pasang; pasang ulang, restart ComfyUI |
| tokoh tampak lebih besar / lebih dekat dari prompt | watak pi-H3 (3 dari 7 adegan di uji pi-H3) | lihat strip render pertama; render ulang dengan seed lain atau tulis bingkainya lebih jelas, satu hal sekali (§9); mana yang menolong belum diuji |
| tangan lebih dari dua | ukuran di atas 1,5 MP (uji pi-H3: 2 MP) | `--mp` paling besar 1.5; UGC memakai 0.6 |
| ComfyUI mati saat pasca | RAM pod habis | jangan perbesar potongan pasca; satu job sekali |
| subtitle jadi kotak / font lain | `fonts/` kosong | unduh Lato (§3) |
| `DITOLAK: … sudah ada` saat rakit | nama keluaran dipakai ulang | nama baru (v2, v3) |

## 14. Simpan resep yang berhasil

Begitu satu video jadi: tulis `RESEP.md` (tokoh, voice_id, produk, kit, seed tiap shot, prompt, potongan trek kunci,
rakit.json, catatan gagal). Video berikutnya dengan tokoh yang sama: produk → naskah → (kit produk + plat baru) → take →
trek kunci → render → cek → pasca → rakit. Satu plat lokasi untuk satu shot; jangan memakai ulang klip dari video lain.

## 15. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke folder yang sama dengan nama `UGC-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("UGC-AI.md").read_text(encoding="utf-8")
for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", t, flags=re.S | re.M):
    p = pathlib.Path(jalur); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8")
    print("tulis", p)
for d in ("kit", "suara/audisi", "suara/ambi", "prompt", "mentah", "pasca", "rakit", "final", "cek", "fonts"):
    pathlib.Path(d).mkdir(parents=True, exist_ok=True)
PY
chmod +x alat/*.sh alat/*.py
```

---

## LAMPIRAN: semua skrip dan templat

<<<BERKAS alat/pasang-pod.sh>>>
#!/bin/bash
# pasang-pod.sh: pasang semua yang dibutuhkan resep UGC AI v1.3 (mesin pi-H3 2 langkah: UNET ref2va int8 + adapter pi-H3 +
# node ComfyUI-piFlow, encoder Molmo2, audio T8) di pod GPU baru. Jalankan DI POD sebagai root:
#   scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
#   ssh pod 'tail -f /root/pasang.log'        # tunggu baris PASANG-SELESAI
# Dibuat untuk template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, python di /venv/main).
# Pod lain: COMFY=/jalur/ComfyUI PY=/jalur/python bash pasang-pod.sh
# DLSS (opsional, butuh Wine): DLSS=1 bash pasang-pod.sh   (lihat bab lisensi dan NOTICE.txt). Resep UGC tidak memakai DLSS.
# Yang diunduh: perkiraan ±55 GB, dihitung waktu UNET-nya masih UNET lama (v1.2); belum diukur ulang sesudah ganti ke ref2va
# (UNET ref2va 21,0 GB dan adapter pi-H3 0,5 GB). Disk minimal 120 GB.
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
lap "GPU: $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader)  disk: $(df -h $C | tail -1 | awk '{print $4}') bebas"

# 1. model (jalan di latar, bersamaan dengan node)
mkdir -p $M/ultralytics/bbox $M/diffusion_models $M/loras $M/vae $M/text_encoders/Molmo2-8B-Minimax-H3/projections $M/text_encoders/Molmo2-8B-Minimax-H3/quantization
(
$A -d $M/diffusion_models -o minimax_h3_ref2va_pruned_int8_convrot.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors &
$A -d $M/loras -o pi_h3_2step_adapter.safetensors \
   $H/Lakonik/pi-H3/resolve/main/pi_h3_2step_adapter/diffusion_pytorch_model.safetensors &
$A -d $M/loras -o h3-realism-people-t2v-i2v-r2v.safetensors \
   $H/fal/MiniMax-H3-Realism-People-LoRA/resolve/main/h3-realism-people-t2v-i2v-r2v.safetensors &
$A -d $M/vae -o minimax_h3_video_vae_int8_convrot.safetensors \
   $H/Comfy-Org/MiniMax-H3/resolve/main/vae/minimax_h3_video_vae_int8_convrot.safetensors &
$A -d $M/ultralytics/bbox -o face_yolov8m.pt $H/Bingsu/adetailer/resolve/main/face_yolov8m.pt &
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
# pi-H3: node ComfyUI-piFlow (Lakonik, Apache-2.0) pada commit yang diuji (4355cc4). Clone penuh: commit pendek tidak bisa di-fetch langsung.
# Tanpa requirements tambahan. Isinya "Load LakonLab Adapter" dan "pi-Flow Scheduler".
PIFLOW_COMMIT=4355cc47944e3dbfb175d5f4be3f5af0cfdc08f1
if [ "$(git -C ComfyUI-piFlow rev-parse HEAD 2>/dev/null)" != "$PIFLOW_COMMIT" ]; then
  rm -rf ComfyUI-piFlow && git init -q ComfyUI-piFlow && git -C ComfyUI-piFlow fetch -q --depth 1 https://github.com/Lakonik/ComfyUI-piFlow $PIFLOW_COMMIT \
    && git -C ComfyUI-piFlow checkout -q FETCH_HEAD || gagal "node ComfyUI-piFlow"
fi
lap "piFlow @ $(git -C ComfyUI-piFlow rev-parse --short=7 HEAD 2>/dev/null)"
CV=$(sed -n 's/^__version__ *= *["'"'"']\([^"'"'"']*\).*/\1/p' $C/comfyui_version.py 2>/dev/null)
if [ -z "$CV" ]; then lap "PERINGATAN: versi ComfyUI tidak terbaca ($C/comfyui_version.py); piFlow butuh >= 0.45.0"
elif [ "$(printf '%s\n0.45.0\n' "$CV" | sort -V | head -1)" != "0.45.0" ]; then
  # Terukur 26 Nov 2026: template ComfyUI resmi vast.ai berisi ComfyUI 0.11.1 dengan HEAD terlepas, jadi "git pull" tidak jalan.
  lap "ComfyUI $CV terlalu lama untuk piFlow (>= 0.45.0): dinaikkan ke versi terbaru"
  (cd $C && git fetch -q origin && git checkout -q origin/master && $PY -m pip install -q --root-user-action=ignore -r requirements.txt) \
    || gagal "menaikkan ComfyUI (cd $C && git fetch origin && git checkout origin/master)"
  CV=$(sed -n 's/^__version__ *= *["'"'"']\([0-9.]*\).*/\1/p' $C/comfyui_version.py 2>/dev/null)
  lap "ComfyUI sekarang $CV. WAJIB restart ComfyUI sesudah skrip ini selesai"
else lap "ComfyUI $CV (piFlow butuh >= 0.45.0)"; fi
for d in ComfyUI-KJNodes ComfyUI-VideoHelperSuite comfyui-minimax-h3-audio-T8; do
  [ -f "$d/requirements.txt" ] && $PY -m pip install -q --root-user-action=ignore -r "$d/requirements.txt"
done
# FaceRefine (shot jauh, wajah kecil): Carasibana + Impact Pack + NativeAudioLock. pip dikunci supaya torch/numpy tidak bergeser
$PY -m pip freeze | grep -iE "^(torch|torchvision|torchaudio|numpy|opencv-python|opencv-python-headless|pillow|scipy|onnxruntime)==" > /tmp/kunci.txt
for r in Carasibana/ComfyUI-H3-FaceRefine ltdrdata/ComfyUI-Impact-Pack ltdrdata/ComfyUI-Impact-Subpack; do
  d=$(basename $r); [ -d "$d" ] || git clone -q --depth 1 https://github.com/$r || gagal "clone $r"
done
[ -d ComfyUI-H3-NativeAudioLock ] || { git clone -q --depth 1 https://github.com/Shrek3OnVH5/MiniMax-H3-NativeAudio-MusicVideo-Workflow /tmp/nal \
  && cp -r /tmp/nal/custom_nodes/ComfyUI-H3-NativeAudioLock . || gagal "NativeAudioLock"; }
$PY -m pip install -q --root-user-action=ignore -c /tmp/kunci.txt ultralytics insightface "scenedetect>=0.7" piexif dill || gagal "pip FaceRefine"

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

# Molmo2: requirements-molmo.txt WAJIB (transformers 4.57.1 + accelerate + molmo_utils). Tanpa itu, terukur di uji pi-H3
# (vast RTX 5090, 26 Nov 2026): galat 'No module named accelerate', lalu 'Molmo2CausalLMOutputWithPast ... unexpected keyword
# cache' di transformers 5.x. Dipasang paling akhir supaya versi transformers ini yang tertinggal; torch/numpy tetap dikunci.
# BELUM DIUJI di pod baru dengan susunan node skrip ini: dulu skrip ini sengaja cuma memasang molmo_utils karena transformers
# yang dikunci Molmo2 bentrok dengan node lain. Sesudah pasang, cek log ComfyUI: semua node terbaca (langkah 5) dan render pertama jalan.
if [ -f ComfyUI-Molmo2-H3/requirements-molmo.txt ]; then
  # coba dulu dengan torch/numpy dikunci; kalau pip menolak karena bentrok kunci, ulang persis seperti di uji pi-H3 (tanpa -c)
  if $PY -m pip install -q --root-user-action=ignore -c /tmp/kunci.txt -r ComfyUI-Molmo2-H3/requirements-molmo.txt; then
    lap "requirements-molmo terpasang (torch/numpy dikunci)"
  elif $PY -m pip install -q --root-user-action=ignore -r ComfyUI-Molmo2-H3/requirements-molmo.txt; then
    lap "requirements-molmo terpasang TANPA kunci torch/numpy (cara uji pi-H3); cek versi torch di log ComfyUI"
  else
    gagal "pip requirements-molmo"
  fi
  lap "transformers $($PY -c 'import transformers; print(transformers.__version__)' 2>/dev/null || echo '?')"
else
  gagal "ComfyUI-Molmo2-H3/requirements-molmo.txt tidak ada (clone Molmo2 gagal?)"
fi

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
         ultralytics/bbox/face_yolov8m.pt vae/minimax_h3_video_vae_int8_convrot.safetensors \
         vae/minimax_h3_audio_vae_fp32.safetensors text_encoders/Molmo2-8B-Minimax-H3/molmo2_8b_int8_convrot.safetensors \
         text_encoders/Molmo2-8B-Minimax-H3/projections/molmo2-8b-h3-tap24-phaseb-pilot.safetensors; do
  if [ ! -s "$M/$f" ]; then gagal "tidak ada: $f"
  elif [ "${f##*.}" = "safetensors" ] && [ "$(head -c 9 "$M/$f" | tail -c 1)" != "{" ]; then gagal "rusak (halaman error, bukan safetensors): $f"
  else lap "ada  $(du -h "$M/$f" | cut -f1)  $f"; fi
done
# ukuran persis (byte) dua berkas pi-H3, sama dengan yang dipakai di uji pi-H3
ukuran() { s=$(stat -c %s "$M/$1" 2>/dev/null || echo 0); [ "$s" = "$2" ] && lap "ukuran OK $s  $1" || gagal "ukuran $1: $s byte, harus $2 (unduh ulang)"; }
ukuran diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 20970379616
ukuran loras/pi_h3_2step_adapter.safetensors 503383808

# 5. muat ulang ComfyUI supaya node baru terbaca (aman: pod ini milikmu sendiri, antrean masih kosong)
supervisorctl restart comfyui >/dev/null 2>&1 || lap "restart ComfyUI manual (bukan template vast?)"
sleep 40
N=$(curl -s localhost:18188/object_info 2>/dev/null | $PY -c "import json,sys; d=json.load(sys.stdin); \
  print(sum(k in d for k in ['MolmoH3EncoderLoader','MolmoH3ReferenceToVideo','MiniMaxH3AudioLatentControlT8','MiniMaxH3SigmaShift','ResolutionSelector','ModelAttentionBackend','VHS_VideoCombine','RIFE VFI','H3FaceTrackCrop','MiniMaxH3NativeAudioLock','pi-Flow Scheduler','Load LakonLab Adapter']))" 2>/dev/null)
lap "node resep yang terbaca: ${N:-?} dari 12 (port internal 18188; kalau '?', cek dari laptop lewat terowongan)"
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
  python3 alat/vast.py sewa --ya --maks 0.8     # SEWA termurah ≤$0,8/jam (berbayar), hanya sesudah pemilik bilang ya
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

<<<BERKAS alat/kirim.py>>>
#!/usr/bin/env python3
"""kirim.py: render SATU klip MiniMax H3 (reference-to-video, suara dikunci) ke ComfyUI di pod GPU.

Mesin v1.3: pi-H3 2 langkah (graf dari sesi uji pi-H3 Paket Komplit AI, 26 Nov 2026).
  UNET minimax_h3_ref2va_pruned_int8_convrot (Comfy-Org) + realism 0,5 + adapter pi_h3_2step_adapter (Load LakonLab Adapter),
  encoder Molmo2, SigmaShift 12/3, pi-Flow Scheduler 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6), euler,
  9:16, audio dikunci (T8 lock).
  Ukuran UGC: --mp 0.6 (608x1056), 158 frame per shot. Terukur pada shot u2: 30,3 dtk GPU di vast RTX 5090
  (graf lama 8 langkah 69,7 dtk di pod yang sama). Batas aman pi-H3: --mp 1.5 (di 2 MP muncul tangan ganda).

Pakai (UGC):
  python3 alat/kirim.py --prompt prompt/u1.txt --kunci suara/kunci-u1.wav \
      --ref kit/plat-kamar-pagi.png --ref kit/wajah.png --ref kit/badan.png --ref kit/produk.png \
      --keluar mentah/u1.mp4 [--mp 0.6] [--seed 2611] [--url http://127.0.0.1:8188]

Urutan --ref = <Picture 1..N> di prompt (1-9 gambar). UGC: Picture 1 = plat lokasi shot itu, 2 = wajah, 3 = badan+baju, 4 = produk.
Panjang klip diambil dari trek --kunci (harus tepat N/24 detik dengan N = 17k+5; alat/potong-kunci.py yang membuatnya).
Hasil: <keluar>.mp4 (24 fps mentah) + <keluar>.json (prompt_id, letak berkas di pod untuk pasca.py).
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
    "LoraLoaderModelOnly": ("lora_name", ["h3-realism-people-t2v-i2v-r2v.safetensors"]),
    "Load LakonLab Adapter": ("adapter_name", ["pi_h3_2step_adapter.safetensors"]),
    "VAELoader": ("vae_name", ["minimax_h3_video_vae_int8_convrot.safetensors", "minimax_h3_audio_vae_fp32.safetensors"]),
}
WAJIB_NODE = ("MolmoH3EncoderLoader", "MolmoH3ReferenceToVideo", "MiniMaxH3AudioLatentControlT8", "MiniMaxH3SigmaShift",
              "ResolutionSelector", "ModelAttentionBackend", "VHS_VideoCombine", "pi-Flow Scheduler", "Load LakonLab Adapter")
PASANG = "Jalankan alat/pasang-pod.sh di pod (§7), tunggu PASANG-SELESAI, lalu restart ComfyUI"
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
    a.add_argument("--kunci", required=True, help="trek suara shot ini (wav dari alat/potong-kunci.py)")
    a.add_argument("--keluar", required=True)
    a.add_argument("--seed", type=int, default=7841)
    a.add_argument("--mp", type=float, default=0.6, help="megapiksel 9:16: 0.6 = ±608x1056 (dialog); paling besar 1.5 (batas aman pi-H3)")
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
    if not 1 <= len(o.ref) <= 9:
        sys.exit("DITOLAK: --ref 1 sampai 9 gambar, urut sesuai <Picture 1..N> (Picture 1 = still patokan)")
    for i in range(1, len(o.ref) + 1):
        if f"<Picture {i}>" not in teks:
            print(f"PERINGATAN: prompt tidak menyebut <Picture {i}> ({o.ref[i-1]})", flush=True)
    for p in o.ref + [o.kunci]:
        if not pathlib.Path(p).is_file():
            sys.exit(f"DITOLAK: berkas tidak ada: {p}")
    n = round(durasi(o.kunci) * 24)
    if (n - 5) % 17:
        sys.exit(f"DITOLAK: trek {o.kunci} = {n} frame; harus 17k+5 (UGC: 158). Buat ulang dengan alat/potong-kunci.py")

    info = api(url, "/object_info")
    cek_pod(info)

    # --- isi graf ---
    g = json.loads(GRAF.read_text())
    prefix = o.prefix or f"ugc/{pathlib.Path(o.keluar).stem}-{uuid.uuid4().hex[:4]}"
    g["16"]["inputs"].update(prompt=teks, length=n)
    g["22"]["inputs"]["megapixels"] = o.mp
    for i in range(4):
        g.pop(str(300 + i), None); g["16"]["inputs"].pop(f"ref_images.ref_image_{i}", None)
    for i, r in enumerate(o.ref):
        g[str(300 + i)] = {"class_type": "LoadImage", "inputs": {"image": unggah(url, pathlib.Path(r))}}
        g["16"]["inputs"][f"ref_images.ref_image_{i}"] = [str(300 + i), 0]
    g["711"]["inputs"]["audio"] = unggah(url, pathlib.Path(o.kunci))
    g["37"]["inputs"]["noise_seed"] = o.seed
    g["46"]["inputs"]["filename_prefix"] = prefix
    if o.kering:
        pathlib.Path(o.kering).write_text(json.dumps(g, indent=1))
        sys.exit(f"KERING: graf ditulis ke {o.kering}, tidak dikirim")

    pid = api(url, "/prompt", {"prompt": g, "client_id": "ugc-" + uuid.uuid4().hex[:8]}).get("prompt_id")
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
   "strength": 0.0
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
 "80": {
  "class_type": "Load LakonLab Adapter",
  "inputs": {
   "model": [
    "70",
    0
   ],
   "adapter_name": "pi_h3_2step_adapter.safetensors",
   "adapter_strength": 1.0
  }
 }
}
<<<AKHIR>>>

<<<BERKAS alat/ambil.py>>>
#!/usr/bin/env python3
"""ambil.py: tunggu job ComfyUI selesai lalu unduh hasilnya, kalau pengirim kirim.py mati di tengah (job tetap jalan di pod).

  python3 alat/ambil.py <prompt_id> <keluar.mp4> <frame_n> [--url http://127.0.0.1:8188]

prompt_id ada di baris "kirim <id>" log kirim.py. Menulis <keluar>.json seperti kirim.py (untuk pasca.py).
Keluar dengan GAGAL kalau job error, atau belum selesai dalam 40 menit. Terukur 25 Nov 2026: kirim.py mati
diam-diam saat terowongan putus, job-nya tetap selesai di pod dan diambil dengan alat ini (tidak dikirim ulang).
"""
import argparse, json, pathlib, subprocess, sys, time, urllib.request

a = argparse.ArgumentParser()
a.add_argument("prompt_id"); a.add_argument("keluar"); a.add_argument("frame_n", type=int)
a.add_argument("--url", default="http://127.0.0.1:8188")
o = a.parse_args()
pid, keluar, n, url = o.prompt_id, pathlib.Path(o.keluar), o.frame_n, o.url.rstrip("/")


def get(j, t=60, mentah=False):
    r = urllib.request.urlopen(url + j, timeout=t).read()
    return r if mentah else json.loads(r)


t0 = time.time()
while True:
    if time.time() - t0 > 2400:
        sys.exit(f"GAGAL: {pid} belum selesai dalam 40 mnt (cek terowongan dan log ComfyUI di pod)")
    try:
        h = get(f"/history/{pid}", 30).get(pid)
    except Exception as e:
        print("cek gagal, coba lagi:", e, flush=True); time.sleep(20); continue
    if not h:  # job yang masih antre memang kosong di /history
        time.sleep(20); continue
    st = h.get("status", {})
    if st.get("status_str") == "error":
        sys.exit("GAGAL render: " + json.dumps(st.get("messages", []))[-1500:])
    if not st.get("completed"):
        time.sleep(20); continue
    hasil = h.get("outputs", {}).get("46", {}).get("gifs", [])
    if not hasil:
        sys.exit("GAGAL: job selesai tanpa berkas video (cek log pod)")
    f = hasil[0]
    for coba in range(4):
        data = get(f"/view?filename={f['filename']}&subfolder={f['subfolder']}&type=output", 900, True)
        keluar.parent.mkdir(parents=True, exist_ok=True); keluar.write_bytes(data)
        pk = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", str(keluar)], capture_output=True, text=True).stdout.strip()
        if pk == str(n):
            break
        print(f"unduhan terpotong ({pk}/{n}), ulang", flush=True)
    else:
        sys.exit("GAGAL: unduhan terpotong terus")
    ms = {m[0]: m[1].get("timestamp", 0) for m in st.get("messages", [])}
    dtk = (ms.get("execution_success", 0) - ms.get("execution_start", 0)) / 1000
    keluar.with_suffix(".json").write_text(json.dumps({"prompt_id": pid, "frame_n": n,
        "di_pod": f"output/{f['subfolder']}/{f['filename']}".replace("//", "/"), "detik_gpu": dtk}, indent=1))
    print(f"JADI {keluar}  {n} frame, {dtk:.0f} dtk GPU, {len(data) / 1e6:.1f} MB", flush=True)
    break
<<<AKHIR>>>

<<<BERKAS alat/rantai.sh>>>
#!/bin/bash
# rantai.sh: dua tahap TERPISAH, masing-masing satu job sekali dan berhenti di galat pertama.
#   1) render: render shot di antrean yang belum ada, lalu buat lembar periksa tiap shot (alat/lembar.sh). TIDAK memasca.
#   2) pasca:  RIFE 60 fps HANYA untuk shot yang disebut namanya (yang sudah lolos cek lembar).
# Jalankan dari folder proyek, SESUDAH shot pertama dirender di depan, diperiksa, dan disetujui pemilik:
#   nohup bash alat/rantai.sh render rakit/antrean.txt > rantai.log 2>&1 < /dev/null & P=$!
#   while kill -0 $P 2>/dev/null; do sleep 30; done; tail -n 20 rantai.log      (setsid tidak ada di Mac; nohup cukup)
#   ... periksa cek/<nama>-strip.jpg, -mulut.jpg, -jeda.jpg tiap shot (§9); shot gagal dirender ulang dengan nama baru ...
#   nohup bash alat/rantai.sh pasca rakit/antrean.txt u1 u2 u3-v2 u4 > pasca.log 2>&1 < /dev/null & P=$!
# antrean.txt (templat/antrean.txt): satu baris per shot
#   <nama> <seed> <prompt> <kunci> <ref1> [<ref2> ...]      ref urut = <Picture 1..N> di prompt
# Shot yang mentah/<nama>.json-nya sudah ada dilewati; pasca yang pasca/<nama>-60.mp4-nya sudah ada dilewati.
# Nama di tahap pasca harus ada di antrean.txt dan sudah dirender (mentah/<nama>.json ada).
# URL ComfyUI: URL=http://127.0.0.1:8188 (bawaan, lewat terowongan). Host SSH pod: SSH=pod (bawaan).
set -u
PAKAI="pakai: bash alat/rantai.sh render rakit/antrean.txt   |   bash alat/rantai.sh pasca rakit/antrean.txt <nama> [<nama> ...]"
TAHAP=${1:-}; Q=${2:-}
case $TAHAP in render|pasca) ;; *) echo "$PAKAI"; exit 2;; esac
[ -f "$Q" ] || { echo "antrean tidak ada: $Q"; echo "$PAKAI"; exit 2; }
shift 2
U=${URL:-http://127.0.0.1:8188}; H=${SSH:-pod}
echo $$ > "rantai-$TAHAP.pid"
mkdir -p mentah pasca cek
lap() { echo "[$(date +%T)] $*"; }

if [ "$TAHAP" = render ]; then
  while read -r nm seed prompt kunci refs; do
    [ -z "${nm:-}" ] && continue; case $nm in \#*) continue;; esac
    if [ -f "mentah/$nm.json" ]; then lap "$nm sudah ada"; continue; fi
    arg=(); for r in $refs; do arg+=(--ref "$r"); done
    lap "kirim $nm (seed $seed)"
    python3 alat/kirim.py --prompt "$prompt" --kunci "$kunci" "${arg[@]}" --mp 0.6 --seed "$seed" --url "$U" \
      --keluar "mentah/$nm.mp4" > "mentah/$nm.log" 2>&1 < /dev/null
    if ! grep -q "^JADI" "mentah/$nm.log"; then
      if grep -qE "GAGAL|DITOLAK" "mentah/$nm.log"; then lap "GAGAL $nm"; cat "mentah/$nm.log"; exit 1; fi
      id=$(awk '/^kirim /{print $2}' "mentah/$nm.log")
      [ -z "$id" ] && { lap "GAGAL $nm: tidak ada prompt_id di log"; cat "mentah/$nm.log"; exit 1; }
      n=$(awk '/^kirim /{print $3}' "mentah/$nm.log")
      lap "pengirim $nm terputus, ambil job $id dari pod"
      python3 alat/ambil.py "$id" "mentah/$nm.mp4" "$n" --url "$U" >> "mentah/$nm.log" 2>&1 < /dev/null || { lap "GAGAL ambil $nm"; tail -5 "mentah/$nm.log"; exit 1; }
    fi
    tail -1 "mentah/$nm.log"
    KUNCI="$kunci" bash alat/lembar.sh "mentah/$nm.mp4" < /dev/null || { lap "GAGAL lembar $nm"; exit 1; }
  done < "$Q"
  lap "RENDER SELESAI. Periksa lembar tiap shot (§9), lalu: bash alat/rantai.sh pasca $Q <nama shot yang lolos ...>"
  exit 0
fi

[ $# -ge 1 ] || { echo "tahap pasca butuh nama shot yang sudah lolos cek, mis. u1 u2 u3-v2 u4"; echo "$PAKAI"; exit 2; }
for nm in "$@"; do
  awk -v n="$nm" '$1==n{f=1} END{exit !f}' "$Q" || { lap "DITOLAK: $nm tidak ada di $Q"; exit 1; }
  [ -f "mentah/$nm.json" ] || { lap "DITOLAK: mentah/$nm.json belum ada (render dulu)"; exit 1; }
done
for nm in "$@"; do
  [ -f "pasca/$nm-60.mp4" ] && { lap "pasca $nm sudah ada"; continue; }
  lap "pasca $nm"
  python3 alat/pasca.py "mentah/$nm.json" "pasca/$nm-60.mp4" --ssh "$H" --url "$U" --tanpa-dlss > "pasca/$nm.log" 2>&1 < /dev/null \
    || { lap "GAGAL pasca $nm"; tail -5 "pasca/$nm.log"; exit 1; }
  tail -1 "pasca/$nm.log"
done
lap "PASCA SELESAI"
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
TAG = "pasca-" + uuid.uuid4().hex[:6]; ANT = f"{C}/output/drama"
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
m = frame_pod(r60); target = (n - 1) * 5 // 2 + 1  # 158 frame mentah -> 393 frame 60 fps (terukur di produksi dan di uji)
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

<<<BERKAS alat/suara.py>>>
#!/usr/bin/env python3
"""suara.py: suara UGC lewat ElevenLabs, SATU suara, semua baris dalam SATU take.

  python3 alat/suara.py cari [--bahasa id] [--jenis perempuan|laki-laki] [--usia muda|paruh|tua] [--gaya conversational|semua]
                             [--cari "<kata>"] [--n 15] [--unduh]
      cari calon suara di Voice Library (gratis, tanpa karakter). Mencetak voice_id, nama, aksen, umur, gaya, deskripsi.
      --unduh menyimpan contoh suara bawaan tiap calon ke suara/cari/<voice_id>.mp3 (gratis; contohnya sering bahasa lain).
      Daftar lengkap disimpan di suara/cari/cari-<jam>.json.
  python3 alat/suara.py audisi suara/dialog.json <voice_id> [<voice_id> ...] [--baris 3]
      baris ke-N naskah dibacakan tiap calon suara -> suara/audisi/<voice_id>.mp3 (berbayar, kecil)
  python3 alat/suara.py take suara/dialog.json suara/take.mp3
      semua baris disambung (dipisah baris kosong) jadi satu take, lalu dicetak bagian bicara terukur
      (alat/potong-kunci.py batas --dialog, ambang otomatis)
  python3 alat/suara.py cek suara/dialog.json suara/take.mp3 [--model scribe_v1] [--transkrip <berkas>]
      dengar ulang take UTUH lewat ElevenLabs Speech-to-Text (Scribe, berbayar kecil per menit audio), lalu bandingkan
      kata demi kata dengan naskah dan TANDAI kata yang beda (terukur di uji 26 Nov: "kantor" diucapkan "kantar").
      Transkrip disimpan di <take>.transkrip.json; kalau berkas itu sudah ada, dipakai lagi tanpa memanggil API.
      --transkrip: bandingkan transkrip yang sudah ada (JSON Scribe, JSON {"text": ...}, atau .txt) tanpa memanggil API,
      mis. transkrip dari agen lain yang bisa mendengar.

Setelan yang terukur di produksi (25 Nov 2026): model eleven_v3, endpoint text-to-speech/<voice_id>,
language_code "id", stability 0.0, similarity_boost 0.8, satu take untuk keempat baris.
Terukur di uji (26 Nov 2026): suara Voice Library bisa langsung dipakai lewat voice_id di text-to-speech tanpa
"Add to My Voices" (3 calon, ketiganya jadi).
dialog.json: lihat templat/dialog.json ("voice_id", "model_id", "language_code", "settings", "baris": [{"shot","tempat","teks"}]).
Kunci: variabel ELEVENLABS_API_KEY, atau baris pertama ~/.elevenlabs_key. Kunci tidak pernah dicetak.
"""
import difflib, json, os, pathlib, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, uuid

API = "https://api.elevenlabs.io"


def kunci():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    p = pathlib.Path.home() / ".elevenlabs_key"
    if not k and p.exists():
        isi = p.read_text().split()
        k = isi[0] if isi else ""
    if not k:
        sys.exit("BELUM ADA KUNCI: pemilik menyimpan kunci ElevenLabs sendiri di ~/.elevenlabs_key (lihat bab Suara)")
    return k


def minta(req, timeout=300):
    try:
        return urllib.request.urlopen(req, timeout=timeout).read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs menolak ({e.code}): {e.read().decode(errors='replace')[:600]}")


def durasi(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)


def tts(voice_id, teks, cfg, keluar):
    badan = {"text": teks, "model_id": cfg.get("model_id", "eleven_v3"), "language_code": cfg.get("language_code", "id"),
             "voice_settings": {"stability": 0.0, "similarity_boost": 0.8, **cfg.get("settings", {})}}
    req = urllib.request.Request(f"{API}/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                                 data=json.dumps(badan).encode(),
                                 headers={"xi-api-key": kunci(), "Content-Type": "application/json"})
    data = minta(req)
    keluar = pathlib.Path(keluar); keluar.parent.mkdir(parents=True, exist_ok=True); keluar.write_bytes(data)
    d = durasi(keluar)
    print(f"JADI {keluar}  {d:.2f} dtk", flush=True)
    return keluar, d


def opsi(a, nama, bawaan=None):
    if nama in a:
        i = a.index(nama)
        if i + 1 >= len(a):
            sys.exit(f"DITOLAK: {nama} butuh nilai")
        v = a[i + 1]; del a[i:i + 2]
        return v
    return bawaan


# ---------- cari ----------
JENIS = {"perempuan": "female", "laki-laki": "male", "laki": "male"}
USIA = {"muda": "young", "paruh": "middle_aged", "tua": "old"}


def baris_calon(v):
    desk = re.sub(r"\s+", " ", v.get("description") or "")[:110]
    return (f"{v.get('voice_id')}  {v.get('name', '')}\n"
            f"    {v.get('gender', '-')}, {v.get('age', '-')}, aksen {v.get('accent', '-')}, {v.get('locale') or v.get('language', '-')}, "
            f"gaya {v.get('use_case', '-')}/{v.get('descriptive', '-')}, dipakai {v.get('cloned_by_count', '-')} orang\n"
            f"    {desk}")


def cari(a):
    q = {"page_size": opsi(a, "--n", "15"), "language": opsi(a, "--bahasa", "id")}
    j = opsi(a, "--jenis"); u = opsi(a, "--usia"); g = opsi(a, "--gaya", "conversational"); s = opsi(a, "--cari")
    if j: q["gender"] = JENIS.get(j, j)
    if u: q["age"] = USIA.get(u, u)
    if g != "semua": q["use_cases"] = g
    if s: q["search"] = s
    req = urllib.request.Request(f"{API}/v1/shared-voices?{urllib.parse.urlencode(q)}", headers={"xi-api-key": kunci()})
    hasil = json.loads(minta(req, 60))
    voices = hasil.get("voices", [])
    folder = pathlib.Path("suara/cari"); folder.mkdir(parents=True, exist_ok=True)
    simpan = folder / f"cari-{time.strftime('%H%M%S')}.json"
    simpan.write_text(json.dumps(voices, ensure_ascii=False, indent=1))
    print(f"{len(voices)} calon ({', '.join(f'{k}={v}' for k, v in q.items())}); daftar lengkap: {simpan}")
    for v in voices:
        print(baris_calon(v))
        if "--unduh" in a and v.get("preview_url"):
            f = folder / f"{v['voice_id']}.mp3"
            f.write_bytes(minta(urllib.request.Request(v["preview_url"]), 120))
            print(f"    contoh: {f}")
    print("Pilih 2-3 calon yang cocok dengan kriteria §6.2, lalu audisi dengan naskahmu sendiri (alat/suara.py audisi).\n"
          "Cek syarat pemakaian tiap suara di halaman Voice Library sebelum dipakai untuk konten komersial.")


# ---------- cek ucapan ----------
SATUAN = ["nol", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas"]


def terbilang(n):
    if n < 12: return SATUAN[n]
    if n < 20: return SATUAN[n - 10] + " belas"
    if n < 100: return SATUAN[n // 10] + " puluh" + (" " + terbilang(n % 10) if n % 10 else "")
    if n < 200: return "seratus" + (" " + terbilang(n % 100) if n % 100 else "")
    if n < 1000: return SATUAN[n // 100] + " ratus" + (" " + terbilang(n % 100) if n % 100 else "")
    return str(n)


def kata(teks):
    """Kata-kata yang dibandingkan: tanpa [tag ekspresi], huruf kecil, tanpa tanda baca, angka ditulis dengan huruf."""
    t = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", teks).lower().replace("-", " ")
    t = re.sub(r"\d+", lambda m: " " + terbilang(int(m.group())) + " ", t)
    return re.findall(r"[a-z]+", t)


def kata_dengar(tr):
    """Transkrip -> [(kata, detik atau None)]. Terima JSON Scribe (words), JSON {"text"}, atau teks biasa."""
    if isinstance(tr, dict) and tr.get("words"):
        hasil = []
        for w in tr["words"]:
            if w.get("type", "word") != "word":
                continue
            for k in kata(w.get("text", "")):
                hasil.append((k, w.get("start")))
        return hasil
    teks = tr.get("text", "") if isinstance(tr, dict) else str(tr)
    return [(k, None) for k in kata(teks)]


def banding(baris, dengar):
    """baris: teks naskah per baris; dengar: [(kata, detik)]. Kembalikan daftar beda (baris_ke, naskah, terdengar, detik)."""
    naskah, asal = [], []
    for i, b in enumerate(baris, 1):
        for k in kata(b):
            naskah.append(k); asal.append(i)
    d_kata = [k for k, _ in dengar]
    beda = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, naskah, d_kata, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        bar = asal[i1] if i1 < len(asal) else asal[-1]
        detik = next((dengar[j][1] for j in range(j1, min(j2 + 1, len(dengar))) if dengar[j][1] is not None), None)
        if detik is None and j1 > 0 and dengar[j1 - 1][1] is not None:
            detik = dengar[j1 - 1][1]
        beda.append((bar, " ".join(naskah[i1:i2]) or "-", " ".join(d_kata[j1:j2]) or "-", detik))
    return beda


def scribe(take, model, bahasa):
    b = uuid.uuid4().hex
    bagian = b""
    for nama, nilai in (("model_id", model), ("language_code", bahasa), ("tag_audio_events", "false"),
                        ("timestamps_granularity", "word")):
        bagian += f"--{b}\r\nContent-Disposition: form-data; name=\"{nama}\"\r\n\r\n{nilai}\r\n".encode()
    bagian += (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{take.name}\"\r\n"
               f"Content-Type: application/octet-stream\r\n\r\n").encode() + take.read_bytes() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(f"{API}/v1/speech-to-text", data=bagian,
                                 headers={"xi-api-key": kunci(), "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.loads(minta(req, 600))


def cek(cfg, take, a):
    model = opsi(a, "--model", "scribe_v1"); sumber = opsi(a, "--transkrip")
    baris = [b["teks"] for b in cfg["baris"]]
    if sumber:
        p = pathlib.Path(sumber); isi = p.read_text(encoding="utf-8")
        try:
            tr = json.loads(isi)
        except ValueError:
            tr = isi
        print(f"transkrip dari {p} (tanpa memanggil API)")
    else:
        simpan = take.with_name(take.stem + ".transkrip.json")
        if simpan.exists():
            tr = json.loads(simpan.read_text(encoding="utf-8"))
            print(f"transkrip {simpan} sudah ada, dipakai lagi (hapus berkas itu sendiri kalau ingin transkrip baru)")
        else:
            print(f"Scribe ({model}) mendengar {take} utuh ({durasi(take):.2f} dtk) ...", flush=True)
            tr = scribe(take, model, cfg.get("language_code", "id"))
            simpan.write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"transkrip disimpan: {simpan}")
    if isinstance(tr, dict) and tr.get("text"):
        print("terdengar:", tr["text"])
    beda = banding(baris, kata_dengar(tr))
    if not beda:
        print("COCOK: semua kata naskah terdengar sama di transkrip.")
    else:
        print(f"TANDAI {len(beda)} tempat (naskah -> terdengar):")
        for bar, n, d, t in beda:
            print(f"  baris {bar}" + (f" sekitar {t:.2f} dtk" if isinstance(t, (int, float)) else "") + f":  \"{n}\" -> \"{d}\"")
    print("Transkripsi bisa salah sendiri dan bisa 'membetulkan' kata yang salah ucap. Tiap tanda: dengarkan detik itu.\n"
          "Kata yang benar-benar salah ucap -> take baru (nama baru). Telinga pemilik tetap pemeriksa terakhir.")
    return beda


def main():
    a = sys.argv[1:]
    if a and a[0] == "cari":
        return cari(a[1:])
    if len(a) < 3 or a[0] not in ("audisi", "take", "cek"):
        sys.exit(__doc__)
    cfg = json.loads(pathlib.Path(a[1]).read_text(encoding="utf-8"))
    baris = [b["teks"] for b in cfg["baris"]]
    if a[0] == "cek":
        cek(cfg, pathlib.Path(a[2]), a[3:])
        return
    if a[0] == "take":
        vid = cfg.get("voice_id", "")
        if not vid or vid.startswith("<"):
            sys.exit("DITOLAK: isi voice_id pilihan pemilik di dialog.json (hasil audisi), bukan placeholder")
        if pathlib.Path(a[2]).exists():
            sys.exit(f"DITOLAK: {a[2]} sudah ada. Take baru = nama baru (take-v2.mp3, ...).")
        f, d = tts(vid, "\n\n".join(baris), cfg, a[2])
        subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("potong-kunci.py")), "batas", str(f), "--dialog", a[1]])
        print("Cocokkan tiap bagian dengan kalimat naskah, lalu pakai angkanya di alat/potong-kunci.py (take:<mulai>:<selesai>).\n"
              f"Lalu periksa kata: python3 alat/suara.py cek {a[1]} {f}")
        return
    n = int(opsi(a, "--baris", str(min(3, len(baris)))))
    calon = a[2:]
    print(f"audisi baris {n}: {baris[n - 1]}")
    for vid in calon:
        tts(vid, baris[n - 1], cfg, f"suara/audisi/{vid}.mp3")
    print("Pemilik MENDENGAR semua calon, lalu memilih satu. voice_id pilihan ditulis ke dialog.json.")


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/sfx.py>>>
#!/usr/bin/env python3
"""sfx.py: efek suara dan suasana ruangan lewat ElevenLabs Sound Effects (sound-generation).

  python3 alat/sfx.py "<deskripsi bahasa Inggris>" <detik> <keluar.mp3> [--pengaruh 0.6] [--efek | --suasana]
  python3 alat/sfx.py --cek <berkas.mp3> [--efek | --suasana]      # ukur berkas yang sudah ada, tanpa API

Setelan yang terukur di produksi (25 Nov 2026):
  efek pendek (es dikocok di tumbler): 1,4 dtk, --pengaruh 0.6
  suasana ruangan per lokasi (kipas, dapur, kantor): 7 dtk, --pengaruh 0.5
Contoh deskripsi yang dipakai: templat/sfx.txt.

Gerbang "nyaris senyap" (hasil yang gagal DITOLAK, buat ulang dengan deskripsi lain atau pakai suasana lokasi mirip):
  - suasana (3 dtk atau lebih, atau --suasana): MEDIAN keras per 0,5 dtk harus -48 dB atau lebih. Rata-rata tidak dipakai,
    karena satu bunyi keras mengangkatnya. Terukur di uji 26 Nov: suasana kamar "motor lewat sekali" rata-rata -37,7 dB
    (lolos gerbang lama) padahal per 0,5 dtk -52 -51 -50 -26 -43 -55 -56 ... (median -54): di video jadi jedanya senyap.
    Suasana yang bagus di uji yang sama: median -38 (dapur), -41 (kantor), -43 (kamar, deskripsi bunyi ajek).
  - efek pendek (di bawah 3 dtk, atau --efek): rata-rata -50 dB atau lebih (efek memang disusul hening).
Minta bunyi yang AJEK di deskripsi suasana ("a constant soft hum ... continuous and even from start to end"), bukan
kejadian sesekali (motor lewat, tokek, pintu): kejadian sesekali = sisanya senyap.
Kunci: variabel ELEVENLABS_API_KEY, atau baris pertama ~/.elevenlabs_key. Kunci tidak pernah dicetak.
"""
import array, json, math, os, pathlib, re, subprocess, sys, urllib.error, urllib.request

BATAS_SUASANA = -48.0
BATAS_EFEK = -50.0


def per_jendela(f, w=0.5):
    """RMS (dB) tiap jendela w detik, mono 16 kHz."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = array.array("h"); a.frombytes(raw); n = int(16000 * w)
    return [10 * math.log10(sum(x * x for x in a[i:i + n]) / n / 32768 ** 2 + 1e-12) for i in range(0, len(a) - n + 1, n)]


def ukur(f, mode):
    """Cetak ukuran; kembalikan pesan tolak (str) atau None kalau lolos."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    rata = float((re.findall(r"mean_volume: (-?[0-9.]+)", log) or ["-99"])[0])
    puncak = float((re.findall(r"max_volume: (-?[0-9.]+)", log) or ["-99"])[0])
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                             capture_output=True, text=True).stdout or 0)
    if mode is None:
        mode = "suasana" if d >= 3 else "efek"
    print(f"{f}  {d:.2f} dtk  rata-rata {rata} dB  puncak {puncak} dB  ({mode})")
    if mode == "efek":
        return None if rata >= BATAS_EFEK else f"efek nyaris senyap (rata-rata {rata} dB, batas {BATAS_EFEK:g})"
    j = per_jendela(f)
    if not j:
        return "berkas terlalu pendek untuk suasana"
    med = sorted(j)[len(j) // 2]
    sepi = 100 * sum(x < BATAS_SUASANA for x in j) / len(j)
    print("  per 0,5 dtk: " + " ".join(f"{x:.0f}" for x in j))
    print(f"  median {med:.1f} dB, {sepi:.0f}% jendela di bawah {BATAS_SUASANA:g} dB")
    if med < BATAS_SUASANA:
        return (f"suasana nyaris senyap (median {med:.1f} dB, {sepi:.0f}% jendela di bawah {BATAS_SUASANA:g} dB; "
                "kalau ada bunyi keras, itu cuma kejadian sesekali)")
    return None


def main():
    a = sys.argv[1:]
    mode = "efek" if "--efek" in a else ("suasana" if "--suasana" in a else None)
    a = [x for x in a if x not in ("--efek", "--suasana")]
    if a[:1] == ["--cek"] and len(a) >= 2:
        tolak = ukur(pathlib.Path(a[1]), mode)
        if tolak:
            sys.exit(f"KOSONG: {a[1]} {tolak}. Buat ulang dengan deskripsi bunyi yang ajek, atau pakai suasana lokasi yang mirip.")
        print("LOLOS")
        return
    if len(a) < 3:
        sys.exit(__doc__)
    teks, detik, keluar = a[0], float(a[1]), pathlib.Path(a[2])
    pengaruh = float(a[a.index("--pengaruh") + 1]) if "--pengaruh" in a else 0.5
    if mode is None:
        mode = "suasana" if detik >= 3 else "efek"
    if keluar.exists():
        sys.exit(f"DITOLAK: {keluar} sudah ada. Versi baru = nama baru (mis. kamar-v2.mp3).")
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    p = pathlib.Path.home() / ".elevenlabs_key"
    if not k and p.exists():
        isi = p.read_text().split()
        k = isi[0] if isi else ""
    if not k:
        sys.exit("BELUM ADA KUNCI: pemilik menyimpan kunci ElevenLabs sendiri di ~/.elevenlabs_key")
    req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation",
                                 data=json.dumps({"text": teks, "duration_seconds": detik, "prompt_influence": pengaruh}).encode(),
                                 headers={"xi-api-key": k, "Content-Type": "application/json"})
    try:
        data = urllib.request.urlopen(req, timeout=300).read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs menolak ({e.code}): {e.read().decode()[:600]}")
    keluar.parent.mkdir(parents=True, exist_ok=True); keluar.write_bytes(data)
    tolak = ukur(keluar, mode)
    if tolak:
        sys.exit(f"KOSONG: {keluar} {tolak}. Buat ulang dengan deskripsi bunyi yang ajek (nama baru), atau pakai suasana lokasi yang mirip.")
    print("JADI")


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/potong-kunci.py>>>
#!/usr/bin/env python3
"""potong-kunci.py: buat trek kunci SATU shot (dipakai kirim.py --kunci) dari take ElevenLabs, tepat N frame.

  python3 alat/potong-kunci.py batas suara/take.mp3 [--dialog suara/dialog.json] [--min 0.25] [--ambang auto|-30]
      cetak bagian bicara di take, untuk memilih detik potong tiap kalimat. Jeda = hening di bawah ambang >= 0,35 dtk.
      --min 0.25 memecah juga jeda pendek di tengah kalimat (tempat menyisipkan efek suara, seperti shot u3).
      --dialog: jumlah baris naskah dipakai sebagai syarat (bagian bicara minimal sebanyak baris naskah).
      --ambang auto (bawaan): dicoba -40, -35, -30, -25 dB berurutan; yang dipakai ambang PERTAMA yang memberi
        bagian sebanyak baris naskah atau lebih DAN tidak ada bagian yang lebih panjang dari satu shot
        (158/24 - 0,30 = 6,28 dtk). Take yang jedanya berderau (lantai derau -39 s.d. -49 dB, terukur di uji 26 Nov)
        tidak punya jeda di bawah -40 dB; di take itu yang terpakai -30.
      --ambang -30: ambang tetap, tanpa mencoba yang lain.

  python3 alat/potong-kunci.py buat suara/take.mp3 suara/kunci-u1.wav [--frame 158] [--ambang auto] <potongan> [<potongan> ...]
      potongan disambung berurutan, lalu ekornya diisi hening sampai tepat frame/24 detik:
        hening:<dtk>               hening, mis. hening:0.30 (jeda awal sebelum kata pertama)
        take:<mulai>:<selesai>     sepotong take, detik dari perintah "batas"
        sfx:<berkas>:<volume>      efek suara utuh, mis. sfx:suara/es-kocok.mp3:0.8

  python3 alat/potong-kunci.py jeda suara/kunci-u2.wav [--ambang -30]
      cetak detik periksa di dalam tiap jeda trek kunci (sebelum kalimat pertama, di antara kalimat, di sekitar efek,
      sesudah kalimat terakhir). Dipakai alat/lembar.sh (KUNCI=...) untuk memeriksa bibir DIAM di jeda.

Contoh produksi (25 Nov 2026, 158 frame = 6,583 dtk per shot, jeda awal 0,30 dtk):
  buat take.mp3 kunci-u1.wav hening:0.30 take:0:5.76
  buat take.mp3 kunci-u3.wav hening:0.30 take:11.22:12.94 hening:0.34 take:13.24:13.86 hening:0.15 \
       sfx:suara/es-kocok.mp3:0.8 hening:0.20 take:14.17:16.03
Sesudah jadi, alat mencetak jam bicara di trek itu (hening >= 0,12 dtk, ambang yang sama dengan take; take yang
bersih memakai -40 dB seperti produksi). Jam itu yang ditulis di prompt H3 ("At 00:00.370 ...",
"... from 00:00.370 to 00:05.730") dan di subtitle.
<frame> harus 17k+5 (UGC memakai 158). Trek ditulis 48 kHz stereo PCM.
"""
import array, json, math, pathlib, re, subprocess, sys, tempfile

TANGGA = (-40, -35, -30, -25)


def durasi(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)


def bicara(f, db, minimal):
    d = durasi(f)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", f"silencedetect=noise={db}dB:d={minimal}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    mulai = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    akhir = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    t, keping = 0.0, []
    for s, e in zip(mulai, akhir + [d] * (len(mulai) - len(akhir))):
        if s - t > 0.05: keping.append((t, s))
        t = e
    if d - t > 0.05: keping.append((t, d))
    return keping, d


def lantai(f, w=0.05):
    """Lantai derau take: persentil ke-5 RMS per 50 ms (dB). Hening digital = -120."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = array.array("h"); a.frombytes(raw); n = int(16000 * w)
    db = sorted(10 * math.log10(sum(x * x for x in a[i:i + n]) / n / 32768 ** 2 + 1e-12) for i in range(0, len(a) - n + 1, n))
    return db[int(0.05 * (len(db) - 1))] if db else -120.0


def pilih_ambang(f, minimal, baris, maks):
    """Coba TANGGA berurutan. Kembalikan (ambang, keping, durasi, riwayat); ambang None kalau tidak ada yang lolos."""
    riwayat = []
    for db in TANGGA:
        keping, d = bicara(f, db, minimal)
        panjang = max((e - s for s, e in keping), default=0)
        ok = panjang <= maks and (baris is None or len(keping) >= baris)
        riwayat.append((db, len(keping), panjang, ok))
        if ok:
            return db, keping, d, riwayat
    return None, keping, d, riwayat


def opsi(a, nama, bawaan=None):
    """Ambil '--nama nilai' dari daftar argumen a (a diubah)."""
    if nama in a:
        i = a.index(nama)
        if i + 1 >= len(a):
            sys.exit(f"DITOLAK: {nama} butuh nilai")
        v = a[i + 1]; del a[i:i + 2]
        return v
    return bawaan


def ff(*arg):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *arg], check=True, stdin=subprocess.DEVNULL)


def main():
    a = sys.argv[1:]
    perintah = a[0] if a else ""
    if perintah == "batas" and len(a) >= 2:
        minimal = float(opsi(a, "--min", "0.35"))
        ambang = opsi(a, "--ambang", "auto")
        dialog = opsi(a, "--dialog")
        n = int(opsi(a, "--frame", "158"))
        f = a[1]
        baris = len(json.loads(pathlib.Path(dialog).read_text())["baris"]) if dialog else None
        maks = n / 24 - 0.30
        lt = lantai(f)
        print(f"{f}: lantai derau (persentil 5 RMS per 50 ms) {lt:.1f} dB" +
              ("  (berderau: jeda tidak turun di bawah -40 dB)" if lt > -50 else ""))
        if ambang == "auto":
            db, keping, d, riwayat = pilih_ambang(f, minimal, baris, maks)
            for x, k, p, ok in riwayat:
                print(f"  ambang {x} dB: {k} bagian, terpanjang {p:.2f} dtk  " +
                      ("DIPAKAI" if ok else ("lebih panjang dari satu shot" if p > maks else f"kurang dari {baris} baris naskah")))
            if db is None:
                sys.exit(f"BELUM KETEMU: tidak ada ambang {TANGGA} yang memecah take ini per kalimat (ada bagian lebih dari {maks:.2f} dtk"
                         + (f" atau kurang dari {baris} bagian" if baris else "") + "). Coba ambang lain sendiri, mis. "
                         f"--ambang -28 atau --ambang -22, dan/atau --min 0.25. Kalau tetap gagal, dengarkan take-nya dan tulis "
                         "detik potongnya sendiri, atau buat take baru.")
        else:
            db = float(ambang)
            keping, d = bicara(f, db, minimal)
        print(f"{f}  {d:.2f} dtk. Bagian bicara (hening {db} dB >= {minimal} dtk):")
        for i, (s, e) in enumerate(keping, 1):
            print(f"  {i:2d}  take:{s:.2f}:{e:.2f}   ({e - s:.2f} dtk)" + ("   LEBIH PANJANG DARI SATU SHOT" if e - s > maks else ""))
        if ambang != "auto":
            panjang = max((e - s for s, e in keping), default=0)
            if panjang > maks or (baris and len(keping) < baris):
                print(f"PERINGATAN: dengan ambang {db} dB take ini belum terpecah per kalimat. Coba ambang lain "
                      f"(mis. --ambang {db + 5:g} atau --ambang auto) dan/atau --min 0.25.")
        print("Satu kalimat bisa terdiri dari beberapa bagian (jeda di tengah kalimat). Dengarkan kalau ragu.")
        return
    if perintah == "jeda" and len(a) >= 2:
        db = float(opsi(a, "--ambang", "-30"))
        keping, d = bicara(a[1], db, 0.12)
        batas_jeda = [0.0] + [x for s, e in keping for x in (s, e)] + [d]
        titik = []
        for s, e in zip(batas_jeda[0::2], batas_jeda[1::2]):
            if e - s < 0.25:
                continue
            # ancang-ancang bibir +-0,15 dtk sebelum kata pertama itu wajar (terukur di u1), jadi tidak ikut diperiksa
            lo = s + (0.10 if s > 0 else 0.0); hi = e - (0.15 if e < d - 0.01 else 0.0)
            if hi - lo >= 0.1:
                titik += [lo + 0.25 * (hi - lo), lo + 0.75 * (hi - lo)]
        print(" ".join(f"{t:.2f}" for t in titik))
        return
    if len(a) < 4 or perintah != "buat":
        sys.exit(__doc__)
    n = int(opsi(a, "--frame", "158"))
    ambang = opsi(a, "--ambang", "auto")
    take, keluar = a[1], pathlib.Path(a[2])
    pot = a[3:]
    if (n - 5) % 17:
        sys.exit(f"DITOLAK: {n} frame bukan 17k+5 (contoh: 141, 158, 175, 192)")
    D = n / 24
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp); daftar = []
        for i, p in enumerate(pot):
            f = tmp / f"p{i:02d}.wav"
            jenis, _, isi = p.partition(":")
            if jenis == "hening":
                ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", isi, "-c:a", "pcm_s16le", str(f))
            elif jenis == "take":
                s, e = isi.split(":")
                ff("-ss", s, "-to", e, "-i", take, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(f))
            elif jenis == "sfx":
                berkas, _, vol = isi.rpartition(":")
                if not berkas: berkas, vol = vol, "1.0"
                ff("-i", berkas, "-af", f"volume={vol}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(f))
            else:
                sys.exit(f"DITOLAK: potongan tidak dikenal: {p} (pakai hening:, take:, sfx:)")
            daftar.append(f)
        isi_d = sum(durasi(f) for f in daftar)
        if isi_d > D:
            sys.exit(f"DITOLAK: isi potongan {isi_d:.2f} dtk lebih panjang dari shot {D:.3f} dtk ({n} frame). Pendekkan kalimat atau jedanya.")
        ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{D - isi_d + 0.5:.3f}", "-c:a", "pcm_s16le", str(tmp / "ekor.wav"))
        daftar.append(tmp / "ekor.wav")
        (tmp / "daftar.txt").write_text("".join(f"file '{f}'\n" for f in daftar))
        keluar.parent.mkdir(parents=True, exist_ok=True)
        ff("-f", "concat", "-safe", "0", "-i", str(tmp / "daftar.txt"), "-t", f"{D:.6f}", "-ar", "48000", "-ac", "2",
           "-c:a", "pcm_s16le", str(keluar))
    d = durasi(keluar)
    if round(d * 24) != n:
        sys.exit(f"GAGAL: {keluar} {d:.4f} dtk = {round(d * 24)} frame, seharusnya {n}")
    if ambang == "auto":
        db = pilih_ambang(take, 0.35, None, D - 0.30)[0] or -40
    else:
        db = float(ambang)
    print(f"JADI {keluar}  {n} frame = {d:.3f} dtk. Jam bicara (ambang {db} dB, sama dengan take; untuk prompt dan subtitle):")
    for s, e in bicara(keluar, db, 0.12)[0]:
        print(f"  {s:6.3f} - {e:6.3f}")


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/kontak.sh>>>
#!/bin/bash
# kontak.sh: satu lembar kontak dari beberapa gambar (kit tokoh, produk, plat) untuk ditunjukkan ke pemilik.
#   bash alat/kontak.sh cek/kontak-kit.jpg kit/wajah.png kit/badan.png kit/produk.png kit/plat-*.png
# Tiap gambar dikecilkan ke kotak 300x534 (9:16) tanpa dipotong, lalu dijajarkan.
set -e
OUT=$1; shift; [ $# -ge 1 ] || { echo "pakai: bash alat/kontak.sh keluar.jpg gambar1 gambar2 ..."; exit 1; }
mkdir -p "$(dirname "$OUT")"
in=(); f=""; for ((k=0; k<$#; k++)); do f+="[$k]scale=300:534:force_original_aspect_ratio=decrease,pad=300:534:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1[g$k];"; done
for g in "$@"; do in+=(-i "$g"); done
lbl=""; for ((k=0; k<$#; k++)); do lbl+="[g$k]"; done
if [ $# -eq 1 ]; then ffmpeg -v error -y "${in[@]}" -filter_complex "${f}[g0]copy" "$OUT" < /dev/null
else ffmpeg -v error -y "${in[@]}" -filter_complex "${f}${lbl}hstack=$#" "$OUT" < /dev/null; fi
echo "JADI $OUT"
<<<AKHIR>>>

<<<BERKAS alat/lembar.sh>>>
#!/bin/bash
# lembar.sh: lembar periksa satu klip UGC (dari frame ffmpeg, tanpa AI): strip 8 frame + potongan wajah/mulut.
#   bash alat/lembar.sh mentah/u1.mp4                   -> cek/u1-strip.jpg, cek/u1-mulut.jpg (6 detik merata)
#   bash alat/lembar.sh mentah/u1.mp4 0.8 1.6 2.4 3.2   -> potongan mulut di detik-detik itu (ambil dari jam bicara potong-kunci.py)
#   KUNCI=suara/kunci-u2.wav bash alat/lembar.sh mentah/u2.mp4
#       -> juga cek/u2-jeda.jpg: mulut di dalam tiap JEDA trek kunci (sebelum kalimat pertama, di antara kalimat, di sekitar
#          efek, sesudah kalimat terakhir), dari alat/potong-kunci.py jeda. Di semua potongan itu bibir harus DIAM dan tertutup.
#   AKHIR=-b bash alat/lembar.sh ...                    -> nama keluaran cek/u1-b-strip.jpg dst. (tidak menimpa lembar lama)
# Potongan bawaan = setengah atas bingkai (wajah berdiri, duduk, atau di pinggir ikut masuk). Untuk memperbesar wajah:
#   WAJAH="iw*0.6:ih*0.30:iw*0.20:ih*0.08" (lebar:tinggi:x:y, gaya filter crop ffmpeg; contoh ini untuk tokoh berdiri di tengah).
#   WAJAH="iw*0.5:ih*0.14:iw*0.25:ih*0.36" dipakai di uji 26 Nov untuk mulut tokoh DUDUK (meja kantor, tepi kasur).
# Yang dicek: bibir terbuka-tertutup berbeda di tiap detik bicara (bukan diam), bibir diam di tiap jeda, wajah sama dengan acuan,
# satu orang saja, dua tangan, produk tetap bentuknya, latar sesuai plat DAN naskah, kamera diam (bingkai strip sama dari awal sampai akhir).
set -e
V=$1; shift; B=$(basename "${V%.*}")${AKHIR:-}; mkdir -p cek; T=$(mktemp -d)
C=${WAJAH:-iw*0.9:ih*0.5:iw*0.05:ih*0.05}   # bawaan lebar: muat wajah berdiri, duduk, atau di pinggir
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
i=0; for f in $(awk -v d="$d" 'BEGIN{for(k=0;k<8;k++) printf "%.2f ", 0.2+k*(d-0.4)/7}'); do
  ffmpeg -v error -y -ss "$f" -i "$V" -frames:v 1 -vf scale=-2:420 "$T/s$i.jpg" < /dev/null; i=$((i+1)); done
ffmpeg -v error -y $(for j in 0 1 2 3 4 5 6 7; do echo -i $T/s$j.jpg; done) -filter_complex hstack=8 "cek/$B-strip.jpg" < /dev/null
potong() {  # potong <keluar.jpg> <detik...>: potongan wajah di tiap detik, dijajarkan
  local out=$1; shift; local n=0 f
  for f in "$@"; do
    ffmpeg -v error -y -ss "$f" -i "$V" -frames:v 1 -vf "crop=$C,scale=360:-2,drawtext=text='$f':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6" "$T/m$n.jpg" < /dev/null 2>/dev/null \
      || ffmpeg -v error -y -ss "$f" -i "$V" -frames:v 1 -vf "crop=$C,scale=360:-2" "$T/m$n.jpg" < /dev/null
    n=$((n+1)); done
  if [ $n -eq 1 ]; then cp "$T/m0.jpg" "$out"
  else ffmpeg -v error -y $(for ((j=0; j<n; j++)); do echo -i $T/m$j.jpg; done) -filter_complex hstack=$n "$out" < /dev/null; fi
}
JAM=("$@"); [ ${#JAM[@]} -eq 0 ] && JAM=($(awk -v d="$d" 'BEGIN{for(k=0;k<6;k++) printf "%.2f ", 0.6+k*(d-1.2)/5}'))
potong "cek/$B-mulut.jpg" "${JAM[@]}"
KELUAR="cek/$B-strip.jpg cek/$B-mulut.jpg"
if [ -n "${KUNCI:-}" ]; then
  JEDA=($(python3 "$(dirname "$0")/potong-kunci.py" jeda "$KUNCI" | awk -v d="$d" '{for(i=1;i<=NF;i++) if ($i < d-0.05) printf "%s ", $i}'))
  if [ ${#JEDA[@]} -gt 0 ]; then potong "cek/$B-jeda.jpg" "${JEDA[@]}"; KELUAR="$KELUAR cek/$B-jeda.jpg"
  else echo "catatan: tidak ada jeda >= 0,25 dtk di $KUNCI"; fi
fi
rm -rf "$T"
echo "JADI $KELUAR"
<<<AKHIR>>>

<<<BERKAS alat/rakit.py>>>
#!/usr/bin/env python3
"""rakit.py: rakit video UGC jadi: klip pasca 60 fps -> 1080x1920 + warna + "goyang HP" -> suara diolah per ruangan
-> sambung -> subtitle/tag/jam (ASS) -> final + versi kirim. Semua di laptop dengan ffmpeg.

  python3 alat/rakit.py rakit/rakit.json --jam     # cepat: cetak jam mulai tiap shot + jam bicara (untuk mengisi teks.ass)
  python3 alat/rakit.py rakit/rakit.json           # rakit penuh

rakit.json: lihat templat/rakit.json. Tiap shot: klip (pasca 60 fps), kunci (trek kunci shot itu), ruang, ambience.
"ambang" (opsional, bawaan -40): ambang hening untuk jam bicara di --jam. Isi dengan ambang yang dicetak potong-kunci.py
saat membuat trek kunci (take berderau: -30), supaya jam subtitle sama dengan jam di prompt.
Encoder: bawaan libx264 (CPU, selalu ada). ENC=auto memakai h264_nvenc (NVIDIA) atau h264_videotoolbox (Mac) kalau ada.

Video (resep produksi, 25 Nov 2026):
  - naik 1080x1920 lanczos, 60 fps;
  - warna: eq gamma 1.08 + angkat hitam sedikit (curves 0/0.03), tanpa LUT ("grade": false = lewati);
  - "goyang HP": bingkai diperbesar 3% lalu digeser pelan dengan dua gelombang sinus (HP disandarkan tidak 100% diam),
    unsharp ringan + noise sensor halus ("goyang": false = lewati).
Suara per shot (resep produksi v5, terukur menghilangkan kesan "ngomong di studio"):
  - trek kunci dipotong TEPAT sepanjang klip 60 fps-nya (RIFE memberi 393 frame = 6,55 dtk, bukan 6,583), supaya bibir
    tidak bergeser menumpuk;
  - EQ mikrofon HP (highpass 140, lowpass 7800, +3 dB di 2,8 kHz, -2 dB di 250 Hz) + kompresor + pantulan ruang (aecho per ruang);
  - suasana ruangan (ambience) ElevenLabs, volume 0,22 (kantor 0,08: obrolan kantor terukur 8-10 dB terlalu ramai);
    ambience yang lebih pendek dari shot (atau berekor senyap) disambung sendiri dengan crossfade 0,6 dtk;
  - semua shot disambung, loudnorm -16 LUFS.
Efek di bawah ucapan (opsional, per shot di rakit.json): "efek": [{"berkas": "suara/kipas-dengung.mp3", "mulai": 1.6,
  "vol": 0.3, "sampai": 6.5, "ulang": true}] dicampur di atas suara tokoh dan suasana saat rakit (mulai/sampai = detik di
  dalam shot; "ulang" mengulang berkas sampai "sampai" atau akhir shot). Untuk bunyi ajek yang menyala sambil tokoh bicara
  (dengung kipas, mesin). H3 tidak mendengar efek ini saat render; bunyi yang harus pas dengan gerak tangan (klik, kocok)
  tetap disisipkan di trek kunci (alat/potong-kunci.py sfx:).
Hasil tidak pernah menimpa berkas yang sudah ada: versi baru = nama baru.

  python3 alat/rakit.py --cek final/<nama>.mp4 [--panjang 6.55]
      hanya pemeriksaan suara video jadi (tanpa merakit): jeda nyaris senyap (suasana "putus").
"""
import array, json, math, os, pathlib, re, shutil, subprocess, sys

RUANG = {  # aecho in_gain:out_gain:delays:decays, dari produksi
    "kamar": "0.85:0.45:14|27:0.22|0.12",
    "dapur": "0.85:0.5:19|37|58:0.3|0.2|0.1",
    "kantor": "0.85:0.4:35|62:0.18|0.1",
}
VOL_AMBIENCE = {"kantor": 0.08}
SUARA = ("highpass=f=140,lowpass=f=7800,equalizer=f=2800:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,"
         "acompressor=threshold=-20dB:ratio=3:attack=8:release=120")
GRADE = "eq=gamma=1.08,curves=all='0/0.03 1/1'"
GOYANG = ("scale=1112:1978,crop=1080:1920:x='16+3*sin(2*PI*t*0.37)+1.5*sin(2*PI*t*1.13)':y='29+3*sin(2*PI*t*0.29+1)+1.5*sin(2*PI*t*0.91)',"
          "unsharp=5:5:0.45:5:5:0,noise=c0s=3:c0f=t+u:c1s=1:c1f=t:c2s=1:c2f=t")


def jalan(*arg, cwd=None):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *arg], check=True, stdin=subprocess.DEVNULL, cwd=cwd)


def probe(f, isi="format=duration"):
    return subprocess.run(["ffprobe", "-v", "error", "-show_entries", isi, "-of", "csv=p=0", str(f)],
                          capture_output=True, text=True, check=True).stdout.strip()


def durasi(f):
    return float(probe(f))


def analisis(f, af):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", af, "-f", "null", "-"],
                          capture_output=True, text=True).stderr


def bicara(f, db=-40, minimal=0.12):
    d = durasi(f); log = analisis(f, f"silencedetect=noise={db}dB:d={minimal}")
    mulai = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    akhir = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    t, keping = 0.0, []
    for s, e in zip(mulai, akhir + [d] * (len(mulai) - len(akhir))):
        if s - t > 0.05: keping.append((t, s))
        t = e
    if d - t > 0.05: keping.append((t, d))
    return keping


def per_jendela(f, w):
    """RMS (dB) tiap jendela w detik dari trek suara berkas f, mono 16 kHz."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = array.array("h"); a.frombytes(raw); n = int(16000 * w)
    return [10 * math.log10(sum(x * x for x in a[i:i + n]) / n / 32768 ** 2 + 1e-12) for i in range(0, len(a) - n + 1, n)]


NYARIS = -55.0   # dB RMS per 0,1 dtk. Terukur di uji 26 Nov: jeda yang terdengar "putus" -62 dB; jeda yang baik -44 s.d. -52 dB
BUKA = 0.4       # dtk pembuka video sebelum kata pertama, tidak dinilai (video contoh yang disetujui juga senyap di situ)


def cek_hening(f, mulai_shot):
    """Jeda nyaris senyap >= 0,3 dtk sesudah pembuka. Kembalikan daftar peringatan (str)."""
    w = 0.1; db = per_jendela(f, w); pesan = []
    s = None
    for i, x in enumerate(db + [0.0]):
        if x < NYARIS and s is None:
            s = i
        elif x >= NYARIS and s is not None:
            a, b = max(s * w, BUKA), i * w
            if b - a >= 0.3:
                k = max(j for j, m in enumerate(mulai_shot) if m <= a + 1e-6) + 1
                pesan.append(f"jeda nyaris senyap {a:.1f}-{b:.1f} dtk (shot {k}, di bawah {NYARIS:g} dB)")
            s = None
    return pesan


def lapor_hening(pesan):
    if not pesan:
        print("cek hening: tidak ada jeda nyaris senyap (harus begini)")
        return
    print(f"PERINGATAN hening: {len(pesan)} tempat")
    for p in pesan:
        print("  " + p)
    print("  Sebab yang terukur: berkas suasana nyaris senyap (cek: python3 alat/sfx.py --cek <suasana>). Buat suasana baru\n"
          "  dengan bunyi ajek, atau naikkan vol_ambience shot itu, lalu rakit lagi dengan nama baru.")


def median_suasana(src):
    j = sorted(per_jendela(src, 0.5))
    return j[len(j) // 2] if j else -120.0


def enkoder():
    pilih = os.environ.get("ENC", "libx264")
    if pilih == "auto":
        def ada(c):
            return subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "nullsrc=s=256x256", "-frames:v", "1", "-c:v", c,
                                   "-f", "null", "-"], capture_output=True).returncode == 0
        pilih = "h264_nvenc" if ada("h264_nvenc") else ("h264_videotoolbox" if sys.platform == "darwin" and ada("h264_videotoolbox") else "libx264")
    tabel = {
        "h264_nvenc": (["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "18"],
                       ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "19"],
                       ["-c:v", "h264_nvenc", "-preset", "p7", "-rc", "vbr", "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M"]),
        "h264_videotoolbox": (["-c:v", "h264_videotoolbox", "-b:v", "16M"], ["-c:v", "h264_videotoolbox", "-b:v", "12M"],
                              ["-c:v", "h264_videotoolbox", "-b:v", "5M"]),
        "libx264": (["-c:v", "libx264", "-preset", "medium", "-crf", "15"], ["-c:v", "libx264", "-preset", "medium", "-crf", "19"],
                    ["-c:v", "libx264", "-preset", "medium", "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M"]),
    }
    if pilih not in tabel:
        sys.exit(f"ENC={pilih} tidak dikenal (pakai libx264, auto, h264_nvenc, h264_videotoolbox)")
    print(f"encoder: {pilih}", flush=True)
    return tabel[pilih]


def ambience_panjang(src, d, keluar):
    """Bagian ambience yang terdengar (sebelum ekor senyap) diulang dengan crossfade 0,6 dtk sampai >= d + 0,3."""
    D = durasi(src)
    med = median_suasana(src)
    if med < -48:
        sys.exit(f"DITOLAK: ambience {src} nyaris senyap (median per 0,5 dtk {med:.1f} dB, batas -48). Buat ulang dengan bunyi "
                 "ajek (alat/sfx.py) atau pakai ambience lokasi mirip.")
    L = D
    log = analisis(src, "silencedetect=noise=-55dB:d=0.2")
    s = re.findall(r"silence_start: ([0-9.]+)", log); e = re.findall(r"silence_end: ([0-9.]+)", log)
    if s and (len(e) < len(s) or float(e[-1]) >= D - 0.05):
        L = float(s[-1])
    if L >= d + 0.3:
        return src
    if L < 1.5:
        sys.exit(f"DITOLAK: ambience {src} cuma {L:.2f} dtk yang terdengar; buat ulang yang lebih panjang (7 dtk)")
    k = 2
    while L + (k - 1) * (L - 0.5 - 0.6) < d + 0.3:
        k += 1
    masuk = []
    for _ in range(k): masuk += ["-i", str(src)]
    f = "[0:a]atrim=0:%.3f,asetpts=PTS-STARTPTS[x0];" % L
    for j in range(1, k):
        f += "[%d:a]atrim=0.5:%.3f,asetpts=PTS-STARTPTS[p%d];[x%d][p%d]acrossfade=d=0.6[x%d];" % (j, L, j, j - 1, j, j)
    jalan(*masuk, "-filter_complex", f.rstrip(";"), "-map", f"[x{k - 1}]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(keluar))
    return keluar


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--cek":
        if len(sys.argv) < 3 or not pathlib.Path(sys.argv[2]).is_file():
            sys.exit("pakai: python3 alat/rakit.py --cek final/<nama>.mp4 [--panjang 6.55]")
        P = float(sys.argv[sys.argv.index("--panjang") + 1]) if "--panjang" in sys.argv else 6.55
        D = durasi(sys.argv[2])
        lapor_hening(cek_hening(sys.argv[2], [k * P for k in range(max(1, round(D / P)))]))
        return
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text())
    hanya_jam = "--jam" in sys.argv
    shot = cfg["shot"]
    for s in shot:
        for k in ("klip", "kunci", "ambience"):
            if k in s and not pathlib.Path(s[k]).is_file():
                sys.exit(f"DITOLAK: berkas tidak ada: {s[k]}")
        for e in s.get("efek", []):
            if not pathlib.Path(e.get("berkas", "")).is_file():
                sys.exit(f"DITOLAK: berkas efek tidak ada: {e.get('berkas')}")
            if "mulai" not in e:
                sys.exit(f"DITOLAK: efek {e['berkas']} tanpa \"mulai\" (detik di dalam shot)")
        if "aecho" not in s and s.get("ruang") not in RUANG:
            sys.exit(f"DITOLAK: ruang {s.get('ruang')!r} tidak dikenal ({', '.join(RUANG)}); atau tulis \"aecho\" sendiri")

    # jam tiap shot dari durasi klip yang SEBENARNYA
    t, jam = 0.0, []
    for i, s in enumerate(shot):
        d = durasi(s["klip"])
        jam.append((t, d))
        ucap = [(a + t, min(b, d) + t) for a, b in bicara(s["kunci"], float(cfg.get("ambang", -40))) if a < d]
        print(f"shot {i + 1} {pathlib.Path(s['klip']).name}: mulai {t:6.2f}  panjang {d:.3f}  bicara " +
              "  ".join(f"{a:.2f}-{b:.2f}" for a, b in ucap))
        t += d
    print(f"total {t:.2f} dtk")
    if hanya_jam:
        print("Tulis jam subtitle di teks.ass dari angka 'bicara' di atas (jam FINAL), lalu jalankan tanpa --jam.")
        return

    keluar = pathlib.Path(cfg["keluar"])
    kirim = keluar.with_name(keluar.stem + "-kirim.mp4")
    for f in (keluar, kirim):
        if f.exists():
            sys.exit(f"DITOLAK: {f} sudah ada. Versi baru = nama baru (v2, v3, ...); jangan menimpa yang sudah dilihat pemilik.")
    teks = pathlib.Path(cfg.get("teks", "rakit/teks.ass")); fonts = pathlib.Path(cfg.get("fonts", "fonts"))
    if not teks.is_file(): sys.exit(f"DITOLAK: {teks} tidak ada")
    if not fonts.is_dir() or not any(fonts.glob("*.ttf")): sys.exit(f"DITOLAK: folder font {fonts}/ kosong (unduh Lato, lihat Fase 0)")
    ANTARA, AKHIR, KIRIM = enkoder()
    K = keluar.parent / (keluar.stem + "-kerja"); K.mkdir(parents=True, exist_ok=True); keluar.parent.mkdir(parents=True, exist_ok=True)
    vf = "scale=1080:1920:flags=lanczos,setsar=1,fps=60"
    if cfg.get("grade", True): vf += "," + GRADE
    if cfg.get("goyang", True): vf += "," + GOYANG
    dv, da = [], []
    for i, s in enumerate(shot):
        v = K / f"v{i}.mp4"; a = K / f"a{i}.wav"
        jalan("-i", s["klip"], "-an", "-vf", vf + ",format=yuv420p", *ANTARA, "-pix_fmt", "yuv420p", str(v))
        d = durasi(v)
        ech = s.get("aecho", RUANG.get(s.get("ruang"), ""))
        vol = s.get("vol_ambience", VOL_AMBIENCE.get(s.get("ruang"), 0.22))
        masuk = ["-t", f"{d:.6f}", "-i", s["kunci"]]
        fc = f"[0:a]{SUARA},aecho={ech}[v]"; lab = "[v]"; n_in = 1
        if "ambience" in s:
            amb = ambience_panjang(pathlib.Path(s["ambience"]), d, K / f"amb{i}.wav")
            masuk += ["-i", str(amb)]
            fc += (f";[{n_in}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=60,lowpass=f=9000,"
                   f"volume={vol},atrim=0:{d:.6f},afade=t=in:d=0.08[b]")
            lab += "[b]"; n_in += 1
        for j, e in enumerate(s.get("efek", [])):
            m0 = float(e["mulai"]); m1 = min(float(e.get("sampai", d)), d)
            if m0 >= m1:
                sys.exit(f"DITOLAK: efek {e['berkas']} shot {i + 1}: mulai {m0} tidak sebelum sampai/akhir shot {m1:.2f}")
            masuk += (["-stream_loop", "-1"] if e.get("ulang") else []) + ["-i", e["berkas"]]
            ms = int(round(m0 * 1000))
            fc += (f";[{n_in}:a]aresample=48000,aformat=channel_layouts=stereo,volume={e.get('vol', 0.5)},"
                   f"atrim=0:{m1 - m0:.6f},asetpts=PTS-STARTPTS,afade=t=out:st={max(0.0, m1 - m0 - 0.15):.3f}:d=0.15,"
                   f"adelay={ms}|{ms}[e{j}]")
            lab += f"[e{j}]"; n_in += 1
        if n_in > 1:
            fc += f";{lab}amix=inputs={n_in}:normalize=0:duration=first"
        else:
            fc = fc[:-3]
        jalan(*masuk, "-filter_complex", fc, "-ar", "48000", "-ac", "2", "-t", f"{d:.6f}", "-c:a", "pcm_s16le", str(a))
        dv.append(v); da.append(a)
        print(f"shot {i + 1}: {d:.3f} dtk  ruang {s.get('ruang', '-')}  ambience {vol}" +
              (f"  efek {len(s['efek'])}" if s.get("efek") else ""), flush=True)
    (K / "video.txt").write_text("".join(f"file '{f.resolve()}'\n" for f in dv))
    (K / "suara.txt").write_text("".join(f"file '{f.resolve()}'\n" for f in da))
    jalan("-f", "concat", "-safe", "0", "-i", str(K / "video.txt"), "-c", "copy", str(K / "video.mp4"))
    jalan("-f", "concat", "-safe", "0", "-i", str(K / "suara.txt"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000",
          "-c:a", "pcm_s16le", str(K / "suara.wav"))
    shutil.copy(teks, K / "teks.ass")
    if (K / "fonts").exists(): shutil.rmtree(K / "fonts")
    shutil.copytree(fonts, K / "fonts")
    D = durasi(K / "video.mp4")
    jalan("-i", "video.mp4", "-i", "suara.wav", "-vf", "ass=teks.ass:fontsdir=fonts,format=yuv420p", "-map", "0:v", "-map", "1:a",
          "-t", f"{D:.6f}", *AKHIR, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-map_metadata", "-1",
          "-movflags", "+faststart", str(keluar.resolve()), cwd=K)
    jalan("-i", str(keluar), *KIRIM, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-map_metadata", "-1",
          "-movflags", "+faststart", str(kirim))

    # angka pemeriksaan
    log_l = analisis(keluar, "ebur128=peak=true")
    I = (re.findall(r"I:\s+(-?[0-9.]+) LUFS", log_l) or ["?"])[-1]
    pk = (re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", log_l) or ["?"])[-1]
    pesan = cek_hening(keluar, [m for m, _ in jam])
    # beku diukur di klip MASUK (sebelum goyang dan noise, yang membuat video jadi tidak pernah diam sempurna)
    beku = sum(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", s["klip"], "-vf", "freezedetect=n=0.001:d=0.5", "-an",
                               "-f", "null", "-"], capture_output=True, text=True).stderr.count("freeze_start") for s in shot)
    print(f"JADI {keluar}  {probe(keluar, 'stream=width,height,r_frame_rate').splitlines()[0]}  {durasi(keluar):.2f} dtk  "
          f"{keluar.stat().st_size / 1e6:.1f} MB")
    print(f"JADI {kirim}  {kirim.stat().st_size / 1e6:.1f} MB")
    print(f"cek: loudness {I} LUFS (target -16), puncak {pk} dBFS, jeda nyaris senyap: {len(pesan)} (harus 0), "
          f"bagian beku di klip masuk: {beku} (harus 0)")
    lapor_hening(pesan)


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS templat/dialog.json>>>
{
  "_catatan": "Salin ke suara/dialog.json lalu isi. Satu voice_id untuk satu tokoh, dipilih pemilik lewat audisi (alat/suara.py audisi). Tag ekspresi pendek bahasa Inggris di depan tiap baris. Empat baris = empat shot: ragu, bukti pertama, hasil, rekomendasi. Kalimat pendek, bahasa gaul, satu baris kira-kira 4-6 detik saat diucapkan (shot 6,55 dtk). Baris ini boleh dibiarkan; alat mengabaikannya.",
  "tokoh": "Nadia, 23, karyawan, ngekos di Jakarta (tokoh rekaan)",
  "produk": "tumbler stainless 900 ml warna sage, tutup sedotan, tanpa merek",
  "voice_id": "<voice_id pilihan pemilik dari Voice Library ElevenLabs>",
  "model_id": "eleven_v3",
  "language_code": "id",
  "settings": {"stability": 0.0, "similarity_boost": 0.8},
  "baris": [
    {"shot": "u1", "tempat": "kamar kos, pagi", "teks": "[casual, a bit sceptical] Jujur ya, gue tuh awalnya skeptis banget sama tumbler yang katanya bisa dingin seharian."},
    {"shot": "u2", "tempat": "dapur kos, jam 7 pagi", "teks": "[upbeat] Nih, jam tujuh pagi, gue isi es kopi, esnya full sampe atas."},
    {"shot": "u3", "tempat": "meja kantor, jam 5 sore", "teks": "[surprised, amused] Sekarang udah jam lima sore. Dengerin deh. Esnya masih ada, sumpah!"},
    {"shot": "u4", "tempat": "kamar kos, malam", "teks": "[warm, convinced] Pokoknya yang tiap hari jajan es kopi, mending bawa ini. Gue aja udah beli dua."}
  ]
}
<<<AKHIR>>>

<<<BERKAS templat/gambar-kit.txt>>>
Make SEVEN photographs for one real smartphone video of one young Indonesian woman reviewing her tumbler, each made one at a time with your image tool. Everything must look like real, unedited phone photos of real life in Jakarta, not ads and not renderings: normal exposure, natural colours, real skin with pores and small marks, everything in sharp focus from front to back, ordinary everyday clutter, slightly tilted off-centre framing. No watermark, no text, no brand logos anywhere.

THE WOMAN: Nadia, 23, an Indonesian woman from Jakarta: a good-looking woman with a natural, believable face, real skin, not a glossy model and not plastic. A round Southeast Asian face, a low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin with a few small blemishes, thick natural eyebrows, light everyday makeup, shoulder-length straight black hair slightly messy, tucked behind one ear. She wears an oversized faded cream cotton T-shirt, light-blue straight jeans, and a thin black hair tie on her left wrist.

THE TUMBLER: one matte sage-green stainless-steel tumbler, about 900 ml, 25 cm tall, with a carry handle on the side and a clear flip-up straw lid, plain with no print at all, slightly scuffed at the base from daily use.

1. wajah-nadia.png: square 1:1, her head and shoulders filling most of the frame, looking straight at the camera, neutral relaxed face with closed lips, plain off-white wall, soft daylight from a window on the left.
2. badan-nadia.png: vertical 9:16, her whole body head to feet standing alone against a plain off-white wall on a plain floor, soft daylight, a neutral relaxed pose, looking slightly off to the side, holding the sage-green tumbler in her right hand at hip height.
3. tumbler.png: vertical 9:16, the sage-green tumbler alone standing on a plain wooden desk, filling most of the frame, daylight from the side.
4. plat-kamar-pagi.png: vertical 9:16, an EMPTY small rented room (kamar kos) in Jakarta in the morning, no people: the view of a phone propped on a small desk looking across the room at chest height of a standing woman: a single bed with a rumpled grey sheet against the far wall, a cheap white wardrobe, clothes on a hook, a standing fan, a window with a thin white curtain on the left letting in soft morning daylight. The space right in front of the camera is open floor where a person could stand.
5. plat-dapur-pagi.png: vertical 9:16, an EMPTY shared boarding-house kitchen in the morning, no people: the view of a phone propped on the counter: a tiled counter with a two-burner gas stove, a dish rack, a small white fridge, a plastic bag of ice cubes and a carton of iced coffee on the counter, a window on the left with plain morning daylight.
6. plat-kantor-sore.png: vertical 9:16, an EMPTY small open-plan office desk in Jakarta at five in the afternoon, no people: the view of a phone propped against a monitor looking at the chair: an office chair, a desk with a laptop, sticky notes, a lanyard, a big window behind with the city and late-afternoon daylight, ordinary ceiling fluorescent tubes on.
7. plat-kamar-malam.png: vertical 9:16, the SAME small rented room as photo 4, the same bed, wardrobe, fan and curtain, now at night with the curtain closed and the room lit by an ordinary white ceiling lamp, no people, the same propped-phone view from a slightly different spot on the desk.

Save them in the current directory with exactly these names: wajah-nadia.png, badan-nadia.png, tumbler.png, plat-kamar-pagi.png, plat-dapur-pagi.png, plat-kantor-sore.png, plat-kamar-malam.png.
<<<AKHIR>>>

<<<BERKAS templat/gambar-ganti-baju.txt>>>
Open and look at acuan-wajah.png first. It shows Nadia, a 23-year-old Indonesian woman from Jakarta. Make TWO new real, unretouched photographs of the exact same woman (the same face, the same facial features, the same skin with its small blemishes and pores), each made one at a time with your image tool. Real phone-camera photos, not renderings, no airbrushing, no glow, natural colours, everything in sharp focus. No watermark, no text, no logos.

Her new look is neat and pretty, an office girl ready for work: a fitted dusty-pink fine-knit short-sleeved top with a round neck, neatly tucked into high-waisted cream wide-leg trousers with a thin tan belt, small gold stud earrings and a very thin gold necklace, light fresh everyday makeup with a soft pink lip tint, her shoulder-length straight black hair now neatly blow-dried, smooth and tucked behind one ear. The clothes are clean and lightly pressed, plain with no print.

1. wajah-nadia-rapi.png: square 1:1, her head and shoulders filling most of the frame, looking straight at the camera, neutral relaxed face with closed lips, plain off-white wall, soft window daylight from the left.
2. badan-nadia-rapi.png: vertical 9:16, her whole body head to feet standing alone against a plain off-white wall on a plain floor, soft daylight, a neutral relaxed pose, looking slightly off to the side, simple white sneakers, holding the same sage-green (as acuan-tumbler.png) stainless-steel tumbler with a side handle and clear straw lid in her right hand at hip height.

Save them in the current directory with exactly these names: wajah-nadia-rapi.png, badan-nadia-rapi.png.
<<<AKHIR>>>

<<<BERKAS templat/sfx.txt>>>
Deskripsi efek suara dan suasana ruangan yang dipakai di produksi (ElevenLabs Sound Effects, lewat alat/sfx.py).
Ganti isinya sesuai produk dan lokasimu; tetap bahasa Inggris, tetap "recorded on a phone", tetap "no voices, no music".
Sebut hanya sumber bunyi yang ADA di plat lokasimu dan tidak bertentangan dengan naskah (contoh dari uji: plat tanpa kipas
berdiri = jangan tulis "standing fan"; naskah "AC kantor lagi mati" = jangan tulis "air conditioner hum").
Suasana: minta bunyi yang AJEK sepanjang 7 dtk ("a constant soft hum ... continuous and even from start to end"), bukan
kejadian sesekali (motor lewat, tokek, pintu). Kejadian sesekali = sisanya senyap, dan di video jadi suasananya "putus".

EFEK PENDEK (shot bukti/hasil, disisipkan ke trek kunci dengan sfx:<berkas>:0.8), 1,4 dtk, --pengaruh 0.6:
python3 alat/sfx.py "Ice cubes rattling loudly inside a stainless steel tumbler being shaken three times, recorded close by a phone microphone in a quiet office" 1.4 suara/es-kocok.mp3 --pengaruh 0.6

SUASANA RUANGAN (satu per lokasi, dipakai alat/rakit.py), 7 dtk, --pengaruh 0.5:
python3 alat/sfx.py "Room tone of a small rented room in Jakarta in the morning recorded on a phone: a standing electric fan humming steadily, faint motorbikes passing outside, a rooster far away, no voices, no music" 7 suara/ambi/kamar.mp3 --pengaruh 0.5
python3 alat/sfx.py "Ambience of a small shared kitchen in the morning recorded on a phone: low refrigerator hum, birds chirping outside an open window, faint distant traffic, a soft clink of dishes, no voices, no music" 7 suara/ambi/dapur.mp3 --pengaruh 0.5
python3 alat/sfx.py "Ambience of an open-plan office in the late afternoon recorded on a phone: air conditioner hum, faint keyboard typing, distant muffled office chatter with no clear words, no music" 7 suara/ambi/kantor.mp3 --pengaruh 0.5

Catatan terukur:
- Deskripsi "kamar malam" (kipas + jangkrik + motor jauh) keluar nyaris senyap (rata-rata -58 dB). Shot malam di kamar yang sama
  akhirnya memakai suasana kamar pagi. sfx.py sekarang menolak hasil senyap seperti itu.
- Uji 26 Nov: "quiet room, faint motorbikes passing outside, a distant neighbour's door closing, a gecko chirping once" keluar
  dengan satu motor lewat lalu senyap (median per 0,5 dtk -54 dB, rata-rata -37,7 dB karena satu letupan). sfx.py v1.1 meloloskannya
  (gerbang rata-rata); sfx.py sekarang menilai median dan menolaknya. Pengganti yang lolos (median -43 dB):
  "Steady room tone of a small rented room in Jakarta recorded on a phone: a constant soft hum of distant city traffic through the
  closed window, a faint steady electrical hum from the ceiling lamp, continuous and even from start to end, no voices, no music"
- Bunyi ajek yang menyala SAMBIL tokoh bicara (dengung kipas, mesin): buat sebagai efek terpisah dan campur saat rakit
  ("efek" di rakit.json). Bunyi yang harus pas dengan gerak tangan (klik, kocok): sisipkan di trek kunci (sfx:).
- Suasana kantor dengan obrolan terdengar 8-10 dB lebih ramai dari lokasi lain; di rakit volumenya 0,08 (lokasi lain 0,22).
<<<AKHIR>>>

<<<BERKAS templat/prompt-u1-ragu.txt>>>
r34l1sm

All spoken dialogue in this video is in casual Jakarta Indonesian (bahasa gaul), spoken by one young Indonesian woman.

subject_definitions:
<Subject 1> is Nadia, the 23-year-old Indonesian woman with the face of <Picture 2> and the body and clothes of <Picture 3>: a round Southeast Asian face, a low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin with a few small blemishes, shoulder-length straight black hair neatly blow-dried, smooth and tucked behind one ear, light fresh makeup with a soft pink lip tint, a fitted dusty-pink fine-knit short-sleeved top neatly tucked into high-waisted cream wide-leg trousers with a thin tan belt, small gold stud earrings and a very thin gold necklace, dressed neatly and ready for work.
<Subject 2> is the matte sage-green stainless-steel tumbler of <Picture 4>, with a side handle and a clear flip-up straw lid, held in her right hand.
<Subject 3> is her small rented room in Jakarta in the morning, the place in <Picture 1>.
<Audio 1> is the voice of <Subject 1> (S1) for this shot, recorded close to the phone.

summary:
[reference generation + audio reuse] A real customer review recorded on a phone propped on a small desk: in her room in the morning, <Subject 1> holds <Subject 2> and tells the phone honestly that she doubted it at first. Her voice is <Audio 1>.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the exact Indonesian face of <Picture 2> and the dusty-pink knit top, cream trousers, tan belt, gold earrings and neat hair of <Picture 3>; only her face, clothes and accessories come from <Picture 3>, and the place is always the room of <Picture 1>. There is exactly one of her.
<Subject 2> (appears in [Shot 1]): fully_preserved - one sage-green tumbler with its clear straw lid, exactly as <Picture 4>.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same bed, wardrobe, fan, clothes hook and curtained window as <Picture 1>, used for the place and its look.
<Audio 1>: fully_copy - the whole soundtrack of this video is <Audio 1>, exactly as given, and her mouth is matched to it.

detailed_description:
The target video looks like a real phone recording in an ordinary rented room: soft morning daytime from the curtained window on the left, uneven, normal exposure, natural colours, everything in sharp focus from her to the far wall, a little phone noise. Everything looks ordinary and lived-in. Her skin is dry and matte with real pores and small blemishes. She has exactly two hands.
[Shot 1] A medium shot from a phone propped on the desk at her chest height: <Subject 1> stands in the middle of the room an arm's length from the phone, framed from the waist up, slightly off-centre to the right, the rumpled bed and the wardrobe of <Subject 3> behind her. At the first frame she is already standing still at that spot, holding <Subject 2> at chest height in her right hand and facing the phone, her lips closed. At 00:00.370 <Subject 1> (S1) talks straight to the phone in a casual, slightly sceptical voice, the voice of <Audio 1>: <d>[Indonesian] Jujur ya, gue tuh awalnya skeptis banget sama tumbler yang katanya bisa dingin seharian.</d> Lip-sync: every word comes from her own unobstructed mouth at that exact moment, with clear phoneme articulation; her jaw and lips open and close on every syllable of the line, her teeth showing on the open vowels, from 00:00.370 to 00:05.730. While she talks she faces the phone the whole time, tilts her head a little and lifts the tumbler a few centimetres with a small doubtful frown. At 00:05.730 the line ends, her lips close and stay closed, and she gives a small shrug with a small sceptical smile until the last frame. The phone is propped on the desk and holds a static shot, the same framing from the first frame to the last.

overall_soundscape:
<Audio 1> only: her natural voice close to the phone, with the faint hum of a standing fan in the room.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/prompt-u2-bukti.txt>>>
r34l1sm

All spoken dialogue in this video is in casual Jakarta Indonesian (bahasa gaul), spoken by one young Indonesian woman.

subject_definitions:
<Subject 1> is Nadia, the 23-year-old Indonesian woman with the face of <Picture 2> and the body and clothes of <Picture 3>: a round Southeast Asian face, a low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin with a few small blemishes, shoulder-length straight black hair neatly blow-dried, smooth and tucked behind one ear, light fresh makeup with a soft pink lip tint, a fitted dusty-pink fine-knit short-sleeved top neatly tucked into high-waisted cream wide-leg trousers with a thin tan belt, small gold stud earrings and a very thin gold necklace, dressed neatly and ready for work.
<Subject 2> is the matte sage-green stainless-steel tumbler of <Picture 4>, with a side handle, its clear straw lid taken off, held in her right hand.
<Subject 3> is the shared boarding-house kitchen in the morning, the place in <Picture 1>: a tiled counter, a gas stove, a dish rack, a small white fridge, a plastic bag of ice cubes and a carton of iced coffee on the counter.
<Audio 1> is the voice of <Subject 1> (S1) for this shot, recorded close to the phone.

summary:
[reference generation + audio reuse] A real customer review recorded on a phone propped on a kitchen counter: at seven in the morning <Subject 1> shows the phone <Subject 2> filled to the top with ice and iced coffee. Her voice is <Audio 1>.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the exact Indonesian face of <Picture 2> and the dusty-pink knit top, cream trousers, tan belt, gold earrings and neat hair of <Picture 3>; only her face, clothes and accessories come from <Picture 3>, and the place is always the kitchen of <Picture 1>. There is exactly one of her.
<Subject 2> (appears in [Shot 1]): fully_preserved - one sage-green tumbler exactly as <Picture 4>, open at the top.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same counter, stove, dish rack, fridge, ice bag and coffee carton as <Picture 1>, used for the place and its look.
<Audio 1>: fully_copy - the whole soundtrack of this video is <Audio 1>, exactly as given, and her mouth is matched to it.

detailed_description:
The target video looks like a real phone recording in an ordinary boarding-house kitchen: plain morning daytime from the window on the left, uneven, normal exposure, natural colours, everything in sharp focus from the tumbler to the fridge, a little phone noise. Everything looks ordinary and lived-in. Her skin is dry and matte with real pores and small blemishes. She has exactly two hands.
[Shot 1] A medium shot from a phone propped on the counter at her chest height: <Subject 1> stands at the counter of <Subject 3> on the right of the frame, framed from the waist up, her body turned a little toward the left, the stove, the dish rack and the fridge behind her, the ice bag and the coffee carton on the counter beside her. At the first frame she is already holding the open <Subject 2> in her right hand at chest height, filled right to the brim with ice cubes and dark iced coffee, the clear lid lying on the counter beside it, her lips closed. At 00:00.360 <Subject 1> (S1) says to the phone in a bright, upbeat voice, the voice of <Audio 1>: <d>[Indonesian] Nih, jam tujuh pagi, gue isi es kopi, esnya full sampe atas.</d> Her lips move only while <Audio 1> is speaking. As she talks she tilts the open tumbler toward the phone so the ice cubes packed up to the rim are clearly seen, the coffee catching small glints, and she raises her eyebrows. At 00:04.970 the line ends, her lips close and stay closed, and she sets the tumbler down on the counter and picks up the clear lid, still in the frame until the last frame. The phone is propped on the counter and holds a static shot, the same framing from the first frame to the last.

overall_soundscape:
<Audio 1> only: her natural voice close to the phone, with the soft clink of ice in steel and a faint kitchen room tone.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/prompt-u3-hasil.txt>>>
r34l1sm

All spoken dialogue in this video is in casual Jakarta Indonesian (bahasa gaul), spoken by one young Indonesian woman.

subject_definitions:
<Subject 1> is Nadia, the 23-year-old Indonesian woman with the face of <Picture 2> and the body and clothes of <Picture 3>: a round Southeast Asian face, a low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin with a few small blemishes, shoulder-length straight black hair neatly blow-dried, smooth and tucked behind one ear, light fresh makeup with a soft pink lip tint, a fitted dusty-pink fine-knit short-sleeved top, small gold stud earrings and a very thin gold necklace, dressed neatly for work.
<Subject 2> is the matte sage-green stainless-steel tumbler of <Picture 4>, with a side handle and its clear flip-up straw lid closed, held in her right hand.
<Subject 3> is her office desk in Jakarta at five in the afternoon, the place in <Picture 1>: an office chair, a desk with a laptop, sticky notes and a lanyard, a big window behind with the city.
<Audio 1> is the voice of <Subject 1> (S1) for this shot together with the rattle of ice in the tumbler, recorded close to the phone.

summary:
[reference generation + audio reuse] A real customer review recorded on a phone propped against a monitor: at five in the afternoon <Subject 1> sits at her office desk, shakes <Subject 2> beside her ear so the ice rattles, and tells the phone the ice is still there. Her voice and the rattle are <Audio 1>.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the exact Indonesian face of <Picture 2> and the dusty-pink knit top, gold earrings and neat hair of <Picture 3>; only her face, clothes and accessories come from <Picture 3>, and the place is always the office of <Picture 1>. There is exactly one of her.
<Subject 2> (appears in [Shot 1]): fully_preserved - one sage-green tumbler with its clear straw lid, exactly as <Picture 4>.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same chair, desk, laptop, sticky notes, lanyard and city window as <Picture 1>, used for the place and its look.
<Audio 1>: fully_copy - the whole soundtrack of this video is <Audio 1>, exactly as given, and her mouth and the shake of the tumbler are matched to it.

detailed_description:
The target video looks like a real phone recording at an ordinary office desk in the late afternoon: the big window behind her with the city, ordinary office ceiling tubes, normal exposure, natural colours, everything in sharp focus from her to the buildings outside, a little phone noise. Everything looks ordinary and lived-in. Her skin is dry and matte with real pores and small blemishes, a little tired after a work day. She has exactly two hands.
[Shot 1] A medium shot from a phone propped against the monitor at her seated eye height: <Subject 1> sits in the office chair of <Subject 3> facing the phone, framed from the waist up, slightly off-centre to the left, the window and the city behind her. At the first frame she is already holding <Subject 2> in her right hand on the desk, its lid closed, her lips closed. At 00:00.330 <Subject 1> (S1) says to the phone, casually, the voice of <Audio 1>: <d>[Indonesian] Sekarang udah jam lima sore.</d> At 00:02.380 she adds with a small playful smile: <d>[Indonesian] Dengerin deh.</d> At 00:03.100 she lifts the tumbler up beside her right ear and shakes it three times, her lips closed, and the ice rattles loudly inside the steel in <Audio 1>; at 00:04.460 she lowers it to chest height. At 00:04.830 <Subject 1> (S1) says with real surprise, eyebrows up, the voice of <Audio 1>: <d>[Indonesian] Esnya masih ada, sumpah!</d> Her lips move only while she is speaking in <Audio 1> and stay closed during the rattle. After the last word her lips close and she keeps a small amused smile at the tumbler until the last frame. The phone is propped against the monitor and holds a static shot, the same framing from the first frame to the last.

overall_soundscape:
<Audio 1> only: her natural voice close to the phone and the rattle of ice in the steel tumbler, with a faint office room tone.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/prompt-u4-rekomendasi.txt>>>
r34l1sm

All spoken dialogue in this video is in casual Jakarta Indonesian (bahasa gaul), spoken by one young Indonesian woman.

subject_definitions:
<Subject 1> is Nadia, the 23-year-old Indonesian woman with the face of <Picture 2> and the body and clothes of <Picture 3>: a round Southeast Asian face, a low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin with a few small blemishes, shoulder-length straight black hair neatly blow-dried, smooth and tucked behind one ear, light fresh makeup with a soft pink lip tint, a fitted dusty-pink fine-knit short-sleeved top neatly tucked into high-waisted cream wide-leg trousers with a thin tan belt, small gold stud earrings and a very thin gold necklace, still dressed neatly from work.
<Subject 2> is the matte sage-green stainless-steel tumbler of <Picture 4>, with a side handle and a clear flip-up straw lid, held in her right hand.
<Subject 3> is her small rented room in Jakarta in the evening, the place in <Picture 1>, the curtain drawn and the white ceiling fixture switched on.
<Audio 1> is the voice of <Subject 1> (S1) for this shot, recorded close to the phone.

summary:
[reference generation + audio reuse] A real customer review recorded on a phone propped on a small desk: back in her room in the evening, <Subject 1> holds <Subject 2> beside her face and recommends it to the phone. Her voice is <Audio 1>.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the exact Indonesian face of <Picture 2> and the dusty-pink knit top, cream trousers, tan belt, gold earrings and neat hair of <Picture 3>; only her face, clothes and accessories come from <Picture 3>, and the place is always the room of <Picture 1>. There is exactly one of her.
<Subject 2> (appears in [Shot 1]): fully_preserved - one sage-green tumbler with its clear straw lid, exactly as <Picture 4>.
<Subject 3> (appears in [Shot 1]): fully_preserved - the same bed, wardrobe, fan and curtained window as <Picture 1>, used for the place and its look.
<Audio 1>: fully_copy - the whole soundtrack of this video is <Audio 1>, exactly as given, and her mouth is matched to it.

detailed_description:
The target video looks like a real phone recording in an ordinary rented room in the evening: the white ceiling fixture on, the curtain drawn, even and plain, normal exposure, natural colours, everything in sharp focus from her to the wardrobe, a little phone noise. Everything looks ordinary and lived-in. Her skin is dry and matte with real pores and small blemishes. She has exactly two hands.
[Shot 1] A medium shot from a phone propped on the desk at her seated eye height: <Subject 1> sits on the edge of the bed of <Subject 3> an arm's length from the phone, framed from the waist up, slightly off-centre to the right, the wardrobe and the fan behind her. At the first frame she is already holding <Subject 2> in her right hand at shoulder height beside her face, the tumbler a hand's width from her cheek, her lips closed. At 00:00.350 <Subject 1> (S1) says to the phone in a warm, convinced voice, the voice of <Audio 1>: <d>[Indonesian] Pokoknya yang tiap hari jajan es kopi, mending bawa ini.</d> At 00:04.340 she adds with a small grin and a little nod: <d>[Indonesian] Gue aja udah beli dua.</d> Her lips move only while <Audio 1> is speaking. As she talks she tips the tumbler a little toward the phone and nods once on "mending bawa ini". At 00:05.780 the line ends, her lips close and stay closed, and she lowers the tumbler to her lap with a small satisfied smile until the last frame. The phone is propped on the desk and holds a static shot, the same framing from the first frame to the last.

overall_soundscape:
<Audio 1> only: her natural voice close to the phone, with the faint hum of a standing fan in the room.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/antrean.txt>>>
# antrean alat/rantai.sh: <nama> <seed> <prompt> <kunci> <Picture 1> <Picture 2> <Picture 3> <Picture 4>
# Shot u1 dirender DI DEPAN dulu (alat/kirim.py), diperiksa, disetujui pemilik; baris u1 boleh tetap di sini (dilewati karena mentah/u1.json sudah ada).
# Shot yang gagal cek lembar: tambahkan baris BARU dengan nama baru (mis. u3-v2, seed lain), jalankan tahap render lagi,
# lalu tahap pasca hanya untuk nama yang lolos (bash alat/rantai.sh pasca rakit/antrean.txt u1 u2 u3-v2 u4).
u1 2611 prompt/u1.txt suara/kunci-u1.wav kit/plat-kamar-pagi.png kit/wajah.png kit/badan.png kit/produk.png
u2 2612 prompt/u2.txt suara/kunci-u2.wav kit/plat-dapur-pagi.png kit/wajah.png kit/badan.png kit/produk.png
u3 2613 prompt/u3.txt suara/kunci-u3.wav kit/plat-kantor-sore.png kit/wajah.png kit/badan.png kit/produk.png
u4 2614 prompt/u4.txt suara/kunci-u4.wav kit/plat-kamar-malam.png kit/wajah.png kit/badan.png kit/produk.png
<<<AKHIR>>>

<<<BERKAS templat/rakit.json>>>
{
 "_catatan": "Salin ke rakit/rakit.json. keluar = nama BARU tiap versi. ruang: kamar, dapur, atau kantor (pantulan suara); ruang lain: tulis \"aecho\" sendiri, mis. \"0.85:0.45:14|27:0.22|0.12\". vol_ambience bawaan 0.22, kantor 0.08. grade/goyang false = dilewati. ambang = ambang hening jam bicara, samakan dengan yang dicetak potong-kunci.py (take berderau: -30). Efek ajek di bawah ucapan (opsional, per shot): \"efek\": [{\"berkas\": \"suara/kipas-dengung.mp3\", \"mulai\": 1.6, \"vol\": 0.3, \"sampai\": 6.5, \"ulang\": true}] (detik di dalam shot).",
 "keluar": "final/ugc-tumbler-v1.mp4",
 "ambang": -40,
 "teks": "rakit/teks.ass",
 "fonts": "fonts",
 "grade": true,
 "goyang": true,
 "shot": [
  {"klip": "pasca/u1-60.mp4", "kunci": "suara/kunci-u1.wav", "ruang": "kamar", "ambience": "suara/ambi/kamar.mp3"},
  {"klip": "pasca/u2-60.mp4", "kunci": "suara/kunci-u2.wav", "ruang": "dapur", "ambience": "suara/ambi/dapur.mp3"},
  {"klip": "pasca/u3-60.mp4", "kunci": "suara/kunci-u3.wav", "ruang": "kantor", "ambience": "suara/ambi/kantor.mp3"},
  {"klip": "pasca/u4-60.mp4", "kunci": "suara/kunci-u4.wav", "ruang": "kamar", "ambience": "suara/ambi/kamar.mp3"}
 ]
}
<<<AKHIR>>>

<<<BERKAS templat/teks.ass>>>
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Lato Black,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,6,0,2,90,90,470,1
Style: Tag,Lato,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H8C000000,1,0,0,0,100,100,0,0,3,10,0,7,48,48,70,1
Style: Jam,Lato,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H8C000000,1,0,0,0,100,100,0,0,3,12,0,9,48,48,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:26.20,Tag,,0,0,0,,{\c&H5CD65C&}●{\c&HFFFFFF&} review pembeli · Nadia, Jakarta
Dialogue: 0,0:00:06.55,0:00:13.10,Jam,,0,0,0,,07.02
Dialogue: 0,0:00:13.10,0:00:19.65,Jam,,0,0,0,,17.04
Dialogue: 1,0:00:00.37,0:00:02.90,Sub,,0,0,0,,Jujur ya, gue tuh awalnya skeptis banget
Dialogue: 1,0:00:02.90,0:00:05.73,Sub,,0,0,0,,sama tumbler yang katanya bisa dingin seharian
Dialogue: 1,0:00:06.91,0:00:09.40,Sub,,0,0,0,,Nih, jam tujuh pagi, gue isi es kopi,
Dialogue: 1,0:00:09.40,0:00:11.52,Sub,,0,0,0,,esnya full sampe atas
Dialogue: 1,0:00:13.43,0:00:15.16,Sub,,0,0,0,,Sekarang udah jam lima sore
Dialogue: 1,0:00:15.48,0:00:17.60,Sub,,0,0,0,,Dengerin deh...
Dialogue: 1,0:00:17.93,0:00:19.65,Sub,,0,0,0,,Esnya masih ada, sumpah!
Dialogue: 1,0:00:20.00,0:00:22.10,Sub,,0,0,0,,Pokoknya yang tiap hari jajan es kopi,
Dialogue: 1,0:00:22.10,0:00:24.08,Sub,,0,0,0,,mending bawa ini
Dialogue: 1,0:00:24.08,0:00:25.55,Sub,,0,0,0,,Gue aja udah beli dua
<<<AKHIR>>>

<<<BERKAS templat/caption.txt>>>
Awalnya ragu tumbler katanya bisa dingin seharian. Gue isi es kopi jam 7 pagi, jam 5 sore esnya masih ada. Yang tiap hari jajan es kopi, cek keranjang kuning ya.
#racuntiktokshop #tumbler #eskopi #reviewjujur
(Video dan suara dibuat dengan AI; tokohnya rekaan. Hasil produk bisa berbeda.)
<<<AKHIR>>>

<<<BERKAS templat/info.txt>>>
ai: ya
kanal: tiktok,ig,fb
jenis: affiliate (TikTok Shop / Shopee Video / Reels)
produk: <nama produk persis dari listing>, <harga>
tokoh: <nama tokoh rekaan>, voice ElevenLabs <nama suara di Voice Library>
nota: video <detik> dtk 1080x1920 60 fps, <MB> MB, tanpa musik (suara tokoh + suasana ruangan).
nota: klaim di naskah, teks, dan caption hanya yang tertulis di listing atau yang sudah kamu buktikan sendiri. Label konten AI wajib dinyalakan saat posting.
<<<AKHIR>>>

