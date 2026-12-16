> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI CEPAT (mesin pi-H3 2 langkah).** Paket ini punya versi KUALITAS untuk resep yang sama di folder `kualitas-prism/`
> (mesin PRISM 8 langkah, lebih lambat). SEBELUM menyewa pod, beri tahu pemilik versi
> mana yang sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi kualitas: berhenti, minta
> ia memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# DRACIN AI: paket satu berkas (Paket Komplit AI, v1.1, November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop (Claude Code di terminal atau di aplikasi Claude Desktop Mac/Windows,
> pilih **Code**, bukan Chat; atau Codex, Antigravity, atau agen lain yang bisa membaca berkas dan menjalankan perintah
> terminal), masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin episode dracin AI pertamaku."**
> Selebihnya agen yang memandu. Kamu cukup menjawab pertanyaannya, memasukkan kunci akunmu sendiri, dan menilai hasilnya.

Contoh hasil resep ini (video) bisa ditonton di Threads/YouTube Paket Komplit AI:
- **Ep1 「免费的粥」 (Bubur Gratis)**: 65 detik, 9:16, 60 fps, 19 shot dari 11 render multishot. Komedi satir istana: Kaisar
  membuat program bubur gratis, pejabatnya mengakali, lalu belokan gelap di akhir. Dialog Mandarin + subtitle Indonesia,
  VO narator, kartu nama ZH+ID, musik per babak tanpa celah, stinger ala 短剧, dan finishing ffmpeg.
- **Trailer 「汤勺侠」 (Pendekar Sendok)**: 74 detik, dua jurus VFX, kartu judul emas.

Folder `contoh/` berisi bahan aslinya: enam lembar karakter, keyframe jurus sendok, dan prompt satu-shot jurus itu
(gerak per fase + VFX di detik kontak).

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu membantu pemilik laptop ini membuat **episode dracin pendek** (短剧 vertikal, kostum dinasti Tiongkok, dialog
Mandarin, subtitle Indonesia) dengan tokoh AI buatan mereka sendiri, memakai resep yang dipakai produksi sungguhan oleh
Paket Komplit AI:
naskah 1 menit → **storyboard + tata posisi** → plat & tokoh → suara (ElevenLabs, satu take) → render MiniMax H3
**multishot** di pod GPU (mesin **pi-H3 2 langkah**) → cek → pasca 60 fps → musik per babak → rakit (teks ZH+ID, stinger) →
finishing ffmpeg.

**Versi 1.1 mengganti mesin render** dari graf lama 8 langkah ke pi-H3 2 langkah (UNET ref2va int8 + adapter pi-H3 + node
piFlow; susunan lain tetap: realism 0,5, Molmo2, SigmaShift 12/3, euler, audio dikunci T8). Dengan mesin baru baru SATU klip
dracin yang dirender dan diukur (klip Ep1 e1g03, dua tokoh, seed dan bahan sama, §2). Temuan prompt, bibir, dan cek lain di
bawah berasal dari graf lama kecuali disebut lain; episode penuh di pi-H3 belum diuji. Karena itu periksa klip pertama dengan
teliti (§9).

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.** Aturan penting tersebar (terutama §4, §8, §13);
   yang terlewat baru ketahuan sesudah GPU dibayar.
2. **Bongkar lampiran** (bagian terakhir, di antara `<<<BERKAS jalur>>>` dan `<<<AKHIR>>>`). Tanyakan folder proyeknya
   (usul: `~/dracin-ai`), lalu jalankan pembongkar §15.
3. **Kerjakan fase demi fase (§3–§12), berurutan.** Satu fase selesai dan dinilai pemilik, baru lanjut.
4. **Kunci dan kata sandi:** pemilik menyimpannya sendiri (`~/.elevenlabs_key` atau variabel lingkungan `ELEVENLABS_API_KEY`).
   Jangan pernah menampilkan, mencetak, mengulang, atau menulis isi kunci ke log atau berkas proyek.
5. **Yang berbayar selalu minta izin dulu**, dengan perkiraan biayanya (pod GPU, suara, musik, gambar). Pod yang sudah tidak
   dipakai: **hancurkan sendiri lewat `alat/vast.py hapus`** sesudah pemilik setuju (bukan cuma dimatikan; disk tetap ditagih).
6. **Satu dulu, baru banyak.** Render satu klip, periksa, baru klip berikutnya. Skrip berhenti di galat pertama.
7. **Periksa hasil sendiri sebelum melapor**, dengan ukuran (potongan, durasi, LUFS, lembar frame). Yang menilai rasa tetap pemilik.
8. **Patuhi §1.**

## 1. Aturan isi dan lisensi (wajib)

**MiniMax H3** dipakai di bawah *MiniMax H3 Community License Agreement*
(https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE). Ringkasan (bukan nasihat hukum; teks lisensi yang berlaku):
- Syarat pemakaian lengkap ada di teks lisensi di atas; pemilik yang membacanya dan memutuskan. **Lokasi pod GPU bebas**, di
  negara mana pun; pilih penawaran dengan internet cepat dan biaya total paling murah (§7).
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
| RIFE 4.7 (60 fps) | github.com/Fannovel16/ComfyUI-Frame-Interpolation | MIT |
| DLSS5 (opsional) | github.com/Konohamaru04/ComfyUI-NVIDIA-DLSS-Frame-Interpolation | build komunitas, bukan rilis resmi NVIDIA |
| Ma Shan Zheng, Lato | fonts.google.com | SIL Open Font License |

**Suara:** pakai suara Voice Library ElevenLabs atau Voice Design. **Jangan** mengklon suara orang nyata, artis, atau tokoh
anime/film tanpa izin tertulis pemiliknya.
**Musik:** ElevenLabs Music (instrumental) atau musik yang memang boleh kamu pakai. Lagu terkenal hanya untuk latihan
pribadi yang tidak diunggah. **Stinger/SFX:** pustaka CC0/CC BY (Openverse, freesound); catat kreditnya.

**Isi yang tidak boleh dibuat** (Acceptable Use Policy H3 dan aturan platform): wajah, nama, atau suara orang nyata tanpa
izin tertulisnya (termasuk menyindir tokoh nyata dengan wajahnya); anak di bawah umur; konten seksual; hoaks, fitnah, SARA;
video AI yang disamarkan sebagai rekaman asli. **Selalu beri label AI** saat posting. Tokoh di paket ini tokoh rekaan.

## 2. Yang dibutuhkan

**Di laptop:** agen AI, Python 3.10+ dengan `numpy` dan `opencv-python-headless`, ffmpeg (dengan libass), OpenSSH, curl.
Font: unduh **Ma Shan Zheng** dan **Lato** (Black) dari fonts.google.com ke folder `font/` proyek.
Agen: periksa satu per satu dan bantu pasang yang belum ada.

**Akun** (perkiraan November 2026, cek halaman resminya):

| akun | untuk | perkiraan |
|---|---|---|
| satu langganan agen AI | menjalankan langkah-langkah ini | ±$20/bulan |
| Codex **atau** Nano Banana (Gemini) | lembar tokoh, plat lokasi | ikut langganan yang ada |
| ElevenLabs Creator atau lebih | dialog eleven_v4 + Scribe + Music | mulai $22/bulan |
| vast.ai | pod RTX 5090 32 GB, RAM ≥40 GB, disk ≥150 GB | ±$0,4–1,4/jam |

**Angka render H3 (mesin pi-H3 2 langkah, v1.1):** satu klip multishot Ep1 (e1g03, dua tokoh, 2 potongan, 928×1664 dari `--mp 1.5`,
192 frame, 6 acuan, audio dikunci, seed dan bahan sama): **75,2 detik GPU** di vast.ai RTX 5090 32 GB; graf lama 8 langkah di
pod yang sama 259,2 detik. Sumber: uji sesi pi-H3 Paket Komplit AI, 26 Nov 2026. Uji kedua di produksi dracin (26 Nov 2026, 1248×1248,
192 frame, prompt/acuan/seed sama): **81 detik** pi-H3 lawan 247 detik graf lama. Satu episode penuh belum dirender di pi-H3.

**Perkiraan GPU satu episode 60–65 detik dengan graf lama** (Ep1, sebelum v1.1): 11 render multishot × ±4–7 menit + render ulang
±4 klip, pasca 19 shot ±2–3 menit per shot → ±2–3 jam GPU. Sekadar pembanding; v1.1 tidak memakai graf itu, dan pasca tidak berubah.

## 3. Fase 1: Naskah 1 menit

Isi `templat/storyboard.md` §1. Bentuk yang terbukti (Ep1):
- **3 detik pertama menghantam**: shot lebar + VO narator + taiko/gong.
- **Bukan seluruhnya dialog.** Ada VO di awal, shot reaksi/sisipan tanpa bicara, dan "hantaman" judul di tengah.
- Komedi dulu, lalu **belokan gelap** (hening 0,5 dtk → kabar buruk → close-up dingin), lalu **kail** ke episode berikutnya.
- Dialog Mandarin pendek dan padat (satu kalimat 2–4 dtk). Terjemahan Indonesia ditulis bersamaan untuk subtitle.

## 4. Fase 2: Storyboard dan tata posisi (WAJIB sebelum gambar dan GPU)

Isi `templat/storyboard.md` §2–§3, lalu **tunjukkan ke pemilik**. Kalau agenmu bisa memanggil model kedua, minta ia menilai
storyboard-nya dulu (di Ep1, penilaian kedua mengubah 12 shot jadi 20 shot dengan sumbu yang benar).
Aturan yang lahir dari kesalahan nyata:
- **Shot lebar pembuka** yang memperlihatkan seluruh ruangan, sebelum close-up apa pun.
- **Satu sumbu per ruangan, kamera selalu di satu sisi.** Arah hadap tiap tokoh tetap sepanjang adegan.
- **Kalau singgasana terlihat, Kaisar harus duduk di sana.** Pejabat yang bicara ke Kaisar diambil dari arah singgasana
  (latarnya pintu/pilar), bukan dengan singgasana kosong di belakangnya.
- **Lawan bicara harus jelas** dan ada di ruangan yang sama.
- **Durasi shot = ucapan terukur + aksi.** Shot 5 dtk dengan dialog 2 dtk lalu mengangguk = membosankan.
- **Close-up pertama disimpan** untuk belokan gelap.
- Variasi bingkai: lebar, medium, MCU, sudut rendah/tinggi. Tidak ada tokoh yang menatap kamera.
- Tanpa adu fisik/perkelahian pakai benda (H3 merusaknya). Jurus = efek cahaya.
- Figuran sedikit dan **berbeda-beda**; tulis tiap orang dengan baju dan posisi sendiri (H3 suka membuat "kembar").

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

## 5. Fase 3: Plat lokasi dan tokoh

1. **Plat** (`templat/gambar-plat.txt`): satu set per ruangan **dalam satu sesi gambar**, satu plat per sudut kamera di
   storyboard. Plat = `<Picture 1/2>` di prompt (latar tiap shot). Plat yang memperlihatkan singgasana kosong di belakang
   pejabat dibuang.
   **Jalur gerak tokoh tidak boleh dipotong benda dekat lensa** (pilar, tepi pintu, tiang spanduk, meja di latar depan). Tarik garis
   dari posisi awal tokoh ke posisi akhirnya; kalau garis itu melewati benda di latar depan, model hanya bisa menembus atau menghapus
   benda itu. **Ganti platnya, bukan kalimat prompt-nya**: buang bendanya, geser sudut supaya benda itu di tepi, atau ubah aksinya.
   (Terukur di resep Drama AI, uji sesi pi-H3 26 Nov 2026: kalimat "lewat di kanan tiang" tidak menolong; pi-H3 mempertahankan
   tiang di frame pertama, lalu tokohnya menembus tiang itu di detik 2–3.)
2. **Tokoh** (`templat/gambar-tokoh.txt`): lembar busana + foto wajah per tokoh. Tulis wajah Indonesia/Asia Tenggara
   secara eksplisit; tanpa itu model memberi wajah Eropa/India.
3. Tunjukkan semua gambar ke pemilik sebelum lanjut.

## 6. Fase 4: Suara (dibuat DULU, sebelum GPU)

1. Satu `voice_id` per tokoh dari Voice Library (filter bahasa Mandarin) atau Voice Design. Narator dibedakan jelas dari tokoh.
2. Isi `templat/dialog-zh.json` → `suara/dialog.json`: **semua kalimat episode dalam SATU take**, tiap kalimat diberi tag
   subteks pendek bahasa Inggris (`[quiet, smooth, sly]`, `[booming, delighted, proud]`). `"language_code": "zh"`.
3. `python3 alat/suara.py suara/dialog.json suara/take.mp3` (berbayar, minta izin).
4. `python3 alat/cek-take.py suara/take.mp3 suara/dialog.json --bahasa zho --json suara/scribe.json` (Scribe). Selisih
   homofon (官阶/关节) tidak apa-apa; kata yang hilang/terpotong = ulangi take.
5. Potong per kalimat **di hening antar-kata** (bukan di batas segmen ElevenLabs, yang terukur memotong 80 ms awal 「朕」):
   `python3 alat/potong-dialog.py --take suara/take.mp3 --naskah suara/dialog.json --keluar suara/ --bahasa zho --tokoh <voice_id>=KAISAR ...`.
   Catatan jujur: alat ini terbukti untuk bahasa Indonesia; untuk Mandarin belum diuji di paket ini. Kalau GAGAL menyelaraskan,
   agen memotong sendiri dengan ffmpeg di celah antar-karakter dari `suara/scribe.json` (cara yang dipakai di Ep1).
6. **Kunci audio per klip** (`alat/potong-kunci.py`): hanya suara tokoh yang TAMPIL di klip itu, pada jam ia bicara di
   storyboard; VO narator TIDAK masuk kunci (dipasang saat rakit). Panjang klip harus 17k+5 frame (24 fps).
7. Minta pemilik **mendengar** take-nya.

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
   murah (bukan di Tiongkok karena Hugging Face diblokir di sana). vast.ai menagih unduhan per GB, dan tarifnya beda sampai 10x
   antar-host: unduhan model ±56 GB bisa ±$0,15 atau ±$2,2. Karena itu daftarnya diurutkan dari perkiraan total ($/jam × waktu
   kerja + biaya unduh/unggah), bukan dari $/jam saja. Pilih baris teratas. Kalau kosong: `cari --min-mbps 700`.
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
3. Uji: `ssh pod 'nvidia-smi --query-gpu=name,memory.total --format=csv; free -g; df -h /workspace'`.
4. `scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'`
   → tunggu `PASANG-SELESAI` (`ssh pod 'tail -n 20 /root/pasang.log'`). DLSS opsional: `DLSS=1`.
   Skrip ini memasang mesin pi-H3: UNET ref2va dan adapter pi-H3 (ukurannya dicek per byte) dan node ComfyUI-piFlow pada
   commit yang diuji. Ia juga mencetak versi ComfyUI (piFlow butuh 0.45.0 atau lebih baru) dan versi transformers/accelerate.
   Kalau log berakhir `PASANG-SELESAI-DENGAN-GAGAL`, baca baris `GAGAL` dan perbaiki dulu sebelum render. Baris
   "node resep yang terbaca" harus 12 dari 12. Molmo2 dipasang lewat `requirements-molmo.txt` (transformers 4.57.1 + accelerate); terukur 26 Nov 2026 di pod vast baru: tanpa itu render pertama gagal `No module named accelerate`. Kalau render pertama galat `No module named accelerate`
   atau `... unexpected keyword cache`, lihat §13.
5. Terowongan: `ssh -N -L 8188:localhost:18188 pod`.

## 8. Fase 6: Prompt dan render MULTISHOT

**Satu klip render = 2–3 shot di SATU lokasi**, ≤226 frame (9,4 dtk). Contoh lengkap: `templat/prompt-multishot-dracin.txt`
(Ep1, klip saudagar → Kaisar). Ditulis **tangan** per klip, kalimat demi kalimat:
- `<Picture 1> is the location of [Shot 1], <Picture 2> is the location of [Shot 2].` Picture 1..N = plat tiap shot,
  sesudahnya lembar busana + wajah tiap tokoh (maks. 9 gambar).
- `[Shot 2] At 00:03.900 the camera cuts to …`; jam dari kunci audio. Satu penutur per shot; dialog di `<d>[Chinese] …</d>`.
- **Arah hadap ditulis tegas**: "his body and his face turned toward the left side of the frame". Untuk close-up yang
  harus menyamping: "side profile … the camera sees only the right side of his face, his right cheek and his right ear".
  (Terukur: "three-quarter view, face turned left" saja → Kaisar tetap menatap kamera.)
- **Kulit berminyak** dipicu kata cahaya/matahari ("warm late afternoon sun", "sunbeams"). Buang kata-kata itu, biarkan
  plat membawa suasana, tulis "dry matte powdered skin … dull and soft like paper".
- **Figuran kembar**: "exactly three officials … each completely different" + rinci baju tiap orang.
- **Aksi yang tidak boleh terjadi jangan didekati**: "spoon toward his mouth … stops before" tetap berakhir dimakan;
  yang berhasil "lowers the spoon to chest height, a forearm's length from his face".
- Baris pertama `r34l1sm`. **Nol kata negatif di seluruh prompt, termasuk soal kamera** (no/not/never/without/nothing/nobody; aturan pemilik 27 Nov 2026: "no zoom" pasti zoom). Tulis keadaan positifnya. `kirim` menolak prompt yang memuatnya; dialog di `<d>…</d>` dikecualikan.
- Hindari juga kata yang memanggil masalah: eye / gaze / zoom / light / lamp / lantern / cinematic.

Render (resep di `kirim.py` dan `graf-render.json`: pi-H3 2 langkah = UNET ref2va int8 + realism 0,5 + adapter pi-H3, Molmo2,
SigmaShift 12/3, pi-Flow Scheduler 2 langkah, euler, audio dikunci). `kirim.py` menolak sebelum GPU dipakai kalau node piFlow,
UNET ref2va, atau adapter pi-H3 belum ada di pod:
```
python3 alat/kirim.py --prompt prompt/g03.txt --kunci suara/kunci-g03.wav \
  --ref plat/plat-pejabat.png --ref plat/plat-singgasana.png --ref tokoh/saudagar-busana.png --ref tokoh/saudagar-wajah.png \
  --ref tokoh/kaisar-busana.png --ref tokoh/kaisar-wajah.png --mp 1.5 --keluar mentah/g03-saudagar-kaisar.mp4
```
Ep1 dirender di 928×1664 (±1,5 MP, `--mp 1.5`) dan bibir lolos di medium close-up (graf lama). Kalau di pod-mu bibir terlihat
diam, turunkan ke `--mp 0.6` untuk klip itu (terukur di resep Drama AI, graf lama). **`--mp 1.5` adalah batas aman pi-H3**: di
2 MP adegan tangan memunculkan 3–4 tangan (uji pi-H3), dan `kirim.py` menolak `--mp` di atas 1.5.
**Watak pi-H3** (uji sesi pi-H3, 26 Nov 2026): **kadang membingkai lebih dekat** (tokoh tampak lebih besar daripada yang ditulis
prompt; 3 dari 7 adegan yang diuji; di klip dracin uji itu shot Kaisar sedikit lebih rapat). Cek bingkai di render pertama.
Satu klip dulu, cek, baru berikutnya.

## 9. Fase 7: Cek tiap klip (UKUR)

1. **Potongan:** `rakit-dracin.py` mendeteksinya sendiri; cek manual:
   `ffmpeg -i mentah/g03.mp4 -vf "select='gt(scene,0.2)',showinfo" -an -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'`.
   Potongan jatuh ±0,1–0,6 dtk dari jam di prompt; itu wajar.
2. **Lembar frame 2 fps**: wajah sama dengan acuan, arah hadap sesuai storyboard, tidak menatap kamera, tidak berminyak,
   tidak ada figuran kembar, latar sesuai plat. Cek juga **bingkai sesuai storyboard** (pi-H3 kadang membingkai lebih dekat, §8),
   **dua tangan per orang**, dan **benda dekat lensa** (pilar, tepi pintu) masih ada dan tidak ditembus tokoh (§5). Kalau
   ditembus: ganti platnya, bukan prompt.
3. Gagal → ganti **satu** hal (satu kalimat prompt ATAU seed), render ulang klip itu saja, simpan dengan nama baru.

## 10. Fase 8: Pasca 60 fps

`python3 alat/pasca.py mentah/g03.json pasca/g03-saudagar-kaisar.mp4` per klip (RIFE 60 dulu di resolusi asli, baru DLSS 2x;
`--tanpa-dlss` kalau DLSS tidak dipasang). Pasca jalan di pod dan membaca klip langsung dari folder output pod.
Di batas potongan multishot RIFE membuat satu frame bayangan; `rakit-dracin.py` membuang satu frame di tiap batas.
Kalau nanti satu klip diganti, **pasca ulang klip itu saja**.
**Pod sendiri dengan RAM ≥200 GB** (`vast.py sewa --ram 200`): DLSS jangan dipotong, pakai `pasca.py ... --dlss-potong 5000`.
Terukur 30 Nov 2026 (RTX 5090, RAM 257 GB, klip 861 frame 60 fps → 2x): dipotong per 100 = 225 dtk DLSS (9 job), satu job utuh
= 130 dtk (42% lebih cepat); puncak RAM pod ±100 GB. Pod dengan RAM di bawah ±128 GB (bawaan sewa ≥40 GB) tetap dipotong.

## 11. Fase 9: Musik, stinger, rakit

1. **Musik per babak** (`alat/musik.py templat/musik-gaya.txt <detik> musik/babak-a.mp3`, berbayar): satu cue per babak
   (aula, dapur/lumbung, upacara, canggung, twist, kail), masing-masing sedikit lebih panjang dari babaknya. Skrip
   memeriksa detik yang meredup. **Musik tidak boleh putus** (penonton protes "gk boleh sepi").
2. **Aturan audio 短剧** (riset 2026):
   - 3 dtk pertama menghantam (taiko + gong).
   - Komedi: efek ritme pendek (boing, siulan turun, record scratch, jangkrik).
   - Twist: hening ±0,5 dtk → benturan → musik tegang; kejutan: dengung telinga/detak jantung.
   - Whoosh pendek (<0,8 dtk) hanya saat pindah tempat atau teks penting muncul.
   - Musik −12 s.d. −18 dB di bawah dialog, peredaman ringan (sidechain ratio 3, sudah di skrip).
   Stinger dari pustaka CC0/CC BY, kreditnya dicatat.
3. **Rakit**: isi `templat/rakit.json` → `rakit/rakit.json` (shot, teks, musik, stinger, VO), lalu
   `python3 alat/rakit-dracin.py rakit/rakit.json final/ep01.mp4`. Pertama dengan `"fps": 24` tanpa `video`
   (pratinjau cepat dari klip mentah, ±15 dtk di laptop); tunjukkan ke pemilik, baru versi 60 fps dari `pasca/`.
   - **Setiap tulisan Mandarin diberi terjemahan Indonesia** (`"terjemah"`), termasuk kartu EP, judul, lokasi, stiker, dan kartu akhir.
   - **Hantaman judul ditahan ±1,2–1,5 dtk** (di Ep1 0,55 dtk terasa kurang lama).
   - Periksa snapshot di tengah tiap teks: tidak boleh menutupi wajah.
   - Sesudah mengganti klip, bandingkan `final/ep01-kerja/timeline.json` dengan versi yang sudah disetujui; durasi
     tiap shot yang bergeser >0,1 dtk berarti potongan/klipnya berubah; cek dulu sebelum finishing.

## 12. Fase 10: Finishing dan kirim

1. `python3 alat/finishing-dracin.py final/ep01.mp4 final/ep01-fin.mp4`: halation, vignette, grain film (gaya yang dipilih
   pemilik dibanding Blender). Trailer dengan jurus: `--benturan 49.55,52.33 --judul 66.8,70.0` (kilat, bloom, guncang di
   detik benturan, kilau emas di kartu judul). Uji 6 dtk dulu (`--mulai --durasi`).
2. Versi kirim <50 MB: `ffmpeg -i final/ep01-fin.mp4 -vf scale=1080:1920:flags=lanczos -c:v libx264 -b:v 4.9M -maxrate 6.5M -bufsize 10M -c:a aac -b:a 160k -movflags +faststart -map_metadata -1 final/ep01-kirim.mp4`
   (ganti `libx264` dengan `h264_nvenc`/`h264_videotoolbox` kalau ada).
3. Tonton bersama pemilik. Posting: **label konten AI**, caption menyebut AI dan "MiniMax H3".
4. **Hancurkan pod sendiri** lewat `python3 alat/vast.py hapus <id_pod> --ya` sesudah semua hasil ditarik ke laptop dan
   pemilik setuju, lalu pastikan `python3 alat/vast.py daftar` kosong (kalau alat bilang "MASIH ADA": lapor ke pemilik bahwa
   pod BELUM terhapus dan masih ditagih).

## 13. Kalau gagal (semuanya pernah terjadi di produksi)

| gejala | sebab terukur | yang dilakukan |
|---|---|---|
| tokoh menatap kamera di close-up | "three-quarter view" saja | tulis side profile + "camera sees only the right side of his face" |
| kulit berkilap/berminyak | kata cahaya/matahari di prompt | buang kata itu, tulis "dry matte powdered skin" |
| tiga pejabat berwajah sama | figuran tidak dirinci | "exactly three … each completely different" + baju tiap orang |
| sendok "hampir dimakan" tetap dimakan | aksi didekati | tulis posisi akhir yang jauh dari aksi |
| singgasana kosong di belakang pejabat | sumbu/plat salah | plat dari arah singgasana; storyboard §2 |
| ujung kata terpotong (「朕」 hilang) | dipotong di batas segmen ElevenLabs | potong di hening antar-kata (`potong-dialog.py`) |
| potongan multishot meleset | wajar ±0,1–0,6 dtk | jangan pakai jam prompt; `rakit-dracin.py` mendeteksi dari klip |
| teks/suara bergeser hingga 2–3 dtk di versi 60 fps | potongan dihitung dengan fps keluaran | klip MENTAH 24 fps dipakai untuk deteksi (sudah di skrip); bandingkan timeline.json |
| frame bayangan di potongan | RIFE melintasi potongan | satu frame dibuang di tiap batas (sudah di skrip) |
| musik hilang di tengah | cue meredup sendiri | `musik.py` memeriksa; buat ulang dengan kalimat "no fade out" |
| `DITOLAK ComfyUI (400)` | node/model belum terbaca | tunggu `PASANG-SELESAI`, restart ComfyUI |
| `DITOLAK: node belum terbaca di pod: pi-Flow Scheduler, Load LakonLab Adapter` | node ComfyUI-piFlow belum terpasang, ComfyUI belum direstart, atau ComfyUI lebih lama dari 0.45.0 | jalankan `pasang-pod.sh`, baca baris `GAGAL` (piFlow, versi ComfyUI), restart ComfyUI |
| `DITOLAK: pod belum punya pi_h3_2step_adapter.safetensors` / `minimax_h3_ref2va_pruned_int8_convrot.safetensors` | unduhan belum selesai, gagal, atau salah tempat (adapter di `models/loras`, UNET di `models/diffusion_models`) | jalankan ulang `pasang-pod.sh` (unduhan dilanjutkan, ukuran dicek per byte), restart ComfyUI |
| `GAGAL: ukuran … harus …` di log pasang | unduhan terpotong | jalankan ulang `pasang-pod.sh` |
| render galat `No module named accelerate` atau `Molmo2CausalLMOutputWithPast … unexpected keyword cache` | transformers di pod tidak cocok dengan Molmo2 (terjadi di pod uji pi-H3 dengan transformers 5.x) | `ssh pod '/venv/main/bin/python -m pip install -r /workspace/ComfyUI/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt'`, restart ComfyUI, kirim ulang |
| tokoh tampak lebih besar / lebih dekat dari storyboard | watak pi-H3 (3 dari 7 adegan di uji pi-H3) | lihat lembar render pertama; render ulang dengan seed lain atau tulis bingkainya lebih jelas, satu hal sekali (§9); mana yang menolong belum diuji |
| tangan lebih dari dua | ukuran di atas 1,5 MP (uji pi-H3: 2 MP) | `--mp` paling besar 1.5 |
| tokoh menembus benda dekat lensa (pilar, tepi pintu), atau benda itu lenyap | benda itu memotong jalur gerak tokoh | §5: ganti plat; kalimat prompt tidak menolong (terukur di resep Drama AI) |
| ComfyUI mati saat pasca | RAM pod habis | jangan perbesar potongan pasca; satu job sekali |
| kunci/teks Mandarin jadi kotak | font belum ada | Ma Shan Zheng di `font/` |

## 14. Simpan resep yang berhasil

Begitu episode jadi: tulis `RESEP.md` (voice_id, plat per sudut, seed, prompt tiap klip, rakit.json, catatan gagal).
Episode berikutnya: naskah → storyboard → plat/tokoh → suara → render → cek → pasca → musik → rakit → finishing.

## 15. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke folder yang sama dengan nama `DRACIN-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("DRACIN-AI.md").read_text(encoding="utf-8")
for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", t, flags=re.S | re.M):
    p = pathlib.Path(jalur); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8")
    print("tulis", p)
for d in ("tokoh", "plat", "suara", "prompt", "mentah", "pasca", "musik", "sfx", "font", "rakit", "final"):
    pathlib.Path(d).mkdir(exist_ok=True)
PY
chmod +x alat/*.sh alat/*.py
```

---

## LAMPIRAN: semua skrip dan templat

<<<BERKAS alat/pasang-pod.sh>>>
#!/bin/bash
# pasang-pod.sh: pasang semua yang dibutuhkan resep Dracin AI v1.1 (mesin pi-H3 2 langkah: UNET ref2va int8 + adapter pi-H3 +
# node ComfyUI-piFlow, encoder Molmo2, audio T8) di pod GPU baru. Jalankan DI POD sebagai root:
#   scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
#   ssh pod 'tail -f /root/pasang.log'        # tunggu baris PASANG-SELESAI
# Dibuat untuk template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, python di /venv/main).
# Pod lain: COMFY=/jalur/ComfyUI PY=/jalur/python bash pasang-pod.sh
# DLSS (opsional, butuh Wine): DLSS=1 bash pasang-pod.sh   (lihat bab lisensi dan NOTICE.txt)
# Yang diunduh: perkiraan ±55 GB, dihitung waktu UNET-nya masih UNET lama (v1.0); belum diukur ulang sesudah ganti ke ref2va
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
# Molmo2: molmo_utils dipasang tanpa dependensi di sini; transformers 4.57.1 + accelerate menyusul lewat requirements-molmo.txt.
$PY -m pip install -q --root-user-action=ignore --no-deps molmo_utils || gagal "molmo_utils"
# TERUKUR 26 Nov 2026 (pod vast baru, ComfyUI 0.46, transformers 5.0): tanpa baris berikut render pertama gagal
# "No module named 'accelerate'". Dengan requirements-molmo.txt (transformers 4.57.1 + accelerate) semua resep jalan.
$PY -m pip install -q --root-user-action=ignore -r $C/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt || gagal "pip requirements-molmo"
lap "versi: $($PY -c 'import transformers; print("transformers", transformers.__version__)' 2>&1 | tail -1)  accelerate: $($PY -c 'import accelerate; print(accelerate.__version__)' 2>/dev/null || echo 'tidak ada')"

# pi-H3: node ComfyUI-piFlow (Lakonik, Apache-2.0) di commit yang dipakai uji pi-H3: "Load LakonLab Adapter" dan "pi-Flow Scheduler".
# Tidak punya requirements tambahan. Butuh ComfyUI inti >= 0.45 (uji pi-H3: v0.46.0).
PIFLOW_COMMIT=4355cc47944e3dbfb175d5f4be3f5af0cfdc08f1
if [ "$(git -C ComfyUI-piFlow rev-parse HEAD 2>/dev/null)" != "$PIFLOW_COMMIT" ]; then
  rm -rf ComfyUI-piFlow && git init -q ComfyUI-piFlow && git -C ComfyUI-piFlow fetch -q --depth 1 https://github.com/Lakonik/ComfyUI-piFlow $PIFLOW_COMMIT \
    && git -C ComfyUI-piFlow checkout -q FETCH_HEAD || gagal "node ComfyUI-piFlow"
fi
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
"""kirim.py: render SATU klip MiniMax H3 (reference-to-video, suara dikunci) ke ComfyUI di pod GPU.

Resep Dracin AI v1.1 (Paket Komplit AI, Ep1 "Bubur Gratis", Nov 2026). Mesin: pi-H3 2 langkah.
  UNET minimax_h3_ref2va_pruned_int8_convrot (Comfy-Org) + realism 0,5 (TANPA MysticXXX: dengan MysticXXX bibir diam di
  separuh dialog, terukur di graf lama) + adapter pi_h3_2step_adapter (Load LakonLab Adapter), encoder Molmo2,
  SigmaShift 12/3, pi-Flow Scheduler 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6), euler, 9:16, audio dikunci (T8 lock).
  Ukuran: Ep1 memakai --mp 1.5 (928x1664) = batas aman pi-H3 (di 2 MP muncul tangan ganda); --mp 0.6 = 576x1024.
  Terukur di uji sesi pi-H3 (vast RTX 5090, 26 Nov 2026, seed dan bahan sama): klip dracin 928x1664 192 frame
  259,2 dtk (graf lama 8 langkah) -> 75,2 dtk.

Pakai:
  python3 kirim.py --prompt prompt/b1.txt --kunci suara/kunci-b1.wav \
      --ref acuan/still-duduk.png --ref tokoh/nadia-wajah.png --ref tokoh/raka-wajah.png \
      --keluar mentah/b1.mp4 [--mp 0.6] [--seed 7841] [--url http://127.0.0.1:8188]

Urutan --ref = <Picture 1..N> di prompt (1-9 gambar): Picture 1 = still patokan posisi (atau keyframe), sisanya foto tokoh.
Panjang klip diambil dari trek --kunci (harus tepat N/24 detik dengan N = 17k+5; potong-dialog/potong-kunci yang membuatnya).
Hasil: <keluar>.mp4 (24 fps mentah) + <keluar>.json (prompt_id, letak berkas di pod untuk pasca.py).
--kering graf.json = tulis graf yang akan dikirim ke berkas itu, tanpa mengirim (pod tetap dicek dan acuan tetap diunggah).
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
    a.add_argument("--kunci", required=True, help="trek suara shot ini (wav dari potong-dialog.py / potong-kunci.py)")
    a.add_argument("--keluar", required=True)
    a.add_argument("--seed", type=int, default=7841)
    a.add_argument("--mp", type=float, default=0.6,
                   help="megapiksel 9:16: 0.6 = 576x1024 (dialog); paling besar 1.5 (batas aman pi-H3) untuk shot lebar tanpa dialog")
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
        sys.exit(f"DITOLAK: trek {o.kunci} = {n} frame; harus 17k+5 (mis. 243, 311, 362, 396). Buat ulang dengan potong-kunci.py")

    info = api(url, "/object_info")
    cek_pod(info)

    # --- isi graf ---
    g = json.loads(GRAF.read_text())
    prefix = o.prefix or f"dracin/{pathlib.Path(o.keluar).stem}-{uuid.uuid4().hex[:4]}"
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

    pid = api(url, "/prompt", {"prompt": g, "client_id": "dracin-" + uuid.uuid4().hex[:8]}).get("prompt_id")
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

<<<BERKAS alat/potong-dialog.py>>>
#!/usr/bin/env python3
"""potong-dialog.py: potong SATU take dialog ElevenLabs (Text-to-Dialogue) jadi trek per giliran dan per tokoh,
dengan titik potong di hening ANTAR KATA, bukan di batas segmen ElevenLabs.

Kenapa: `voice_segments` dari ElevenLabs bisa meleset 0,1–1,1 detik dari suara sebenarnya. Kalau dipotong di sana,
kata terakhir terpotong ("orang lain" jadi "orang la") dan potongannya pindah ke giliran tokoh lain.
Alat ini:
  1. menranskripsi take dengan Scribe (jam per kata),
  2. menyelaraskan kata Scribe ke teks naskah tiap giliran (bukan menghitung jumlah kata),
  3. memotong di tengah hening antara kata terakhir giliran i dan kata pertama giliran i+1, dan MENGUKUR bahwa titik itu hening,
  4. menyisipkan jeda aksi yang diminta, lalu membuat trek induk dan satu trek per tokoh (tokoh lain dibisukan),
  5. memeriksa ulang tiap trek tokoh dengan Scribe: semua kalimatnya harus ada, dan kalimat tokoh lain tidak boleh ikut.
     Gagal = keluar dengan kode 1 dan pesan jelas. Tidak ada hasil setengah jadi yang diam-diam dipakai.

Pakai:
  ELEVENLABS_API_KEY=... python3 potong-dialog.py --take take.mp3 --naskah dialog.json --keluar suara/ \
      --tokoh <voice_id>=NADIA --tokoh <voice_id>=RAKA --jeda awal=9 --jeda 2=1.0 --jeda 4=3 --jeda akhir=7

  --naskah   : JSON permintaan Text-to-Dialogue yang dipakai membuat take (berisi "inputs": [{voice_id, text}]).
               Tag [..] di teks diabaikan saat menyelaraskan.
  --jeda N=d : hening d detik SESUDAH giliran N (0 = giliran pertama). "awal" = sebelum giliran pertama, "akhir" = sesudah terakhir.
  --gain-db  : penguatan trek dialog (bawaan 0).
Keluaran di --keluar:
  dialog-induk.wav, dialog-<tokoh>.wav, giliran/NN-<TOKOH>.wav, jam-induk.json (jam tiap giliran + tiap kata, di jam trek induk),
  scribe-take.json, laporan.txt.
Butuh: ffmpeg, python3 (tanpa paket tambahan).
"""
import argparse, json, os, re, subprocess, sys, unicodedata, difflib, pathlib, urllib.request, uuid

SR = 48000


def scribe(path, key, lang):
    b = uuid.uuid4().hex
    body = b"".join([
        f"--{b}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n".encode(),
        f"--{b}\r\nContent-Disposition: form-data; name=\"language_code\"\r\n\r\n{lang}\r\n".encode(),
        f"--{b}\r\nContent-Disposition: form-data; name=\"timestamps_granularity\"\r\n\r\nword\r\n".encode(),
        f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{pathlib.Path(path).name}\"\r\nContent-Type: application/octet-stream\r\n\r\n".encode(),
        pathlib.Path(path).read_bytes(), f"\r\n--{b}--\r\n".encode()])
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body,
                                 headers={"xi-api-key": key, "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.load(urllib.request.urlopen(req, timeout=600))


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = re.sub(r"[^a-z0-9]+", "", s)
    # ejaan lisan yang sering beda antara naskah dan Scribe
    return {"nggak": "gak", "enggak": "gak", "ngga": "gak", "tahunya": "taunya", "ee": "eh"}.get(s, s)


def token_naskah(teks):
    teks = re.sub(r"\[[^\]]*\]", " ", teks).replace("...", " ").replace("…", " ")
    return [t for t in teks.split() if norm(t)]


def ffmpeg(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def pcm(path, t0=None, t1=None):
    a = ["ffmpeg", "-v", "error"] + (["-ss", f"{t0:.3f}", "-to", f"{t1:.3f}"] if t0 is not None else []) + ["-i", str(path), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]
    import array
    x = array.array("h"); x.frombytes(subprocess.run(a, capture_output=True, check=True).stdout); return x


def db_rms(x):
    import math
    if not x: return -120.0
    return 10 * math.log10(sum(v * v for v in x) / len(x) / 32768 ** 2 + 1e-12)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--take", required=True); ap.add_argument("--naskah", required=True); ap.add_argument("--keluar", required=True)
    ap.add_argument("--tokoh", action="append", default=[], help="voice_id=NAMA")
    ap.add_argument("--jeda", action="append", default=[], help="N=detik | awal=detik | akhir=detik")
    ap.add_argument("--bahasa", default="ind"); ap.add_argument("--gain-db", type=float, default=0.0)
    ap.add_argument("--kunci-file", help="berkas berisi API key ElevenLabs (baris pertama); bawaan env ELEVENLABS_API_KEY")
    ap.add_argument("--min-hening", type=float, default=0.12, help="celah minimum (dtk) antar giliran agar boleh dipotong")
    ap.add_argument("--tanpa-cek", action="store_true", help="lewati pemeriksaan ulang Scribe per tokoh (tidak disarankan)")
    o = ap.parse_args()
    key = (open(o.kunci_file).readline().strip() if o.kunci_file else os.environ.get("ELEVENLABS_API_KEY", ""))
    if not key: sys.exit("GAGAL: tidak ada API key (ELEVENLABS_API_KEY atau --kunci-file)")
    out = pathlib.Path(o.keluar); (out / "giliran").mkdir(parents=True, exist_ok=True)
    lap = []
    def catat(s): print(s); lap.append(s)

    inputs = json.load(open(o.naskah))["inputs"]
    nama = dict(x.split("=", 1) for x in o.tokoh)
    for x in inputs: nama.setdefault(x["voice_id"], x["voice_id"][:6])
    jeda = {}
    for x in o.jeda:
        k, v = x.split("=", 1); jeda[{"awal": -1, "akhir": len(inputs) - 1}.get(k, None) if k in ("awal", "akhir") else int(k)] = float(v)

    # 1. Scribe pada take
    sc = scribe(o.take, key, o.bahasa); json.dump(sc, open(out / "scribe-take.json", "w"), indent=1, ensure_ascii=False)
    W = [w for w in sc["words"] if w.get("type") == "word" and norm(w["text"])]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", o.take], capture_output=True, text=True).stdout)

    # 2. selaraskan kata Scribe ke token naskah (label giliran per token)
    tok, lab = [], []
    for i, x in enumerate(inputs):
        for t in token_naskah(x["text"]): tok.append(norm(t)); lab.append(i)
    sm = difflib.SequenceMatcher(a=tok, b=[norm(w["text"]) for w in W], autojunk=False)
    giliran_kata = [None] * len(W)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): giliran_kata[blk.b + j] = lab[blk.a + j]
    cocok = sum(g is not None for g in giliran_kata)
    # kata tak tercocok ikut giliran tetangga yang celah jamnya lebih rapat (kata dalam satu kalimat berdempetan)
    for j, g in enumerate(giliran_kata):
        if g is None:
            kiri = next((giliran_kata[i] for i in range(j - 1, -1, -1) if giliran_kata[i] is not None), None)
            kanan = next((giliran_kata[i] for i in range(j + 1, len(W)) if giliran_kata[i] is not None), None)
            celah_kiri = W[j]["start"] - W[j - 1]["end"] if j > 0 else 99
            celah_kanan = W[j + 1]["start"] - W[j]["end"] if j + 1 < len(W) else 99
            giliran_kata[j] = kiri if kanan is None or (kiri is not None and celah_kiri <= celah_kanan) else kanan
    # urutan giliran harus naik
    for j in range(1, len(W)):
        if giliran_kata[j] < giliran_kata[j - 1]: giliran_kata[j] = giliran_kata[j - 1]
    catat(f"kata Scribe {len(W)}, kata naskah {len(tok)}, tercocok {cocok} ({cocok / max(len(tok), 1) * 100:.0f}%)")
    if cocok / max(len(tok), 1) < 0.85: sys.exit("GAGAL: kurang dari 85% kata naskah ditemukan di take. Take tidak sesuai naskah; cek dulu.")
    per = [[w for w, g in zip(W, giliran_kata) if g == i] for i in range(len(inputs))]
    for i, ws in enumerate(per):
        if not ws: sys.exit(f"GAGAL: giliran #{i} ({inputs[i]['text'][:40]}) tidak terdengar di take.")

    # 3. titik potong di tengah celah, lalu ukur heningnya.
    # Bunyi non-kata di celah (tawa, helaan napas = tag [..] ElevenLabs di AWAL kalimat) ikut giliran SESUDAHNYA,
    # jadi celahnya dihitung sampai awal bunyi itu. Tanpa ini tawa/helaan terbelah dan separuhnya masuk trek tokoh lain.
    EV = [e for e in sc["words"] if e.get("type") == "audio_event"]
    cut = [0.0]
    for i in range(len(per) - 1):
        a, b = per[i][-1]["end"], per[i + 1][0]["start"]
        ev = [e for e in EV if a - 0.05 <= e["start"] < b]
        if ev:
            b = min(e["start"] for e in ev)
            catat(f"bunyi {', '.join(e['text'] for e in ev)} di celah #{i}|#{i + 1} -> ikut giliran #{i + 1}")
            if b - a < 0.06: a = b - 0.06
        if b - a < o.min_hening:
            catat(f"PERINGATAN: celah giliran #{i}|#{i + 1} cuma {b - a:.2f} dtk (kata bersambung)")
        cut.append(round((a + b) / 2, 3))
    cut.append(round(dur, 3))
    lantai = sorted(db_rms(pcm(o.take, w["end"], w["end"] + 0.05)) for w in W)[len(W) // 4]
    for i in range(1, len(cut) - 1):
        d = db_rms(pcm(o.take, cut[i] - 0.03, cut[i] + 0.03))
        catat(f"potong #{i - 1}|#{i} di {cut[i]:.2f} dtk: '{per[i - 1][-1]['text']}' -> '{per[i][0]['text']}', {d:.1f} dB")
        if d > max(lantai, -45) + 12: sys.exit(f"GAGAL: titik potong {cut[i]:.2f} dtk tidak hening ({d:.1f} dB). Periksa take.")

    # 4. rakit trek induk + per giliran + per tokoh
    parts, jam, bnd, t = [], [], [], 0.0
    if jeda.get(-1): parts.append(("sil", jeda[-1])); t += jeda[-1]
    for i, ws in enumerate(per):
        a, b = cut[i], cut[i + 1]; s = nama[inputs[i]["voice_id"]]
        jam.append({"giliran": i, "siapa": s, "mulai": round(t + ws[0]["start"] - a, 3), "selesai": round(t + ws[-1]["end"] - a, 3),
                    "kata": [[w["text"], round(t + w["start"] - a, 3), round(t + w["end"] - a, 3)] for w in ws], "potong_take": [a, b]})
        bnd.append((t, t + b - a, s)); parts.append(("take", a, b)); t += b - a
        ffmpeg("-i", o.take, "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-ar", str(SR), "-ac", "2", str(out / "giliran" / f"{i:02d}-{s}.wav"))
        if jeda.get(i): parts.append(("sil", jeda[i])); t += jeda[i]
    fl = [f"aevalsrc=0:d={p[1]}:s={SR}:c=stereo[s{n}]" if p[0] == "sil" else f"[0:a]atrim={p[1]}:{p[2]},asetpts=N/SR/TB,aresample={SR},aformat=channel_layouts=stereo[s{n}]" for n, p in enumerate(parts)]
    fl.append("".join(f"[s{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1,volume={o.gain_db}dB[o]")
    ffmpeg("-i", o.take, "-filter_complex", ";".join(fl), "-map", "[o]", "-ar", str(SR), str(out / "dialog-induk.wav"))
    json.dump(jam, open(out / "jam-induk.json", "w"), indent=1, ensure_ascii=False)
    tokoh = sorted(set(nama[x["voice_id"]] for x in inputs))
    for s in tokoh:
        cond = "+".join(f"between(t,{x0:.3f},{x1:.3f})" for x0, x1, q in bnd if q != s) or "0"
        ffmpeg("-i", str(out / "dialog-induk.wav"), "-af", f"volume=enable='{cond}':volume=0", str(out / f"dialog-{s.lower()}.wav"))
    catat(f"trek induk {t:.2f} dtk, {len(per)} giliran, tokoh: {', '.join(tokoh)}")
    for j in jam: catat(f"  {j['mulai']:7.2f}-{j['selesai']:7.2f}  {j['siapa']:8} " + " ".join(k[0] for k in j["kata"]))

    # 5. periksa ulang tiap trek tokoh dengan Scribe
    ok = True
    if not o.tanpa_cek:
        for s in tokoh:
            dengar = [norm(w["text"]) for w in scribe(out / f"dialog-{s.lower()}.wav", key, o.bahasa)["words"] if w.get("type") == "word" and norm(w["text"])]
            harap = [norm(w[0]) for j in jam if j["siapa"] == s for w in j["kata"]]
            lain = [norm(w[0]) for j in jam if j["siapa"] != s for w in j["kata"]]
            m = difflib.SequenceMatcher(a=harap, b=dengar, autojunk=False); r = sum(b.size for b in m.get_matching_blocks()) / max(len(harap), 1)
            sisa = [w for w in dengar if w not in harap and w in lain]
            catat(f"cek {s}: {r * 100:.0f}% kata sendiri terdengar" + (f", kata tokoh lain ikut: {sisa}" if sisa else ", bersih"))
            if r < 0.9 or len(sisa) > 1: ok = False
    open(out / "laporan.txt", "w").write("\n".join(lap) + "\n")
    if not ok: sys.exit("GAGAL: trek tokoh tidak lengkap atau tercampur. Lihat laporan.txt.")
    print("SELESAI")


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/potong-kunci.py>>>
#!/usr/bin/env python3
"""potong-kunci.py: potong trek suara episode jadi trek kunci SATU klip (dipakai kirim.py --kunci).

  python3 potong-kunci.py suara/kunci-penuh.wav <mulai_detik> <frame> suara/kunci-b1.wav

<frame> harus 17k+5 (124, 141, 175, 192, 243, 328, 345 ...). Panjang trek = frame/24 detik tepat (diberi hening kalau
melewati ujung). <mulai_detik> = jam di trek episode tempat klip ini dimulai (ambil dari jam-induk.json, beri pegangan
±0,3 dtk sebelum kata pertama).
"""
import subprocess, sys

if len(sys.argv) != 5:
    sys.exit(__doc__)
src, mulai, n, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
if (n - 5) % 17:
    sys.exit(f"DITOLAK: {n} frame bukan 17k+5 (contoh: 124, 141, 175, 192, 243, 328, 345)")
d = n / 24
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{mulai:.3f}", "-t", f"{d:.4f}", "-i", src, "-af", f"apad=whole_dur={d:.4f}",
                "-ar", "48000", "-ac", "2", out], check=True)
print(f"JADI {out}  {n} frame = {d:.3f} dtk dari detik {mulai:.2f}")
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

<<<BERKAS alat/musik.py>>>
#!/usr/bin/env python3
"""musik.py: satu cue musik latar instrumental lewat ElevenLabs Music, lalu periksa per detik apakah ada bagian yang meredup.

  python3 alat/musik.py templat/musik-gaya.txt <detik> musik/babak-a.mp3

Dracin pendek: SATU cue per babak (aula → dapur/lumbung → upacara → canggung → twist → kail), disambung tanpa celah
saat rakit (rakit-dracin.py). Penonton protes kalau ada bagian sepi: "musik2 nya dulu euy, gk boleh sepi".
Cue yang meredup/hilang sebelum waktunya: buat ulang dengan menambah kalimat
"plays continuously at the same steady volume from the first second to the last, no fade out, no ending, no silence".
Berbayar: minta izin pemilik dulu. Kunci: ELEVENLABS_API_KEY atau ~/.elevenlabs_key (tidak pernah dicetak).
"""
import json, os, pathlib, subprocess, sys, urllib.error, urllib.request

if len(sys.argv) != 4:
    sys.exit(__doc__)
gaya, detik, keluar = pathlib.Path(sys.argv[1]).read_text().strip(), float(sys.argv[2]), pathlib.Path(sys.argv[3])
kunci = os.environ.get("ELEVENLABS_API_KEY") or pathlib.Path.home().joinpath(".elevenlabs_key").read_text().split()[0]
badan = {"prompt": gaya, "music_length_ms": int(detik * 1000), "model_id": "music_v1", "force_instrumental": True}
req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", data=json.dumps(badan).encode(),
                             headers={"xi-api-key": kunci, "Content-Type": "application/json"})
try:
    data = urllib.request.urlopen(req, timeout=600).read()
except urllib.error.HTTPError as e:
    sys.exit(f"GAGAL ElevenLabs Music {e.code}: {e.read().decode()[:600]}")
keluar.parent.mkdir(parents=True, exist_ok=True); keluar.write_bytes(data)
# periksa kekerasan per detik: detik yang >12 dB di bawah median = bagian sepi/meredup
r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(keluar), "-af", "aresample=48000,asetnsamples=n=48000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level",
                    "-f", "null", "-"], capture_output=True, text=True).stderr
rms = [float(x.split("=")[1]) for x in r.splitlines() if "RMS_level=" in x and "inf" not in x]
if rms:
    med = sorted(rms)[len(rms) // 2]
    sepi = [i for i, v in enumerate(rms) if v < med - 12]
    print(f"JADI {keluar} ({detik:.0f} dtk). Detik yang meredup: {sepi or 'tidak ada'}")
    if sepi and max(sepi) < len(rms) - 2:
        print("PERINGATAN: ada bagian sepi di tengah, dengarkan dulu atau buat ulang dengan kalimat 'no fade out ...'.")
else:
    print("JADI", keluar)
<<<AKHIR>>>

<<<BERKAS alat/rakit-dracin.py>>>
#!/usr/bin/env python3
"""rakit-dracin.py: rakit episode/trailer dracin dari klip multishot H3, disetir SATU berkas rakit/rakit.json.

  python3 alat/rakit-dracin.py rakit/rakit.json keluar.mp4

Yang dikerjakan (resep Ep1 「免费的粥」, Paket Komplit AI, Nov 2026):
 1. Titik potong tiap klip multishot DIDETEKSI dari klip mentah 24 fps (beda antarframe), bukan dari jam yang ditulis
    di prompt: hasil H3 meleset ±0,1–0,6 dtk dari tulisan.
 2. Tiap shot dipotong ke berkas sendiri (boleh dipercepat atau dibekukan di akhir), lalu disambung dengan concat
    demuxer (hemat RAM). Gambar diambil dari versi pasca 60 fps kalau ada ("video"), suara dari klip mentah
    (dialog yang dikunci saat render) + stem efek kalau ada ("efek").
 3. Satu pass akhir: musik per babak TANPA celah (diredam sidechain di bawah suara), stinger, VO narator, subtitle
    Indonesia, kartu EP, kartu nama ZH+ID, keterangan lokasi ZH+ID, hantaman judul, stiker, kartu akhir; lalu
    loudnorm −14 LUFS dua tahap.
 4. Menulis rakit/<nama>/timeline.json (jam mulai & durasi tiap shot) untuk memeriksa ulang setelah ganti klip.

Jam di bagian teks/musik/stinger/vo ditulis RELATIF terhadap shot: {"di": "S07", "dari": "akhir", "geser": -0.5}
artinya 0,5 dtk sebelum shot S07 berakhir. Jadi kalau satu shot dipendekkan, semuanya ikut bergeser.
Contoh lengkap: templat/rakit.json. Font: Ma Shan Zheng (Mandarin) + Lato Black (Latin), dari Google Fonts, taruh di
folder "font" (lihat §2).
Encoder: h264_nvenc kalau ada GPU NVIDIA, h264_videotoolbox di Mac, selain itu libx264.
"""
import json, pathlib, subprocess, sys
import numpy as np

if len(sys.argv) != 3:
    sys.exit(__doc__)
CFG = json.load(open(sys.argv[1])); OUT = pathlib.Path(sys.argv[2]).resolve()
K = OUT.parent / (OUT.stem + '-kerja'); K.mkdir(parents=True, exist_ok=True)
W, H = (int(x) for x in CFG['ukuran'].split('x')); FPS = CFG.get('fps', 60)
FONT = pathlib.Path(CFG.get('font', 'font')).resolve()
_e = subprocess.run(['ffmpeg', '-hide_banner', '-encoders'], capture_output=True, text=True).stdout
ENC = (['-c:v', 'h264_nvenc', '-preset', 'p5', '-rc', 'vbr', '-cq', '17', '-b:v', '0'] if 'h264_nvenc' in _e else
       ['-c:v', 'h264_videotoolbox', '-q:v', '75'] if 'h264_videotoolbox' in _e else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17'])


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit('GAGAL: ' + ' '.join(map(str, cmd))[:300] + '\n' + r.stderr[-1500:])
    return r


def dur(f):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)


def potongan(klip, ambang):
    """detik potongan di klip mentah 24 fps: beda rata-rata antarframe (58x104 abu-abu) > ambang."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(klip), '-vf', 'scale=58:104,format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True).stdout
    A = np.frombuffer(raw, np.uint8).reshape(-1, 104, 58).astype(float)
    d = np.abs(np.diff(A, axis=0)).mean((1, 2))
    return [round((i + 1) / 24, 4) for i, v in enumerate(d) if v > ambang]   # klip MENTAH selalu 24 fps


# ---------- 1-2. potong per shot, sambung ----------
cuts, segs, daftar, t = {}, [], [], 0.0
for s in CFG['shot']:
    mentah = pathlib.Path(s['klip']); D = dur(mentah); bag = s.get('bagian')
    if bag is None:
        a, b = s.get('awal', 0.0), s.get('akhir') or D
    else:
        if str(mentah) not in cuts:
            cuts[str(mentah)] = potongan(mentah, CFG.get('ambang_potong', 25)); print('potongan', mentah.name, cuts[str(mentah)])
        batas = [0.0] + cuts[str(mentah)] + [D]
        if len(batas) - 1 <= bag:
            sys.exit(f"{s['id']}: {mentah.name} cuma punya {len(batas) - 1} bagian (potongan terdeteksi {cuts[str(mentah)]}); "
                     f"periksa klipnya atau turunkan ambang_potong")
        a = batas[bag] + s.get('awal', 0.0); b = batas[bag] + s['akhir'] if s.get('akhir') else batas[bag + 1]
        if bag > 0: a += 1 / 24        # buang satu frame di batas potongan (RIFE membuat frame bayangan di situ)
        if bag < len(batas) - 2: b -= 1 / 24
    spd, beku = s.get('kecepatan', 1.0), s.get('beku', 0.0)
    tampil = (b - a) / spd + beku
    video = pathlib.Path(s.get('video') or mentah)
    efek = pathlib.Path(s['efek']) if s.get('efek') else None
    out = K / f"{s['id']}.mp4"
    vf = f"trim=start={a:.4f}:end={b:.4f},setpts=(PTS-STARTPTS)/{spd},scale={W}:{H}:flags=lanczos,fps={FPS}"
    if beku: vf += f",tpad=stop_mode=clone:stop_duration={beku}"
    at = f"atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS" + (f",atempo={spd}" if spd != 1 else '') + (f",apad=pad_dur={beku}" if beku else '')
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', video, '-i', mentah] + (['-i', efek] if efek else [])
    fc = f"[0:v]{vf}[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo,{at}[d]"
    fc += (f";[2:a]aformat=sample_rates=48000:channel_layouts=stereo,{at},volume={s.get('efek_db', -3)}dB[f];[d][f]amix=inputs=2:normalize=0:duration=first[a]"
           if efek else ";[d]anull[a]")
    run(cmd + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{tampil:.4f}', *ENC, '-pix_fmt', 'yuv420p',
               '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', out])
    real = dur(out)
    segs.append(dict(id=s['id'], klip=mentah.name, mulai=round(t, 3), durasi=round(real, 3), sumber=[round(a, 3), round(b, 3)]))
    daftar.append(f"file '{out}'"); t += real
    print(f"{s['id']} {mentah.name} {a:.2f}-{b:.2f} x{spd} beku {beku} -> {real:.2f} dtk (mulai {segs[-1]['mulai']})")
for k in CFG.get('kartu_hitam', []):   # kartu hitam di akhir (mis. 未完待续)
    out = K / f"{k['id']}.mp4"
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"color=c=black:s={W}x{H}:r={FPS}:d={k['durasi']}", '-f', 'lavfi', '-i',
         'anullsrc=r=48000:cl=stereo', '-t', str(k['durasi']), *ENC, '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', out])
    segs.append(dict(id=k['id'], klip='kartu', mulai=round(t, 3), durasi=k['durasi'])); daftar.append(f"file '{out}'"); t += k['durasi']
TOTAL = t
(K / 'daftar.txt').write_text('\n'.join(daftar) + '\n'); (K / 'timeline.json').write_text(json.dumps(segs, indent=1, ensure_ascii=False))
run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', K / 'daftar.txt', '-c', 'copy', K / 'sambung.mkv'])
S = {s['id']: s for s in segs}
print('total %.2f dtk' % TOTAL)


def jam(x):
    """{"di": "S07", "dari": "mulai"|"akhir", "geser": dtk} atau angka (detik absolut) -> detik timeline."""
    if isinstance(x, (int, float)): return float(x)
    if x == 'total': return TOTAL
    s = S[x['di']]; return s['mulai'] + (s['durasi'] if x.get('dari') == 'akhir' else 0) + x.get('geser', 0.0)


# ---------- 3a. teks (ASS) ----------
def ts(x):
    x = max(0.0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'


s = W / 928   # semua ukuran di bawah dirancang untuk lebar 928, diskalakan ke ukuran keluaran
ZH, ID = 'Ma Shan Zheng', 'Lato Black'
G = {'Sub': (ID, 50, '&H00E6F4FA', -1, 0, 2, 250), 'VO': (ID, 46, '&H00C8E8F4', -1, -1, 2, 250),
     'NamaZH': (ZH, 88, '&H0041A4D9', 0, 0, 7, 880), 'NamaID': (ID, 42, '&H00E6F4FA', -1, 0, 7, 985),
     'Judul': (ZH, 80, '&H0041A4D9', 0, 0, 8, 262), 'Ep': (ID, 132, '&H0041A4D9', -1, 0, 8, 96),
     'Hantam': (ZH, 150, '&H0041A4D9', 0, 0, 5, 0), 'Lokasi': (ZH, 70, '&H00E6F4FA', 0, 0, 9, 120),
     'Stiker': (ZH, 96, '&H0000E6FF', 0, 0, 8, 330), 'Akhir': (ZH, 110, '&H0041A4D9', 0, 0, 5, 0),
     'Terjemah': (ID, 40, '&H00E6F4FA', -1, 0, 5, 0)}
ass = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 0', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, '
       'ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding']
for nm, (f, sz, c, bold, it, al, mv) in G.items():
    ass.append(f'Style: {nm},{f},{round(sz * s)},{c},&H000000FF,&H00101418,&H96000000,{bold},{it},0,0,100,100,2,0,1,'
               f'{round(4 * s)},{round(2 * s)},{al},{round(60 * s)},{round(60 * s)},{round(mv * s)},1')
ass += ['', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
# letak terjemahan Indonesia di bawah tiap tulisan Mandarin (x,y dalam satuan lebar 928)
DI_BAWAH = {'Judul': (464, 372), 'Hantam': (464, 960), 'Lokasi': (888, 210), 'Stiker': (464, 448), 'Akhir': (464, 960), 'NamaZH': None}
UK_TERJEMAH = {'Judul': 40, 'Hantam': 56, 'Lokasi': 34, 'Stiker': 46, 'Akhir': 48}
for e in CFG.get('teks', []):
    a, b = jam(e['mulai']), jam(e['selesai']); g = e['gaya']; fad = e.get('fade', '150,200')
    lay = {'Sub': 0, 'VO': 0, 'NamaZH': 1, 'NamaID': 1}.get(g, 3)
    ass.append(f"Dialogue: {lay},{ts(a)},{ts(b)},{g},,0,0,0,,{{\\fad({fad})}}{e['teks']}")
    if g == 'NamaZH' and e.get('terjemah'):
        ass.append(f"Dialogue: 1,{ts(a + 0.1)},{ts(b)},NamaID,,0,0,0,,{{\\fad({fad})}}{e['terjemah']}")
    elif e.get('terjemah') and DI_BAWAH.get(g):
        x, y = DI_BAWAH[g]; an = 9 if g == 'Lokasi' else (8 if g in ('Stiker', 'Judul') else 5)
        ass.append(f"Dialogue: {lay},{ts(a + 0.05)},{ts(b)},Terjemah,,0,0,0,,{{\\an{an}\\pos({round(x * s)},{round(y * s)})"
                   f"\\fs{round(UK_TERJEMAH[g] * s)}\\fad({fad})}}{e['terjemah']}")
(K / 'teks.ass').write_text('\n'.join(ass) + '\n')

# ---------- 3b. suara: dialog klip + VO + musik (sidechain) + stinger ----------
ins, fil, n = ['-i', K / 'sambung.mkv'], [], 1


def tambah(path, at, db, potong=None, dari=0.0, fade_in=0.0, fade_out=0.0):
    global n
    ins.extend(['-i', path]); i = n; n += 1
    ch = f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim={dari}' + (f':{dari + potong}' if potong else '') + ',asetpts=PTS-STARTPTS'
    if fade_in: ch += f',afade=t=in:d={fade_in}'
    if fade_out and potong: ch += f',afade=t=out:st={max(0, potong - fade_out):.3f}:d={fade_out}'
    fil.append(ch + f',volume={db}dB,adelay={int(max(0, at) * 1000)}:all=1[a{i}]'); return f'[a{i}]'


mus = [tambah(m['berkas'], jam(m['mulai']), m.get('db', -13), potong=jam(m['selesai']) - jam(m['mulai']), dari=m.get('dari', 0.0),
              fade_in=m.get('fade_in', 0.0), fade_out=m.get('fade_out', 0.4)) for m in CFG.get('musik', [])]
st = [tambah(x['berkas'], jam(x['di']) - x.get('serang', 0.0), x.get('db', -6), potong=x.get('potong'), fade_out=x.get('fade_out', 0.0))
      for x in CFG.get('stinger', [])]
vo = [tambah(v['berkas'], jam(v['di']), v.get('db', 0), potong=v['potong'], dari=v.get('dari', 0.0), fade_out=0.1) for v in CFG.get('vo', [])]
fil.append('[0:a]aformat=sample_rates=48000:channel_layouts=stereo[dlg]')
suara = '[dlg]' + ''.join(vo)
fil.append(f'{suara}amix=inputs={1 + len(vo)}:normalize=0,asplit=2[suara][kunci]')
if mus:
    fil.append(''.join(mus) + f'amix=inputs={len(mus)}:normalize=0[mus]')
    fil.append('[mus][kunci]sidechaincompress=threshold=0.05:ratio=3:attack=30:release=400[musd]')
else:
    fil.append('[kunci]anullsink'); fil.append('anullsrc=r=48000:cl=stereo[musd]')
fil.append(f"[suara][musd]{''.join(st)}amix=inputs={2 + len(st)}:normalize=0:duration=first,alimiter=limit=0.89[aout]")
vf = f"ass={K / 'teks.ass'}:fontsdir={FONT},format=yuv420p".replace(' ', r'\ ')
mentah = K / 'mentah.mp4'
run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fil) + f';[0:v]{vf}[vout]', '-map', '[vout]', '-map', '[aout]',
     '-t', f'{TOTAL:.3f}', *ENC, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', mentah])
# loudnorm dua tahap, linear (tidak mengubah dinamika)
mm = run(['ffmpeg', '-nostdin', '-hide_banner', '-i', mentah, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-']).stderr
j = json.loads(mm[mm.rindex('{'):mm.rindex('}') + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', mentah, '-c:v', 'copy', '-af', ln, '-ar', '48000', '-c:a', 'aac', '-b:a', '192k',
     '-movflags', '+faststart', '-map_metadata', '-1', OUT])
print('JADI', OUT, 'total %.2f dtk' % TOTAL)
<<<AKHIR>>>

<<<BERKAS alat/finishing-dracin.py>>>
#!/usr/bin/env python3
"""finishing-dracin.py: finishing "pro" ala trailer/episode dracin, cukup ffmpeg di laptop (tanpa After Effects/Blender/Premiere).
Dipakai untuk trailer 汤勺侠 dan Ep1 「免费的粥」 (Paket Komplit AI, Nov 2026). Audio disalin apa adanya.

Lapisan:
  halation  : highlight diambil, diburamkan lebar (di 1/4 resolusi), diwarnai merah-oranye, screen 35%
  bloom     : glow kuat yang hanya menyala di sekitar benturan & kartu judul (kekuatan mengikuti waktu)
  kilat     : 3 frame terang di tiap benturan
  guncang   : getar kamera meluruh 0,45 dtk di tiap benturan (zoom tetap 3% supaya tepi tidak bolong)
  kilau     : pita emas menyapu kartu judul
  vignette + grain film halus
  python3 finishing-dracin.py masuk.mp4 keluar.mp4 [--benturan 49.55,52.33] [--judul 66.8,70.0] [--mulai S --durasi D]
  Episode tanpa jurus/kartu judul: --benturan none --judul none (halation + vignette + grain saja).
  Uji dulu 6 detik di sekitar benturan (--mulai/--durasi), baru render penuh.
"""
import argparse, pathlib, subprocess, sys
import numpy as np, cv2

p = argparse.ArgumentParser()
p.add_argument('masuk'); p.add_argument('keluar')
p.add_argument('--mulai', type=float, default=0.0); p.add_argument('--durasi', type=float, default=0.0)
p.add_argument('--benturan', default='none', help="detik benturan (kilat, bloom, guncang), dipisah koma; 'none' = tanpa")
p.add_argument('--judul', default='none', help="awal,akhir kartu judul untuk kilau emas + glow; 'none' = tanpa")
a = p.parse_args()
IMPACT = [] if a.benturan == 'none' else [float(x) for x in a.benturan.split(',')]
JUDUL = None if a.judul == 'none' else tuple(float(x) for x in a.judul.split(','))
T0 = a.mulai   # waktu asli = t + T0 (filter melihat t lokal sesudah -ss)

# --- pita kilau emas untuk kartu judul (RGBA, 1/4 resolusi, 60 fps) ---
kerja = pathlib.Path(a.keluar).with_suffix('').as_posix() + '-kilau'
pathlib.Path(kerja).mkdir(exist_ok=True)
w, h, n = 464, 832, int(1.4 * 60)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
for i in range(n):
    pos = -0.3 * w + (1.6 * w) * i / (n - 1)
    d = (xx + (yy - h * 0.45) * 0.55) - pos          # pita miring
    band = np.exp(-(d / 38.0) ** 2)
    alpha = (band * 0.55 * 255).clip(0, 255).astype(np.uint8)
    img = np.dstack([np.full_like(alpha, 110), np.full_like(alpha, 205), np.full_like(alpha, 255), alpha])  # BGRA emas
    cv2.imwrite(f'{kerja}/{i:04d}.png', img)

def L(t):  # detik asli -> detik lokal filter
    return t - T0

def bloom_k():
    parts = []
    for t in IMPACT:
        s = L(t)
        parts.append(f"if(between(T,{s-0.10:.3f},{s+0.03:.3f}),1.0*(T-({s-0.10:.3f}))/0.13,0)")
        parts.append(f"if(between(T,{s+0.03:.3f},{s+1.20:.3f}),1.0*(1-(T-({s+0.03:.3f}))/1.17),0)")
    if JUDUL:
        j0, j1 = L(JUDUL[0]), L(JUDUL[1])
        parts.append(f"if(between(T,{j0:.3f},{j1:.3f}),0.45*min(1,min((T-{j0:.3f})/0.4,({j1:.3f}-T)/0.3)),0)")
    return '(' + ('+'.join(parts) or '0') + ')'

def kilat_enable():
    return '+'.join(f"between(t,{L(t):.3f},{L(t)+3/60:.3f})" for t in IMPACT) or '0'

def guncang(sumbu, f):
    amp = '+'.join(f"if(between(t,{L(t):.3f},{L(t)+0.45:.3f}),26*(1-(t-{L(t):.3f})/0.45),0)" for t in IMPACT) or '0'
    return f"({amp})*sin(t*{f})"

W, H = 1856, 3328
k = bloom_k()
fc = (
    f"[0:v]format=gbrp,split=3[base][h1][h2];"
    # halation
    f"[h1]scale={W//4}:{H//4},curves=all='0/0 0.72/0 1/1',gblur=sigma=11,"
    f"colorchannelmixer=rr=1:gg=0.45:bb=0.18,scale={W}:{H}[hal];"
    f"[base][hal]blend=all_mode=screen:all_opacity=0.45[b1];"
    # bloom berwaktu
    f"[h2]scale={W//4}:{H//4},curves=all='0/0 0.5/0 1/1',gblur=sigma=36,scale={W}:{H}[glo];"
    f"[b1][glo]blend=all_expr='255-(255-A)*(255-B*{k})/255'[b2];"
    # kilat benturan
    f"[b2]format=yuv420p,eq=brightness=0.22:enable='{kilat_enable()}'[b3];"
    # guncang: zoom tetap 3% lalu potong bergeser
    f"[b3]scale={int(W*1.03)//2*2}:{int(H*1.03)//2*2},"
    f"crop={W}:{H}:x='(iw-{W})/2+{guncang('x',97)}':y='(ih-{H})/2+{guncang('y',83)}'[b4];"
    # kilau emas judul (kalau ada kartu judul)
    + (f"[1:v]scale={W}:{H},format=rgba,setpts=PTS-STARTPTS+{max(L(JUDUL[0])+0.3,0):.3f}/TB[kil];"
       f"[b4][kil]overlay=eof_action=pass:enable='between(t,{L(JUDUL[0]):.3f},{L(JUDUL[1]):.3f})'[b5];" if JUDUL else "[b4]null[b5];") +
    # vignette + grain
    f"[b5]vignette=angle=PI/4.2,noise=alls=7:allf=t,format=yuv420p[v]"
)
# encoder: HEVC NVENC kalau ada GPU NVIDIA, VideoToolbox di Mac, selain itu x265 (lambat)
_e = subprocess.run(['ffmpeg', '-hide_banner', '-encoders'], capture_output=True, text=True).stdout
ENC = (['-c:v', 'hevc_nvenc', '-preset', 'p5', '-rc', 'vbr', '-cq', '20', '-b:v', '0'] if 'hevc_nvenc' in _e else
       ['-c:v', 'hevc_videotoolbox', '-q:v', '70'] if 'hevc_videotoolbox' in _e else
       ['-c:v', 'libx265', '-preset', 'medium', '-crf', '18']) + ['-tag:v', 'hvc1']
cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y']
if a.mulai: cmd += ['-ss', str(a.mulai)]
if a.durasi: cmd += ['-t', str(a.durasi)]
cmd += ['-i', a.masuk] + (['-framerate', '60', '-i', f'{kerja}/%04d.png'] if JUDUL else []) + ['-filter_complex', fc, '-map', '[v]', '-map', '0:a?',
        *ENC,
        '-c:a', 'copy', '-movflags', '+faststart', a.keluar]
r = subprocess.run(cmd)
sys.exit(r.returncode)
<<<AKHIR>>>

<<<BERKAS templat/storyboard.md>>>
# Storyboard episode: isi SEBELUM gambar/suara/GPU (contoh nyata: Ep1 「免费的粥」, 65 dtk, 19 shot)

## 1. Naskah satu menit (beat)
| # | detik | beat | isi |
|---|---|---|---|
| 1 | 0–4,5 | kail 3 dtk + VO | shot LEBAR aula, pejabat berjalan ke singgasana; VO narator: 「千岛之国……皇上，又有了新主意。」 + taiko/gong |
| 2 | 4,5–16 | ide gila | Kaisar mengumumkan; ajudan ragu; reaksi tanpa dialog (pejabat saling lirik) |
| 3 | 16–24 | skema | saudagar licik; Kaisar menamai programnya → HANTAMAN judul 「免费的粥」 (tahan ±1,2–1,5 dtk) |
| 4 | 24–42 | pelaksanaan (komedi) | dapur, lumbung, upacara; shot sisipan tanpa dialog, efek ritme pendek |
| 5 | 42–49 | runtuh kecil | kucing menolak bubur; pejabat membeku (jangkrik) |
| 6 | 49–60 | belokan gelap | hening 0,5 dtk → utusan melapor → CLOSE-UP PERTAMA Kaisar: 「那就……别让消息传出去。」 |
| 7 | 60–65 | kail episode berikutnya | tokoh baru dari belakang + VO; kartu 「未完待续」 / Bersambung |
Aturan: jangan seluruhnya dialog; ada VO di awal; ada shot tanpa bicara; close-up pertama DISIMPAN untuk belokan gelap.

## 2. 场景站位 per ruangan (tata ruang, posisi, sumbu)
- Aula: singgasana di UTARA, pintu di SELATAN, kamera SELALU di sisi TIMUR.
  Kaisar selalu menghadap KIRI frame; pejabat selalu menghadap KANAN frame. Tidak ada tokoh yang menatap kamera.
- Kalau singgasana terlihat di latar, Kaisar HARUS duduk di sana (singgasana kosong di belakang pejabat = salah).
- Shot tunggal pejabat diambil dari arah singgasana → latarnya pilar barat + pintu.
- Lawan bicara harus jelas: utusan melapor DI DALAM aula (bukan di tangga luar yang tidak ada Kaisarnya).

## 3. Daftar shot
| shot | klip render | ukuran/lensa | siapa, menghadap ke mana | dialog (detik di klip) | aksi | durasi |
|---|---|---|---|---|---|---|
| S01 | g01 | lebar 24mm | pejabat dari belakang, ke utara | tanpa dialog (VO) | berjalan | 4,5 |
| S02 | s01 | MCU 85mm | Kaisar, kiri frame | 0,3–3,6 | mengangkat tangan | 4,2 |
| ... | | | | | | |
Durasi shot = ucapan terukur + aksi. Jangan shot 5 dtk yang dialognya 2 dtk lalu sisanya mengangguk.
Satu klip render multishot = 2–3 shot di SATU lokasi (≤226 frame = 9,4 dtk).
<<<AKHIR>>>

<<<BERKAS templat/dialog-zh.json>>>
{
 "_catatan": "SATU take untuk semua kalimat episode (tokoh + narator). Tag subteks pendek bahasa Inggris di depan tiap kalimat. Satu voice_id per tokoh, tetap selamanya. Pilih suara dari Voice Library ElevenLabs (bahasa Mandarin) atau Voice Design; jangan suara orang/karakter nyata. Hapus baris _catatan ini sebelum dikirim.",
 "model_id": "eleven_v4",
 "language_code": "zh",
 "seed": 22,
 "settings": {"stability": 0.0},
 "inputs": [
  {"voice_id": "<suara narator>", "text": "[low, slow, grave, mysterious] 千岛之国……皇上，又有了新主意。"},
  {"voice_id": "<suara kaisar>", "text": "[booming, delighted, proud] 朕要……全国百姓，天天喝粥！"},
  {"voice_id": "<suara ajudan>", "text": "[hesitant, polite, a little nervous] 陛下……钱从哪里来？"},
  {"voice_id": "<suara saudagar>", "text": "[quiet, smooth, sly] 先把百姓的米……收进粮仓。"},
  {"voice_id": "<suara kaisar>", "text": "[laughing, delighted] 好！就叫……免费的粥！"}
 ]
}
<<<AKHIR>>>

<<<BERKAS templat/gambar-plat.txt>>>
Buat SATU SET foto plat lokasi kosong (tanpa orang) dalam satu sesi, supaya ruangannya sama di semua foto.
Ruang: aula singgasana istana dinasti Tiongkok kuno: lantai batu mengilap, dua baris pilar merah di timur dan barat, spanduk merah-putih
bergambar elang, singgasana emas di UJUNG UTARA di atas tiga anak tangga, pintu besar di SELATAN.
Sumbu kamera: kamera SELALU di sisi TIMUR aula (satu sumbu per ruangan). Buat sudut-sudut ini, vertikal 9:16, foto sinematik nyata,
warna film alami, bukan ilustrasi:
1. plat-lebar.png: lebar dari dekat pintu selatan ke arah singgasana (shot pembuka).
2. plat-singgasana.png: medium dari sisi timur ke singgasana (latar orang yang DUDUK di singgasana).
3. plat-pejabat.png: dari arah singgasana ke barat-selatan: pilar barat + pintu (latar pejabat; singgasana TIDAK terlihat).
4. plat-pintu.png: ambang pintu selatan dari dalam (latar utusan yang berlutut).
Tanpa orang, tanpa tulisan, tanpa logo, tanpa watermark.
<<<AKHIR>>>

<<<BERKAS templat/gambar-tokoh.txt>>>
Lembar tokoh (satu sesi gambar per tokoh): foto nyata, vertikal, latar abu polos.
Tokoh: <nama>, <umur> tahun, wajah Indonesia (Southeast Asian face, low flat nose bridge, dark almond eyes, warm sawo matang skin),
<bentuk badan>, <rambut>, memakai <busana dinasti Tiongkok kuno: warna, bordir, mahkota/topi, benda yang selalu dipegang>.
Buat: 1) wajah dekat lurus, 2) wajah tiga perempat, 3) badan penuh dari depan. Wajah fiksi, bukan orang nyata, tidak mirip artis.
Tokoh di adegan yang sama harus BEDA jelas (umur, badan, warna baju) supaya H3 tidak membuat "kembar".
<<<AKHIR>>>

<<<BERKAS templat/prompt-multishot-dracin.txt>>>
r34l1sm

subject_definitions:
<Picture 1> is the location of [Shot 1], <Picture 2> is the location of [Shot 2].
<Subject 1> is the west row of red pillars and a hanging red and white eagle banner seen from a low angle in <Picture 1>, softly out of focus. The throne is off screen.
<Subject 2> is the carved golden throne seen from its side in <Picture 2>, its armrest carved as a dragon head close to the camera, the red pillars and the hall behind.
<Subject 3> is the elderly Indonesian merchant tycoon with warm tan brown skin of <Picture 4>, about 72 years old, heavyset with a solid round belly, a broad round heavy-cheeked face and thick black-and-grey hair combed straight back, wearing exactly the outfit of <Picture 3>: an expensive deep green and gold brocade silk Chinese merchant robe, several jade rings, and a large golden ring holding dozens of small golden keys.
<Subject 4> is the elderly Indonesian emperor with brown skin of <Picture 6>, about 73 years old, stocky and heavy with a round belly, a broad round face with soft full cheeks, white-grey hair, wearing exactly the outfit of <Picture 5>: a white and red Chinese imperial hanfu robe with a large golden eagle embroidered on the chest and the golden Chinese emperor's crown with strings of hanging beads. The fat fluffy orange cat of <Picture 5> sits on his lap.

summary:
[reference generation] Two shots from a Chinese period wuxia costume drama in the throne hall: <Subject 3> steps forward with his ring of golden keys and slyly suggests putting the people's rice into the granaries first, then <Subject 4> on his throne bursts out laughing and names the programme Free Porridge.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the pillars and the banner of <Picture 1>, softly out of focus.
<Subject 2> (appears in [Shot 2]): fully_preserved - the golden throne, the dragon-head armrest near the camera and the hall of <Picture 2>.
<Subject 3> (appears in [Shot 1]): fully_preserved - his identity and his Indonesian heavy round face from <Picture 4>; the green and gold robe, the jade rings and the golden ring of keys from <Picture 3>.
<Subject 4> (appears in [Shot 2]): fully_preserved - his identity and his Indonesian round jolly face from <Picture 6>; the imperial robe, the golden beaded crown and the orange cat from <Picture 5>.

detailed_description:
Live-action Chinese period wuxia costume drama, vertical 9:16, natural film colours, dry matte skin with real pores and ordinary colours, real daylight from the hall windows.
[Shot 1] (0.00 to 3.90 seconds) Low-angle medium close-up, 85mm lens, static camera, looking exactly like <Picture 1>, the pillars softly out of focus behind him. <Subject 3> is seen from his head down to his chest in three-quarter view, his body and his face turned toward the right side of the frame, up toward the throne off screen. From 0.0 to 0.7 seconds he takes half a step forward and lifts the golden ring of keys up to his chest so the keys jingle. At 0.7 seconds <Subject 3> (S1), an old man with a quiet, smooth, sly voice, says slowly in Mandarin Chinese: <d>[Chinese] 先把百姓的米……收进粮仓。</d> While he speaks he holds the keys up and gives a thin sly smile. After the line his lips close into the same thin smile.
[Shot 2] At 00:03.900 the camera cuts to a medium shot from the side of the throne, 35mm lens, static camera, looking exactly like <Picture 2>, the carved dragon-head armrest in the near foreground. <Subject 4> sits on the throne seen from his crown down to his waist, in three-quarter view, his body and his face turned toward the left side of the frame, toward his officials. The orange cat stays on his lap and the crown stays on his head. From 3.9 to 4.6 seconds he bursts into a big happy laugh, his belly shaking. At 4.6 seconds <Subject 4> (S2), an old man with a laughing, delighted voice, says in Mandarin Chinese: <d>[Chinese] 好！就叫……免费的粥！</d> On the last words he thrusts his right index finger forward toward the left side of the frame. After the line his lips close into a wide proud grin and he holds the pointing pose until the last frame.

overall_soundscape:
A vast throne hall: the bright jingle of the small golden keys, his quiet smooth voice, then a hearty laugh echoing off the high ceiling, the clicking of the beads of the crown, the delighted voice of the old emperor.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/musik-gaya.txt>>>
Chinese period costume drama comedy underscore for a vertical short drama, guzheng and erhu melody over light pizzicato strings,
small wooden percussion and a soft taiko pulse, playful and slightly mischievous, medium tempo around 100 BPM, bright imperial palace mood.
Instrumental only. It plays continuously at the same steady volume from the first second to the last, no fade out, no ending, no silence.
<<<AKHIR>>>

<<<BERKAS templat/rakit.json>>>
{
 "_catatan": "Contoh nyata = Ep1 「免费的粥」 (65 dtk, 19 shot dari 11 klip). Ganti nama berkas, jam, dan teks dengan punyamu. 'bagian' = urutan shot di dalam klip multishot (0,1,2), null = klip satu shot. 'video' = versi pasca 60 fps (kalau sudah ada), 'klip' = mentah 24 fps (sumber dialog + deteksi potongan). Semua jam teks/musik/stinger/VO relatif ke shot: {di, dari: mulai|akhir, geser}.",
 "ukuran": "1152x2048",
 "fps": 60,
 "font": "font",
 "ambang_potong": 25,
 "shot": [
  {"id": "S01", "klip": "mentah/g01-lebar.mp4", "video": "pasca/g01-lebar.mp4", "efek": "efek/g01-lebar.wav"},
  {"id": "S02", "klip": "mentah/s01-kaisar.mp4", "video": "pasca/s01-kaisar.mp4", "akhir": 4.2},
  {"id": "S03", "klip": "mentah/g02-ajudan.mp4", "video": "pasca/g02-ajudan.mp4", "bagian": 0},
  {"id": "S04", "klip": "mentah/g02-ajudan.mp4", "video": "pasca/g02-ajudan.mp4", "bagian": 1},
  {"id": "S05", "klip": "mentah/g02-ajudan.mp4", "video": "pasca/g02-ajudan.mp4", "bagian": 2, "kecepatan": 1.5},
  {"id": "S06", "klip": "mentah/g03-saudagar-kaisar.mp4", "video": "pasca/g03-saudagar-kaisar.mp4", "bagian": 0},
  {"id": "S07", "klip": "mentah/g03-saudagar-kaisar.mp4", "video": "pasca/g03-saudagar-kaisar.mp4", "bagian": 1, "beku": 0.5},
  {"id": "S08", "klip": "mentah/g04-dapur.mp4", "video": "pasca/g04-dapur.mp4", "bagian": 0},
  {"id": "S09", "klip": "mentah/g04-dapur.mp4", "video": "pasca/g04-dapur.mp4", "bagian": 1, "kecepatan": 1.25}
 ],
 "kartu_hitam": [{"id": "S20", "durasi": 1.4}],
 "teks": [
  {"gaya": "Ep", "teks": "EP01", "mulai": 0.15, "selesai": 3.6},
  {"gaya": "Judul", "teks": "第一集 · 免费的粥", "terjemah": "Bubur Gratis", "mulai": 0.25, "selesai": 3.6},
  {"gaya": "VO", "teks": "Negeri seribu pulau…\\NKaisar punya ide baru lagi.", "mulai": 0.15, "selesai": 4.55},
  {"gaya": "Sub", "teks": "Aku mau seluruh rakyat…\\Nmakan bubur setiap hari!", "mulai": {"di": "S02", "geser": 0.3}, "selesai": {"di": "S02", "geser": 3.6}},
  {"gaya": "NamaZH", "teks": "皇帝 · 隆德", "terjemah": "Kaisar Long De", "mulai": {"di": "S02", "geser": 0.2}, "selesai": {"di": "S02", "geser": 2.4}},
  {"gaya": "Hantam", "teks": "免费的粥", "terjemah": "BUBUR GRATIS", "fade": "0,80", "mulai": {"di": "S07", "dari": "akhir", "geser": -1.3}, "selesai": {"di": "S07", "dari": "akhir", "geser": 0.05}},
  {"gaya": "Lokasi", "teks": "御膳房", "terjemah": "Dapur Istana", "mulai": {"di": "S08", "geser": 0.1}, "selesai": {"di": "S08", "geser": 2.0}},
  {"gaya": "Stiker", "teks": "猫：不吃", "terjemah": "Kucing: ogah!", "fade": "0,60", "mulai": {"di": "S09", "dari": "akhir", "geser": -0.6}, "selesai": {"di": "S09", "dari": "akhir"}},
  {"gaya": "Akhir", "teks": "未完待续", "terjemah": "Bersambung", "fade": "250,0", "mulai": {"di": "S20", "geser": 0.1}, "selesai": "total"}
 ],
 "musik": [
  {"berkas": "musik/babak-a.mp3", "mulai": 0.0, "selesai": {"di": "S05", "dari": "akhir", "geser": 0.4}, "db": -13, "fade_out": 0.6},
  {"berkas": "musik/babak-b.mp3", "mulai": {"di": "S06"}, "selesai": "total", "db": -13, "fade_out": 0.6}
 ],
 "stinger": [
  {"berkas": "sfx/taiko.mp3", "di": 0.0, "db": -4, "potong": 2.1},
  {"berkas": "sfx/gong.mp3", "di": 0.0, "db": -6, "potong": 4.0, "fade_out": 1.5},
  {"berkas": "sfx/boing.mp3", "di": {"di": "S05", "geser": 0.97}, "serang": 0.14, "db": 0, "potong": 0.93},
  {"berkas": "sfx/taiko.mp3", "di": {"di": "S07", "dari": "akhir", "geser": -1.3}, "db": -3, "potong": 2.1},
  {"berkas": "sfx/whoosh.mp3", "di": {"di": "S08"}, "serang": 0.21, "db": -2, "potong": 1.3, "fade_out": 0.3},
  {"berkas": "sfx/siulan-turun.mp3", "di": {"di": "S08", "geser": 0.55}, "serang": 0.15, "db": -4, "potong": 1.3}
 ],
 "vo": [
  {"berkas": "suara/vo.mp3", "dari": 0.30, "potong": 4.6, "di": 0.15}
 ]
}
<<<AKHIR>>>

