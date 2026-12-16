> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI CEPAT (mesin pi-H3 2 langkah).** Paket ini punya versi KUALITAS untuk resep yang sama di folder `kualitas-prism/`
> (mesin PRISM 8 langkah, lebih lambat). SEBELUM menyewa pod, beri tahu pemilik versi
> mana yang sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi kualitas: berhenti, minta
> ia memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# DRAMA AI: paket satu berkas (Paket Komplit AI, v1.1, November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop (Claude Code di terminal atau di aplikasi Claude Desktop Mac/Windows,
> pilih **Code**, bukan Chat; atau Codex, Antigravity, atau agen lain yang bisa membaca berkas dan menjalankan perintah
> terminal), masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin drama pendek AI pertamaku."**
> Selebihnya agen yang memandu. Kamu cukup menjawab pertanyaannya, memasukkan kunci akunmu sendiri, dan menilai hasilnya.

Contoh hasil resep ini: drama 71 detik **"Orderan Terakhir"** (dua mantan bertemu lagi di halte saat hujan): 9:16, 60 fps,
1152×2048, dialog ElevenLabs yang bibirnya sinkron, efek suara per lapisan, musik, grade per babak, judul, subtitle.

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu sedang membantu pemilik laptop ini membuat **drama pendek berdialog dua tokoh** (FTV/micro-drama vertikal) dengan
tokoh AI buatan mereka sendiri, memakai resep yang sudah dipakai produksi sungguhan oleh Paket Komplit AI:
cerita → naskah per kalimat → suara (ElevenLabs, satu take) → tokoh → **still patokan posisi** → render MiniMax H3
**multishot** di pod GPU (mesin **pi-H3 2 langkah**) → cek bibir → FaceRefine shot jauh → pasca 60 fps → rakit → musik →
finishing → subtitle.

**Versi 1.1 mengganti mesin render** dari graf lama 8 langkah ke pi-H3 2 langkah (UNET ref2va int8 + adapter pi-H3 + node
piFlow; susunan lain tetap: realism 0,5 tanpa MysticXXX, Molmo2, SigmaShift 12/3, euler, audio dikunci T8). Dengan mesin baru
baru SATU klip drama yang dirender dan diukur (klip R4 "Orderan Terakhir", seed dan bahan sama, §2). Temuan bibir, ukuran,
dan cek lain di bawah berasal dari graf lama kecuali disebut lain; episode penuh di pi-H3 belum diuji. Karena itu periksa
klip pertama dengan teliti (§9). FaceRefine (§10) juga pindah ke pi-H3 dan sudah diuji pada satu shot jauh.

Cara kerja dengan berkas ini:

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.** Aturan yang penting tersebar di banyak
   bagian (terutama §8 dan §15); yang terlewat baru ketahuan sesudah GPU dibayar.
2. **Bongkar lampiran.** Bagian terakhir berisi semua skrip dan templat di antara baris `<<<BERKAS jalur>>>` dan
   `<<<AKHIR>>>`. Tanyakan pemilik di folder mana proyeknya ditaruh (usul: `~/drama-ai`), lalu jalankan pembongkar §17.
3. **Kerjakan fase demi fase (§3–§14), berurutan.** Satu fase selesai dan dinilai pemilik, baru lanjut.
4. **Kunci dan kata sandi:** minta pemilik menyimpannya sendiri (`~/.elevenlabs_key` atau variabel lingkungan).
   Jangan pernah menampilkan, mencetak, mengulang, atau menulis isi kunci ke log atau ke berkas proyek.
5. **Yang berbayar selalu minta izin dulu**, dengan perkiraan biayanya: pod GPU, suara, efek suara, gambar. Pod yang
   sudah tidak dipakai: **hancurkan sendiri lewat `alat/vast.py hapus`** sesudah pemilik setuju (bukan cuma dimatikan; disk
   tetap ditagih), lalu pastikan `alat/vast.py daftar` kosong.
6. **Satu dulu, baru banyak.** Render satu klip, periksa, baru klip berikutnya. Skrip berhenti di galat pertama.
7. **Periksa hasil sendiri sebelum melapor**, dengan alat ukur (§9); jangan menilai bibir/suara dari tebakan.
   Kalau kamu tidak bisa mendengar audio, katakan begitu dan pakai ukuran; yang menilai rasa tetap pemilik.
8. **Patuhi §1** (aturan isi dan lisensi).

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
| ComfyUI-H3-FaceRefine | github.com/Carasibana/ComfyUI-H3-FaceRefine | lihat repo |
| face_yolov8m | huggingface.co/Bingsu/adetailer | lihat kartu model |
| DLSS5 (opsional) | github.com/Konohamaru04/ComfyUI-NVIDIA-DLSS-Frame-Interpolation | build komunitas, bukan rilis resmi NVIDIA |

**Musik:** pakai musik yang **boleh kamu pakai** (ElevenLabs Music, YouTube Audio Library, lagu berlisensi, atau lagu buatanmu).
Lagu terkenal dari YouTube hanya untuk latihan pribadi yang tidak diunggah; begitu diposting, kena klaim hak cipta.

**Isi yang tidak boleh dibuat** (Acceptable Use Policy H3 dan aturan platform): wajah, nama, atau suara orang nyata tanpa
izin tertulisnya; anak di bawah umur dalam bentuk apa pun; konten seksual; hoaks, fitnah, SARA; video AI yang disamarkan
sebagai rekaman asli. **Selalu beri label AI** saat posting. Tokoh di paket ini tokoh rekaan buatan pemilik.

## 2. Yang dibutuhkan

**Di laptop:** agen AI, Python 3.10+, ffmpeg, OpenSSH, curl. Opsional: Blender 4.x/5.x (denah §6; tanpa Blender tetap
bisa), Codex CLI (gambar), dan MediaPipe untuk cek bibir:
`python3 -m venv ~/.local/share/lipsync && ~/.local/share/lipsync/bin/pip install mediapipe opencv-python-headless numpy`
lalu unduh `https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task`
ke `~/.local/share/lipsync/model/`. Agen: periksa satu per satu dan bantu pasang yang belum ada.

**Akun** (perkiraan November 2026, cek halaman resminya):

| akun | untuk | perkiraan |
|---|---|---|
| satu langganan agen AI | menjalankan langkah-langkah ini | ±$20/bulan |
| Codex **atau** Nano Banana (Gemini) | tokoh, plat, still patokan | ikut langganan yang ada |
| ElevenLabs Starter (paket termurah) atau lebih | dialog eleven_v4 + Sound Effects v3 + Scribe | Starter $6/bulan, 30 rb kredit; dialog + efek satu episode ±30–50 rb kredit (sering bikin: naik ke Creator) |
| vast.ai | pod RTX 5090 32 GB, RAM ≥40 GB, disk ≥150 GB | ±$0,4–1,4/jam |

**Angka render H3 (mesin pi-H3 2 langkah, v1.1):** klip R4 "Orderan Terakhir" (576×1024, 158 frame, audio dikunci, seed dan
bahan sama): **29,0 detik GPU** di vast.ai RTX 5090 32 GB; graf lama 8 langkah di pod yang sama 71,0 detik. FaceRefine shot
jauh c02m (576×1024, 7,3 dtk, seed 3301): **28,8 detik GPU** di RTX 5090 32 GB (graf lama tidak bisa diukur ulang di pod itu).
Sumber: uji sesi pi-H3 Paket Komplit AI, 26 Nov 2026. Klip lain dan satu episode penuh belum dirender di pi-H3.

**Perkiraan GPU satu episode 60–70 detik dengan graf lama** (terukur di "Orderan Terakhir", sebelum v1.1): render ±10 shot ×
80–100 dtk (±15 menit), FaceRefine ±100 dtk per shot jauh, pasca ±20–40 menit → di bawah 1 jam GPU, plus pemasangan pod pertama
±20–40 menit. Sekadar pembanding; v1.1 tidak memakai graf itu, dan pasca tidak berubah.

## 3. Fase 1: Cerita dan naskah per kalimat

1. Minta pemilik satu premis dua tokoh dengan **kail** (contoh: ojek online menjemput penumpang yang ternyata mantannya).
2. Susun **beat**: pembuka (suasana) → pemicu → kail (saling mengenali) → penahan (hujan, mogok, antre) → basa-basi canggung
   → luka lama → pengakuan → lega → penutup bercanda yang menyambung ke awal. Tulis tabel beat dan periksa: **tiap jawaban
   harus menjawab sesuatu yang memang diucapkan.** (Terbukti: "aku ninggalin kamu bukan karena kamu nganggur" baru nyambung
   setelah tokoh lain bertanya "gara-gara aku nganggur, kan?".)
3. **Logika fisik = cerita.** Kalau tokoh datang naik motor, cuacanya kering dulu; hujan turun sesudah mereka berkumpul.
   (Terbukti: tokoh "datang saat hujan tapi tidak basah" langsung dianggap AI slop.) Tulis kondisi tiap tokoh per beat
   (kering/basah, pegang apa, duduk/berdiri).
4. Tiap kalimat: siapa → ke siapa → **subteks** (sedang merasa apa). Subteks jadi tag ElevenLabs di §4.
5. **Rencana kamera per kalimat** (tabel: jam, siapa bicara, kalimat, shot, kenapa). Aturannya:
   - **yang bicara selalu MCU atau lebih dekat; shot lebar TIDAK berdialog** ("kalau jauh jangan ngomong");
   - **satu penutur per shot**; **hening = reaksi tunggal** pendengar, bukan shot berdua (wajah kecil di shot berdua pecah);
   - aksi badan (menunduk, tersenyum, melirik) di **jeda**, tidak di tengah kalimat (bibir berhenti bergerak kalau ada aksi);
   - tidak ada yang menatap kamera;
   - dua tokoh yang **duduk bersebelahan** jangan diambil dari balik bahu (badan lawan bicara jadi digambar menghadap kamera);
     ambil tunggal dari depan, kepala menoleh ke satu sama lain.

## 4. Fase 2: Suara (dibuat DULU, sebelum GPU)

1. Pilih suara di ElevenLabs (Voice Library bahasa Indonesia / Voice Design). Satu `voice_id` per tokoh, tetap selamanya.
2. Isi `templat/dialog.json` → `suara/dialog.json`: **semua kalimat episode dalam SATU take**, tiap kalimat diberi tag
   subteks pendek bahasa Inggris (`[awkward, quiet, forcing a polite smile]`, `[cold, quick]`, `[hurt, voice breaking slightly]`).
   Tanpa tag, v4 membaca dengan nada ceria bawaannya ("lebay, gk kayak kaget ketemu mantan"). **Jangan** tag teriak/proyeksi.
   `audio_effects` jalan terbuka: `street`, distance 0,2, send 0,3. **Jangan** `background_noise_id`, **jangan** distance tinggi.
3. `python3 alat/suara.py suara/dialog.json suara/take.mp3` (satu take; minta izin dulu, berbayar).
4. **Potong per giliran di hening antar-kata** (bukan di batas segmen ElevenLabs, yang meleset sampai 1 dtk):
   `ELEVENLABS_API_KEY=… python3 alat/potong-dialog.py --take suara/take.mp3 --naskah suara/dialog.json --keluar suara/ \
     --tokoh <voice_id_A>=NADIA --tokoh <voice_id_B>=RAKA --jeda awal=9 --jeda 2=3 --jeda 4=3 --jeda akhir=7 --gain-db 9`
   `--jeda N=d` = hening sesudah giliran ke-N untuk aksi tanpa dialog (drone, motor datang, duduk, hujan turun).
   Alat ini menyelaraskan kata Scribe ke naskah, memotong di hening (diukur), membiarkan tawa/helaan napas ikut giliran
   sesudahnya, lalu memeriksa ulang tiap trek tokoh. **GAGAL = jangan dipakai**; perbaiki take-nya.
   Hasil: `suara/dialog-<tokoh>.wav`, `suara/jam-induk.json` (**jam tiap kata; semua jam di prompt diambil dari sini**).
5. Minta pemilik **mendengar** take-nya. Yang menilai rasa suara pemilik.

## 5. Fase 3: Efek suara dan audio episode

1. Daftar bunyi per beat: suasana terus-menerus (kota, hujan), mesin, kejadian (langkah, standar motor, bangku, helm).
2. Isi `templat/efek.json` → `suara/efek.json` (jam dari `jam-induk.json` + rencana aksi).
   **Hujan sudah hilang sebelum kalimat "udah reda".** Lapisan "hujan mulai" ditaruh di shot hujan tiba-tiba.
3. `python3 alat/efek.py buat suara/efek.json` (satu panggilan per lapisan, berbayar) →
   `python3 alat/efek.py rakit suara/efek.json suara/dialog-nadia.wav suara/dialog-raka.wav`
   Hasil: `kunci-<tokoh>.wav` (dialog tokoh itu + efek: dipakai shot tunggal tokoh itu), `kunci-efek.wav` (shot tanpa
   dialog), `kunci-penuh.wav` (multishot dua penutur), `audio-episode.wav`.

## 6. Fase 4: Tokoh, plat, dan STILL PATOKAN

1. **Tokoh**: `templat/gambar-tokoh.txt` per tokoh (satu sesi gambar per tokoh): wajah dekat, tiga perempat, badan, lembar.
   Tulis "Indonesian … Southeast Asian face … sawo matang skin"; tanpa itu model memberi wajah Eropa/India.
2. **Plat tempat** kosong dari beberapa sudut (satu sesi gambar supaya tempatnya sama): benda dan letaknya disebut satu per
   satu dan dipakai sama persis di semua prompt. Catat **apa di belakang tiap tokoh** (contoh: papan kuning hanya di
   belakang Nadia; di belakang Raka jaring + tiang). Close-up yang tidak menyebut latarnya mengarang latar sendiri.
3. **Still patokan per POSISI** (inti resep ini): satu foto dua tokoh di posisi yang dipakai lama (duduk bersebelahan
   "dekat tapi tidak nempel", berdiri berhadapan). Opsional tapi paling rapi: denah Blender dulu untuk jarak pasti
   `blender -b -P alat/denah.py -- acuan/tata-duduk.png duduk 0.78` (berdiri: `berdiri 0.9 30`), lalu Codex/Nano Banana
   mengubahnya jadi foto memakai `templat/gambar-still.txt` (acuan: tata + plat + tokoh). Tunjukkan ke pemilik dulu.
   **Blender opsional:** tanpa Blender alurnya tetap jalan: tulis posisi dan jarak dengan kata ("duduk bersebelahan, celah sejengkal,
   Nadia di kiri layar") dan buat satu still patokan langsung dari plat + foto tokoh. Blender gratis (GPL-3.0), unduh dari blender.org.
4. **Keyframe shot lain** (motor datang, drone, insert tangan) dibuat dengan cara yang sama bila perlu frame pertama yang
   pasti. **Periksa cuaca di keyframe** (model gambar suka menambah hujan walau ditulis sudah reda).
5. **Properti penting (motor, mobil, payung) dikunci lewat keyframe/plat itu sendiri.** Jangan menambah foto acuan properti yang
   diambil dari frame klip lain: foto yang memuat tokoh dan suasana lengkap bisa dipakai model sebagai frame pertama, mengalahkan
   Picture 1. Tulis jenis propertinya dengan jelas ("underbone motorbike with a step-through frame and an open gap between the seat and the handlebars") di semua prompt.
   (Terbukti: motor bebek berubah jadi motor sport di shot berikutnya karena hanya disebut "motorbike".)
6. **Tokoh di keyframe berdiri di sisi yang menuju tujuannya.** Kalau ia akan lari ke halte, ia berdiri di antara motor dan halte;
   kalau di sisi jauh, badannya menembus jok motor saat bergerak.
7. **Jalur gerak tokoh ke arah kamera tidak boleh dipotong benda dekat lensa** (tiang, tepi pintu, pagar, kusen). Cek keyframe/plat
   sebelum render: tarik garis dari posisi awal tokoh ke posisi akhirnya; kalau garis itu melewati benda di latar depan, model hanya
   bisa menembus atau menghapus benda itu. Kalimat prompt tidak menolong (terukur: "lewat di kanan tiang" malah membuat bingkai
   melompat dan motor pindah). Obatnya di gambar: buang bendanya dari keyframe, geser sudut plat supaya benda itu di tepi, atau ubah
   aksinya supaya tokoh berhenti sebelum garis benda itu. **Ganti platnya, bukan kalimat prompt-nya.**
   **Hasil render yang bersih bukan bukti platnya aman.** Terukur 26 Nov 2026 di uji sesi pi-H3 (klip R4 "Orderan Terakhir",
   seed dan bahan sama): graf lama 8 langkah diam-diam menghapus tiang halte depan sejak frame 0, sedangkan pi-H3 lebih patuh
   pada frame pertama, mempertahankan tiangnya, dan tokohnya menembus tiang itu di detik 2–3. Dengan pi-H3, benda di jalur
   gerak tokoh akan ditembus atau dihapus; periksa platnya sebelum render, bukan sesudah.

## 7. Fase 5: Sewa dan pasang pod GPU (lewat API vast.ai, pemilik tidak perlu membuka situsnya)

Pod disewa, disambungkan, dan dihancurkan oleh agen lewat `alat/vast.py` (API resmi vast.ai). Pemilik cukup sekali
membuat akun dan kunci API.

**A. Sekali saja: akun dan kunci API.** Pandu pemilik langkah demi langkah, satu langkah sekali:
1. Daftar di **https://cloud.vast.ai** (email atau akun Google).
2. Isi saldo: menu **Billing** → **Add Credit**, minimal $5 (kartu atau kripto). Satu drama ±1 menit makan ±$1–2.
3. Buat kunci API: klik ikon akun di kanan atas → **Keys** (atau buka https://cloud.vast.ai/manage-keys/) → tab
   **API Keys** → **+ New** → beri nama, mis. `agen-drama` → **Create** → salin kuncinya (hanya tampil sekali).
4. Pemilik menyimpan kunci itu SENDIRI di laptopnya, jangan ditempel ke obrolan. Mac/Linux, di terminal:
   `read -s K && echo "$K" > ~/.vast_api_key && chmod 600 ~/.vast_api_key` (tempel kuncinya, Enter; tidak tampil di layar).
   Windows: buka Notepad, tempel kuncinya saja, simpan sebagai `.vast_api_key` di folder pengguna (`C:\Users\<nama>\`).
   Kalau pemilik terlanjur menempel kunci di obrolan: sarankan menghapus kunci itu di vast.ai dan membuat yang baru.
5. Cek: `python3 alat/vast.py cek` → harus "KUNCI OK". Lalu daftarkan kunci SSH laptop: `python3 alat/vast.py kunci-ssh`
   (kalau belum ada kunci SSH: `ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519` dulu).

**B. Tiap kali butuh GPU:**
1. `python3 alat/vast.py cari` menampilkan 5 RTX 5090 yang internetnya kencang (≥1000 Mbps) dan biaya bandwidth-nya paling
   murah (bukan di Tiongkok karena Hugging Face diblokir di sana). vast.ai menagih unduhan per GB, dan tarifnya beda sampai 10x
   antar-host: unduhan model ±56 GB bisa ±$0,15 atau ±$2,2. Karena itu daftarnya diurutkan dari perkiraan total ($/jam × waktu
   kerja + biaya unduh/unggah), bukan dari $/jam saja. Pilih baris teratas. Kalau kosong: `cari --min-mbps 700`.
   **Minta izin pemilik dengan menyebut $/jam dan perkiraan totalnya.**
2. Sesudah pemilik bilang ya: `python3 alat/vast.py sewa --ya --maks <$/jam yang disetujui>` (kalau tawaran termurah
   keburu diambil orang, alat pindah ke berikutnya) → `python3 alat/vast.py tunggu <id_pod>`.
   "KREDIT HABIS" = saldo vast.ai nol; kartu yang tersambung saja tidak cukup, pemilik harus Add Credit dulu.
   Alat ini memakai template **ComfyUI resmi vast.ai** dengan image ComfyUI terbaru dan menulis `Host pod` ke `~/.ssh/config` (IP/port tidak ditulis
  Image yang diminta `vastai/comfy:v0.46.0-cuda-13.2-py312` (bukan image bawaan template, yang masih ComfyUI 0.11): terukur 26 Nov 2026, di image lama joget 345 frame dan komika 311 frame kehabisan VRAM, di image ini keduanya jalan.
   ke berkas proyek). Catat `id_pod` di catatan proyek.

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
4. `scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'`
   → tunggu `PASANG-SELESAI` (`ssh pod 'tail -n 20 /root/pasang.log'`). DLSS opsional: `DLSS=1`.
   Skrip ini memasang mesin pi-H3: UNET ref2va dan adapter pi-H3 (ukurannya dicek per byte) dan node ComfyUI-piFlow pada
   commit yang diuji. Ia juga mencetak versi ComfyUI (piFlow butuh 0.45.0 atau lebih baru) dan versi transformers/accelerate.
   Kalau log berakhir `PASANG-SELESAI-DENGAN-GAGAL`, baca baris `GAGAL` dan perbaiki dulu sebelum render. Baris
   "node resep yang terbaca" harus 12 dari 12. Pemasang ini juga memasang **FaceRefine** dan detektor wajah `face_yolov8m.pt`.
   Molmo2 dipasang lewat `requirements-molmo.txt` (transformers 4.57.1 + accelerate); terukur 26 Nov 2026 di pod vast baru: tanpa itu render pertama gagal `No module named accelerate`. Kalau render pertama galat `No module named accelerate` atau `... unexpected keyword cache`, lihat §15.
5. Terowongan: `ssh -N -L 8188:localhost:18188 pod`.

## 8. Fase 6: Prompt dan render (MULTISHOT)

**Resep render** (di `kirim.py` dan `graf-render.json`): pi-H3 2 langkah = UNET ref2va int8 + realism 0,5 **tanpa MysticXXX** +
adapter pi-H3, Molmo2, SigmaShift 12/3, pi-Flow Scheduler 2 langkah, euler, audio dikunci (T8 lock). `kirim.py` menolak sebelum
GPU dipakai kalau node piFlow, UNET ref2va, atau adapter pi-H3 belum ada di pod.
**Shot berdialog `--mp 0.6` (576×1024)**: di 1,5 MP bibir hampir diam (terukur di graf lama; di pi-H3 belum diuji ulang).
Shot lebar/drone tanpa dialog boleh `--mp 1.5`, batas aman pi-H3: di 2 MP adegan tangan memunculkan 3–4 tangan (uji pi-H3),
dan `kirim.py` menolak `--mp` di atas 1.5.

**Watak pi-H3** (uji sesi pi-H3, 26 Nov 2026): **kadang membingkai lebih dekat** (tokoh tampak lebih besar daripada yang ditulis
prompt; 3 dari 7 adegan yang diuji). Cek bingkai di render pertama sebelum merantai klip lain.

**Bangku/dialog panjang = satu render multishot ±13–14 dtk** (maks 345 frame = 14,4 dtk; lebih panjang dibagi dua klip
yang sambungannya di hening):
- Picture 1 = still patokan, Picture 2 = foto wajah tokoh A, Picture 3 = foto wajah tokoh B, `<Audio 1>` = `kunci-penuh`
  dipotong untuk klip itu: `python3 alat/potong-kunci.py suara/kunci-penuh.wav <mulai> <frame> suara/kunci-b1.wav`.
- Isi `templat/prompt-multishot.txt` per klip, **ditulis tangan** kalimat demi kalimat. Tiap shot:
  `[Shot N] At 00:0X.XXX the shot cuts to a medium close-up of …`, satu penutur, jam kata dari `jam-induk.json`
  dikurangi jam mulai klip, dan "her lips and jaw moving on every syllable". Baris pembuka "Lip-sync: every word …".
  Potongan jatuh ±0,1–0,3 dtk dari rencana.
- **Nol kata negatif di seluruh prompt, termasuk soal kamera** (no/not/never/without/nothing/nobody; aturan pemilik 27 Nov 2026: "no zoom" pasti zoom). Tulis keadaan positifnya. `kirim` menolak prompt yang memuatnya; dialog di `<d>…</d>` dikecualikan. Nol kata lampu, baris pertama `r34l1sm`, latar di belakang tiap tokoh disebut.

**Shot tanpa dialog** (drone, motor datang, hujan turun, insert): `templat/prompt-shot-jauh.txt`, Picture 1 = keyframe,
`kunci-efek` dipotong untuk klip itu.

```
python3 alat/kirim.py --prompt prompt/b1.txt --kunci suara/kunci-b1.wav \
  --ref acuan/still-duduk.png --ref tokoh/nadia-wajah.png --ref tokoh/raka-wajah.png --mp 0.6 --keluar mentah/b1.mp4
```
Hasil: `mentah/b1.mp4` + `mentah/b1.json`. Jalankan di latar dan tunggu `JADI`/`GAGAL`; satu klip dulu, cek (§9), baru lanjut.

## 9. Fase 7: Cek hasil (UKUR, jangan menebak)

1. **Potongan:** `ffmpeg -i mentah/b1.mp4 -vf "select='gt(scene,0.2)',showinfo" -an -f null - 2>&1 | grep -o 'pts_time:[0-9.]*'`
   lalu cocokkan dengan jam `[Shot N]`.
2. **Bibir:** `~/.local/share/lipsync/bin/python alat/cek-bibir.py mentah/c06.mp4 suara/dialog-nadia.wav <mulai_klip>`
   (untuk shot tunggal satu tokoh). Patokan: korelasi ≥0,4 dan bukaan saat hening jauh lebih kecil dari saat bicara.
   Grafiknya memperlihatkan bagian kalimat yang bibirnya diam.
3. **Frame:** lembar 2 fps, cek wajah sama dengan acuan, baju, latar per tokoh, tidak menatap kamera, cuaca, basah/kering.
   Cek juga **bingkai sesuai prompt** (pi-H3 kadang membingkai lebih dekat, §8), **dua tangan per orang**, dan **benda dekat
   lensa** (tiang, kusen, pagar) masih ada dan tidak ditembus tokoh (§6.7). Kalau ditembus: ganti plat/keyframe, bukan prompt.
4. Kalau agenmu punya akses model yang bisa **mendengar video** (mis. Gemini), minta ia menilai lip-sync per kalimat,
   gerak, dan keanehan gambar dengan jam. Tetap pemilik yang menonton terakhir.
5. Gagal → ganti **satu** hal (seed ATAU satu kalimat prompt), render ulang klip itu saja, simpan dengan nama baru.

## 10. Fase 8: FaceRefine (WAJIB untuk tiap shot jauh)

Shot yang wajahnya kecil (motor datang, lari, berdiri dari jauh) pecah karena wajah cuma 2–3 titik laten. FaceRefine melacak
wajah, merender ulang dalam ukuran besar, lalu menempel balik:
```
python3 alat/kirim-fr.py mentah/c02.json tokoh/raka-wajah.png prompt/fr-raka.txt --unduh mentah/c02-fr.mp4
```
(prompt dari `templat/fr-wajah.txt`). Dua tokoh = dua jalan berantai: jalan kedua `mentah/c10-fr.json` dengan wajah tokoh B.
**Denoise 0,40.** 0,55 terbukti membuat wajah pindah-pindah (graf lama). Wajah ±100 px hanya dirapikan sedikit; yang paling
tertolong wajah ±40 px.

**FaceRefine v1.1 memakai mesin pi-H3** (UNET ref2va + realism 0,5 + adapter pi-H3, pi-Flow Scheduler 2 langkah). pi-Flow tidak
punya input denoise; titik awal noise diatur lewat `max_raw_t`. Denoise 0,40 = `max_raw_t` 0,362 (sigma awal yang sama dengan
beta 8 langkah denoise 0,40). Terukur di uji sesi pi-H3 (RTX 5090 32 GB, 26 Nov 2026, shot jauh c02m, seed 3301): 28,8 detik
GPU, hasil setara FaceRefine graf lama (wajah jauh lebih jelas dari klip mentah, identitas tetap, close-up tidak bergeser).
**Belum diuji di pi-H3:** dua tokoh berantai (jalan kedua) dan denoise selain 0,40. `kirim-fr.py` menghitung `max_raw_t` untuk
denoise lain dengan rumus yang sama dan mencetak PERINGATAN; pakai 0,40 kecuali pemilik setuju menguji nilai lain.

## 11. Fase 9: Pasca (60 fps, lalu 2x)

`python3 alat/pasca.py mentah/b1.json pasca/b1.mp4` (FaceRefine: pakai `mentah/c02-fr.json`; tanpa DLSS: tambah `--tanpa-dlss`). RIFE 60 dulu di resolusi asli,
baru DLSS 2x, dipotong per 50+1 / 100 frame, dibaca langsung di pod. Kalau nanti ada shot yang diganti, **pasca ulang klip
itu saja**, lalu sisipkan.
**Pod sendiri dengan RAM ≥200 GB** (`vast.py sewa --ram 200`): DLSS jangan dipotong, pakai `pasca.py ... --dlss-potong 5000`.
Terukur 30 Nov 2026 (RTX 5090, RAM 257 GB, klip 861 frame 60 fps → 2x): dipotong per 100 = 225 dtk DLSS (9 job), satu job utuh
= 130 dtk (42% lebih cepat); puncak RAM pod ±100 GB. Pod dengan RAM di bawah ±128 GB (bawaan sewa ≥40 GB) tetap dipotong.

## 12. Fase 10: Rakit

Isi `templat/edl.json` → `rakit/edl.json`: `[mulai, selesai, klip, detik_sumber]` dengan jam **trek audio episode**.
Batas potongan di hening antar-kalimat (`jam-induk.json`); detik sumber = jam episode − jam mulai klip itu.
`python3 alat/rakit-episode.py rakit/edl.json suara/audio-episode-musik.wav rakit/episode.mp4`

## 13. Fase 11: Musik

- Instrumental di bawah dialog (±15–18 dB di bawah suara orang), vokal lagu (kalau ada) **baru masuk sesudah kalimat
  terakhir**, puncak lagu jatuh di shot penutup, fade 1,4 dtk di akhir.
- Kalau pakai versi instrumental + versi vokal dari lagu yang sama, pastikan satu master (selubung keras berkorelasi tinggi)
  dan geser waktunya sama persis sebelum crossfade; perpindahannya jadi mulus.
- Campur: `ffmpeg -i suara/audio-episode.wav -i musik.wav -filter_complex "[0][1]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95" suara/audio-episode-musik.wav`
  (atur volume musik per bagian dengan `volume='...':eval=frame`).

## 14. Fase 12: Finishing dan subtitle

1. `python3 alat/finishing.py rakit/episode.mp4 final/episode-fin.mp4 --babak 15.2,52.6 --judul 0.7,4.2 --teks "Judul Ceritamu"`
   Grade per babak (hangat → dingin pucat → hangat lembut), halation, kartu judul ala FTV (`judul-ftv.py`), vignette, grain.
   Batas babak = potongan, jadi pergantian warnanya tidak terlihat. Cek frame tiap babak (warna harus wajar, bukan ungu).
2. `python3 alat/buat-subtitle.py suara/jam-induk.json 1152 2048 final/sub.ass` → rapikan tanda baca dari naskah →
   `ffmpeg -i final/episode-fin.mp4 -vf "subtitles=final/sub.ass" -c:a copy final/episode.mp4`.
   Posisi subtitle di area dada (78% tinggi); cek snapshot tiap baris supaya tidak menutup wajah.
3. Tonton bersama pemilik. Posting: **label konten AI**, caption menyebut AI dan "MiniMax H3".
4. **Hancurkan pod** sesudah semua hasil ditarik ke laptop dan pemilik setuju: `python3 alat/vast.py hapus <id_pod> --ya`,
   lalu `python3 alat/vast.py daftar` harus "Tidak ada pod". Kalau alat bilang "MASIH ADA", lapor terang ke pemilik
   bahwa pod BELUM terhapus dan masih ditagih. Kalau besok mau lanjut render, pod juga lebih murah dihapus lalu disewa
   lagi (pemasangan ±20–40 menit) daripada dibiarkan menyala semalaman.

## 15. Kalau gagal (semuanya pernah terjadi di produksi)

| gejala | sebab terukur | yang dilakukan |
|---|---|---|
| bibir diam di separuh dialog | MysticXXX, atau aksi badan di tengah kalimat | resep tanpa MysticXXX (bawaan), aksi di jeda, "lips and jaw moving on every syllable" |
| bibir diam di semua shot dekat | 1,5 MP (terukur di graf lama) | `--mp 0.6` untuk shot berdialog |
| ujung kata terpotong / kata pindah ke tokoh lain | dipotong di batas segmen ElevenLabs | `potong-dialog.py` (potong di hening antar-kata) |
| tawa/helaan napas terbelah | celah antar giliran diisi bunyi non-kata | sudah ditangani `potong-dialog.py` |
| tokoh pindah tempat / badan lawan menghadap kamera | shot balik-bahu untuk dua orang duduk bersebelahan | still patokan + shot tunggal dari depan |
| tokoh menatap kamera | prompt "menghadap hujan/jalan" padahal itu arah kamera | tulis arah ke lawan bicara: "head turned toward the right side of the frame" |
| latar close-up beda-beda | latar tidak disebut / model mengarang | sebut benda di belakang tiap tokoh; Picture 1 = still patokan |
| wajah pecah di shot lebar | wajah 2–3 titik laten | jangan bicara di shot lebar; FaceRefine 0,40 (§10) |
| FaceRefine: wajah pindah-pindah | denoise 0,55 (graf lama) | 0,40 |
| `PERINGATAN: hanya denoise 0,40 yang terukur` dari `kirim-fr.py` | `--denoise` selain 0,40 | kembali ke 0,40, atau uji satu shot dulu dan tunjukkan ke pemilik |
| masih hujan sesudah "udah reda" | lapisan gerimis masih jalan / keyframe berhujan | hujan 0 sebelum kalimat itu; buat ulang keyframe tanpa hujan |
| datang saat hujan tapi kering | logika fisik tidak ditulis | §3: cuaca bagian dari cerita |
| motor/properti berubah jenis antar shot | jenisnya tidak disebut, keyframe tiap shot dibuat terpisah | §6.5: sebut jenisnya persis, keyframe dari foto shot sebelumnya |
| tokoh menembus benda saat berjalan | di keyframe ia berdiri di balik benda itu | §6.6: letakkan di sisi yang menuju tujuannya |
| tokoh menembus benda dekat lensa (tiang, kusen), atau benda itu lenyap | benda itu memotong jalur gerak tokoh (pi-H3 mempertahankan benda di frame pertama, lalu menembusnya) | §6.7: ganti plat/keyframe; kalimat prompt tidak menolong (terukur) |
| frame pertama bukan keyframe-mu | foto acuan lain (properti/tokoh lengkap) mengalahkan Picture 1 | buang acuan itu; properti cukup ada di keyframe |
| hujan tiba-tiba + lari terasa patah | dipecah jadi dua shot pendek | satu shot panjang 6–7 dtk: kering → hujan → lari → bicara |
| bunyi langkah jatuh sebelum aksinya | shot disisipkan, lapisan efek tidak ikut digeser | geser SEMUA lapisan efek sesudah titik sisip, lalu `efek.py rakit` ulang |
| warna jadi ungu/magenta di finishing | blend di ruang YUV | `finishing.py` sudah memaksa RGB; kalau mengubah filter, `format=gbrp` sebelum blend |
| `DITOLAK ComfyUI (400)` | node/model belum terbaca | `PASANG-SELESAI`? restart ComfyUI sesudah memasang node |
| `DITOLAK: node belum terbaca di pod: pi-Flow Scheduler, Load LakonLab Adapter` | node ComfyUI-piFlow belum terpasang, ComfyUI belum direstart, atau ComfyUI lebih lama dari 0.45.0 | jalankan `pasang-pod.sh`, baca baris `GAGAL` (piFlow, versi ComfyUI), restart ComfyUI |
| `DITOLAK: pod belum punya pi_h3_2step_adapter.safetensors` / `minimax_h3_ref2va_pruned_int8_convrot.safetensors` | unduhan belum selesai, gagal, atau salah tempat (adapter di `models/loras`, UNET di `models/diffusion_models`) | jalankan ulang `pasang-pod.sh` (unduhan dilanjutkan, ukuran dicek per byte), restart ComfyUI |
| `GAGAL: ukuran … harus …` di log pasang | unduhan terpotong | jalankan ulang `pasang-pod.sh` |
| render galat `No module named accelerate` atau `Molmo2CausalLMOutputWithPast … unexpected keyword cache` | transformers di pod tidak cocok dengan Molmo2 (terjadi di pod uji pi-H3 dengan transformers 5.x) | `ssh pod '/venv/main/bin/python -m pip install -r /workspace/ComfyUI/custom_nodes/ComfyUI-Molmo2-H3/requirements-molmo.txt'`, restart ComfyUI, kirim ulang |
| tokoh tampak lebih besar / lebih dekat dari prompt | watak pi-H3 (3 dari 7 adegan di uji pi-H3) | lihat lembar render pertama; render ulang dengan seed lain atau tulis bingkainya lebih jelas, satu hal sekali (§9); mana yang menolong belum diuji |
| tangan lebih dari dua | ukuran di atas 1,5 MP (uji pi-H3: 2 MP) | `--mp` paling besar 1.5 |
| ComfyUI mati saat pasca | RAM pod habis | jangan perbesar potongan pasca |

## 16. Simpan resep yang berhasil

Begitu episode jadi: tulis `RESEP.md` (suara & voice_id, still patokan, seed, jam potong, prompt tiap klip, catatan gagal).
Episode berikutnya tinggal: cerita → suara → efek → still → render → cek → FaceRefine → pasca → rakit → musik → finishing.

## 17. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke folder yang sama dengan nama `DRAMA-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("DRAMA-AI.md").read_text(encoding="utf-8")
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
# pasang-pod.sh: pasang semua yang dibutuhkan resep Drama AI v1.1 (mesin pi-H3 2 langkah: UNET ref2va int8 + adapter pi-H3 +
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

<<<BERKAS alat/kirim.py>>>
#!/usr/bin/env python3
"""kirim.py: render SATU klip MiniMax H3 (reference-to-video, suara dikunci) ke ComfyUI di pod GPU.

Resep Drama AI v1.1 (Paket Komplit AI, drama "Orderan Terakhir", Nov 2026). Mesin: pi-H3 2 langkah.
  UNET minimax_h3_ref2va_pruned_int8_convrot (Comfy-Org) + realism 0,5 (TANPA MysticXXX: dengan MysticXXX bibir diam di
  separuh dialog, terukur di graf lama) + adapter pi_h3_2step_adapter (Load LakonLab Adapter), encoder Molmo2,
  SigmaShift 12/3, pi-Flow Scheduler 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6), euler, 9:16, audio dikunci (T8 lock).
  Ukuran: --mp 0.6 (576x1024) untuk shot berdialog, paling besar --mp 1.5 (batas aman pi-H3; di 2 MP muncul tangan ganda).
  Terukur di uji sesi pi-H3 (vast RTX 5090, 26 Nov 2026, seed dan bahan sama): klip ojol R4 576x1024 158 frame
  71,0 dtk (graf lama 8 langkah) -> 29,0 dtk.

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
    prefix = o.prefix or f"drama/{pathlib.Path(o.keluar).stem}-{uuid.uuid4().hex[:4]}"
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

    pid = api(url, "/prompt", {"prompt": g, "client_id": "drama-" + uuid.uuid4().hex[:8]}).get("prompt_id")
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

<<<BERKAS alat/efek.py>>>
#!/usr/bin/env python3
"""efek.py: efek suara episode: buat tiap lapisan lewat ElevenLabs Sound Effects, lalu rakit di jamnya.

  python3 efek.py buat  suara/efek.json            # SATU panggilan per lapisan yang belum punya berkas (berbayar)
  python3 efek.py rakit suara/efek.json suara/dialog-<tokoh>.wav ...   # tulis suara/efek-saja.wav + kunci-*.wav + audio-episode.wav

efek.json (contoh templat/efek.json):
  {"panjang": 64.6, "dialog_gain_db": 0,
   "lapisan": [{"nama": "hujan-deras", "teks": "Steady heavy rain on a tin roof ...", "dtk": 30, "loop": true,
                "mulai": 15.5, "target_db": -34, "fade_in": 1.0, "fade_out_mulai": 51.1, "fade_out": 2.0}, ...]}
Aturan yang terbukti (drama "Orderan Terakhir"):
- satu lapisan per jenis bunyi: suasana terus-menerus (hujan, kota) pakai loop:true; mesin; kejadian (langkah, standar motor,
  bangku berderit, helm diklik) satu-satu di jam aksinya;
- rakit cuma menaruh dan mengatur volume (tanpa filter tambahan); suara orang ±10 dB di atas suasana;
- hujan harus SUDAH HILANG sebelum tokoh bilang "hujannya udah reda".
Kunci: ELEVENLABS_API_KEY atau baris pertama ~/.elevenlabs_key.
"""
import json, os, pathlib, re, subprocess, sys, urllib.error, urllib.request


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def mean_db(f):
    out = subprocess.run(["ffmpeg", "-i", f, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"mean_volume: (-?[\d.]+)", out).group(1))


def buat(cfg, folder):
    kunci = os.environ.get("ELEVENLABS_API_KEY") or pathlib.Path.home().joinpath(".elevenlabs_key").read_text().split()[0]
    for l in cfg["lapisan"]:
        f = folder / f"{l['nama']}.mp3"
        if f.exists():
            print("ada  ", f); continue
        badan = {"text": l["teks"], "duration_seconds": l["dtk"], "prompt_influence": 0.5, "model_id": "eleven_text_to_sound_v3", "loop": bool(l.get("loop"))}
        req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation", data=json.dumps(badan).encode(),
                                     headers={"xi-api-key": kunci, "Content-Type": "application/json"})
        try:
            f.write_bytes(urllib.request.urlopen(req, timeout=300).read())
        except urllib.error.HTTPError as e:
            sys.exit(f"ElevenLabs menolak {l['nama']} ({e.code}): {e.read().decode()[:400]}")
        print("JADI ", f)


def rakit(cfg, folder, dialog):
    T = cfg["panjang"]; inp, fl = [], []
    for n, l in enumerate(cfg["lapisan"]):
        f = str(folder / f"{l['nama']}.mp3"); g = l["target_db"] - mean_db(f)
        inp += (["-stream_loop", "-1"] if l.get("loop") else []) + ["-i", f]
        c = f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo" + (f",atrim=0:{T - l['mulai']:.3f},asetpts=N/SR/TB" if l.get("loop") else "") + f",volume={g:.1f}dB"
        if l.get("fade_in"): c += f",afade=t=in:st=0:d={l['fade_in']}"
        if l.get("fade_out_mulai") is not None: c += f",afade=t=out:st={l['fade_out_mulai'] - l['mulai']:.3f}:d={l.get('fade_out', 1.0)}"
        fl.append(c + f",adelay={int(l['mulai'] * 1000)}:all=1[e{n}]")
    fl.append("".join(f"[e{n}]" for n in range(len(cfg["lapisan"]))) + f"amix=inputs={len(cfg['lapisan'])}:normalize=0:duration=longest,atrim=0:{T}[o]")
    efek = folder.parent / "efek-saja.wav"
    run(*inp, "-filter_complex", ";".join(fl), "-map", "[o]", "-ar", "48000", str(efek))
    def mix(srcs, out):
        run(*sum((["-i", s] for s in srcs), []), "-filter_complex", "".join(f"[{i}:a]" for i in range(len(srcs))) +
            f"amix=inputs={len(srcs)}:normalize=0:duration=longest,alimiter=limit=0.95[o]", "-map", "[o]", "-ar", "48000", out)
    for d in dialog:   # trek kunci per tokoh = dialog tokoh itu saja + efek (bibir tokoh lain tidak ikut bergerak)
        mix([d, str(efek)], str(folder.parent / ("kunci-" + pathlib.Path(d).stem.replace("dialog-", "") + ".wav")))
    mix([str(efek)], str(folder.parent / "kunci-efek.wav"))
    mix(dialog + [str(efek)], str(folder.parent / "kunci-penuh.wav"))
    run("-i", str(folder.parent / "kunci-penuh.wav"), "-c", "copy", str(folder.parent / "audio-episode.wav"))
    print("JADI efek-saja.wav, kunci-<tokoh>.wav, kunci-efek.wav, kunci-penuh.wav, audio-episode.wav di", folder.parent)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("buat", "rakit"):
        sys.exit(__doc__)
    cfg = json.load(open(sys.argv[2])); folder = pathlib.Path(sys.argv[2]).parent / "efek"; folder.mkdir(exist_ok=True)
    buat(cfg, folder) if sys.argv[1] == "buat" else rakit(cfg, folder, sys.argv[3:])
<<<AKHIR>>>

<<<BERKAS alat/cek-bibir.py>>>
"""cek-bibir.py <video.mp4> <suara-tokoh.wav> [mulai_dtk] [keluar.png]

Mengukur sinkron bibir tanpa mendengar: bukaan mulut tiap frame (MediaPipe FaceLandmarker, wajah terbesar)
dibandingkan dengan selubung keras suara TOKOH YANG TAMPIL (trek dialog dia saja, bukan trek kunci berisi hujan).
Keluaran: angka per bagian bicara/hening, korelasi, geser terbaik (frame), dan grafik PNG.
Jalankan dengan ~/.local/share/lipsync/bin/python.
"""
import sys, subprocess, json, numpy as np, cv2, pathlib
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

vid, wav = sys.argv[1], sys.argv[2]
mulai = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
keluar = sys.argv[4] if len(sys.argv) > 4 else str(pathlib.Path(vid).with_suffix("")) + "-bibir.png"
MODEL = str(pathlib.Path.home() / ".local/share/lipsync/model/face_landmarker.task")

cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL), num_faces=3, running_mode=vision.RunningMode.IMAGE))
buka, i = [], 0
while True:
    ok, fr = cap.read()
    if not ok: break
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks:
        buka.append(np.nan); continue
    def tinggi(l): return abs(l[152].y - l[10].y)
    l = max(r.face_landmarks, key=tinggi)            # wajah terbesar = tokoh yang tajam
    buka.append(abs(l[14].y - l[13].y) / max(tinggi(l), 1e-6))   # bibir dalam atas-bawah / tinggi wajah
buka = np.array(buka); n = len(buka); dur = n / fps

pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(mulai), "-t", f"{dur:.4f}", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                     capture_output=True).stdout
a = np.frombuffer(pcm, dtype=np.int16).astype(float)
hop = 16000 / fps
env = np.array([np.sqrt(np.mean(a[int(k * hop):int((k + 1) * hop)] ** 2) + 1) for k in range(n)])
db = 20 * np.log10(env)
bicara = db > db.max() - 25                          # frame yang ada suara tokoh ini

v = ~np.isnan(buka)
def kor(lag):
    x = buka[max(0, lag):n + min(0, lag)]; y = db[max(0, -lag):n - max(0, lag)]; m = ~np.isnan(x)
    return np.corrcoef(x[m], y[m])[0, 1] if m.sum() > 10 else np.nan
lags = list(range(-12, 13)); ks = [kor(l) for l in lags]
best = lags[int(np.nanargmax(ks))]
# gerak bibir: rata-rata perubahan bukaan antar-frame di bagian bicara (bibir yang "mengucap" berubah terus)
d = np.abs(np.diff(buka))
gerak_bicara = np.nanmean(d[bicara[1:]]) if bicara[1:].any() else np.nan
gerak_hening = np.nanmean(d[~bicara[1:]]) if (~bicara[1:]).any() else np.nan
hasil = {
    "frame": n, "wajah_terdeteksi": f"{v.mean() * 100:.0f}%",
    "bukaan_rata_bicara": round(float(np.nanmean(buka[bicara])), 4) if bicara.any() else None,
    "bukaan_rata_hening": round(float(np.nanmean(buka[~bicara])), 4) if (~bicara).any() else None,
    "gerak_bibir_bicara": round(float(gerak_bicara), 4), "gerak_bibir_hening": round(float(gerak_hening), 4),
    "korelasi_0": round(float(kor(0)), 3), "korelasi_terbaik": round(float(np.nanmax(ks)), 3), "geser_terbaik_frame": best,
}
print(json.dumps(hasil, indent=1))

# grafik: bukaan mulut (atas) dan keras suara (bawah), sumbu detik
W, H = 1200, 360; img = np.full((H, W, 3), 255, np.uint8)
t = lambda k: int(k / max(n - 1, 1) * (W - 20) + 10)
for k in range(n):
    if bicara[k]: cv2.line(img, (t(k), 0), (t(k), H), (235, 225, 250), 1)
bm = np.nanmax(buka) or 1
for k in range(1, n):
    if v[k] and v[k - 1]:
        cv2.line(img, (t(k - 1), int(170 - buka[k - 1] / bm * 150)), (t(k), int(170 - buka[k] / bm * 150)), (200, 80, 40), 2)
dn = (db - db.min()) / max(db.max() - db.min(), 1)
for k in range(1, n):
    cv2.line(img, (t(k - 1), int(350 - dn[k - 1] * 150)), (t(k), int(350 - dn[k] * 150)), (60, 140, 60), 2)
for s in range(int(dur) + 1):
    cv2.putText(img, f"{s}s", (t(s * fps), H - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (90, 90, 90), 1)
cv2.putText(img, "bukaan mulut", (12, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 80, 40), 1)
cv2.putText(img, "suara tokoh (ungu = bagian bicara)", (12, 200), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (60, 140, 60), 1)
cv2.putText(img, f"korelasi {hasil['korelasi_0']}  geser terbaik {best} fr", (W - 330, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
cv2.imwrite(keluar, img); print("grafik", keluar)
<<<AKHIR>>>

<<<BERKAS alat/kirim-fr.py>>>
#!/usr/bin/env python3
"""kirim-fr.py: FaceRefine (ComfyUI-H3-FaceRefine, Carasibana) untuk wajah KECIL di shot jauh. WAJIB untuk tiap shot jauh.

Graf dasar = graf-facerefine.json (template Auto Select). Model ditukar ke tumpukan render resep ini (v1.1, pi-H3 2 langkah):
UNET minimax_h3_ref2va_pruned_int8_convrot + h3-realism 0.5 + adapter pi_h3_2step_adapter (sesudah LoRA, sebelum SigmaShift 12/3),
pi-Flow Scheduler 2 langkah euler, encoder Molmo (MolmoH3ReferenceToVideo), VAE video int8. Video dibaca dari output pod
(VHS_LoadVideoPath), tidak diunggah ulang. Klip multishot -> cut_detection pyscenedetect. Wajah dipilih lewat identitas (acuan wajah tokoh).
pi-Flow Scheduler tidak punya input denoise: titik awal noise = max_raw_t. Denoise 0,40 (beta 8 langkah, shift 12, sigma awal
0,8719) = max_raw_t 0,362. Terukur di uji sesi pi-H3 (RTX 5090, 26 Nov 2026, shot jauh ojol c02m, seed 3301): 28,8 dtk GPU,
hasil setara FaceRefine graf lama. HANYA denoise 0,40 yang terukur; nilai lain dihitung dengan rumus yang sama dan belum diuji.

    python3 kirim-fr.py mentah/c02.json tokoh/raka-wajah.png templat-isi/fr-raka.txt --unduh mentah/c02-fr.mp4 [--denoise 0.4]
    # dua tokoh di satu shot = dua jalan berantai: jalan kedua memakai --video-pod dari baris "POD ..." jalan pertama
Klip dibaca dari output pod (letaknya dari mentah/<klip>.json tulisan kirim.py). Denoise 0,40 = aman (terukur di graf lama dan di
pi-H3); 0,55 terbukti membuat wajah pindah-pindah (graf lama). Dua tokoh berantai belum diuji di pi-H3.
Keluaran: baris "POD <path>" (untuk dirantai), mentah/<klip>-fr.json, dan --unduh. --kering graf.json = tulis graf tanpa mengirim.
"""
import argparse, json, math, pathlib, sys, time, urllib.parse, urllib.request, uuid, re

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


# --- denoise -> max_raw_t pi-Flow: sigma awal BasicScheduler beta 8 langkah pada denoise itu (shift 12), lalu t = s/(12-11s) ---
TERUKUR = {0.40: 0.362}   # hanya ini yang diuji di GPU (uji sesi pi-H3, 26 Nov 2026)
def _betacf(a, b, x):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > 1e-30 else 1e-30); h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; d = 1.0 / (d if abs(d) > 1e-30 else 1e-30)
        c = 1.0 + aa / c; c = c if abs(c) > 1e-30 else 1e-30; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; d = 1.0 / (d if abs(d) > 1e-30 else 1e-30)
        c = 1.0 + aa / c; c = c if abs(c) > 1e-30 else 1e-30
        de = d * c; h *= de
        if abs(de - 1.0) < 1e-15: break
    return h
def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lb = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2): return math.exp(lb) * _betacf(a, b, x) / a
    return 1.0 - math.exp(lb) * _betacf(b, a, 1 - x) / b
def betappf(q, a, b):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if betainc(a, b, mid) < q: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def max_raw_t(denoise, langkah=8, shift=12.0):
    if round(denoise, 2) in TERUKUR and langkah == 8:
        return TERUKUR[round(denoise, 2)]
    tot = int(langkah / denoise)
    idx = []
    for q in [1 - i / tot for i in range(tot)]:
        k = int(round(betappf(q, 0.6, 0.6) * 999))
        if not idx or idx[-1] != k:
            idx.append(k)
    # tabel sigma t = k/1000: konvensi yang memberi sigma 0,8719 untuk denoise 0,40, sama dengan hitungan uji pi-H3
    s = [shift * (k / 1000) / (1 + (shift - 1) * (k / 1000)) for k in idx][-langkah:][0]
    return round(s / (shift - (shift - 1) * s), 3)


p = argparse.ArgumentParser()
p.add_argument("mentah_json"); p.add_argument("wajah"); p.add_argument("prompt")
p.add_argument("--url", default="http://127.0.0.1:8188"); p.add_argument("--comfy", default="/workspace/ComfyUI")
p.add_argument("--video-pod", default="", help="path klip di pod (rantai tokoh kedua); bawaan dari mentah_json")
p.add_argument("--denoise", type=float, default=0.40); p.add_argument("--langkah", type=int, default=8)
p.add_argument("--seed", type=int, default=3301); p.add_argument("--unduh", default="")
p.add_argument("--kering", default="", help="tulis graf ke berkas ini tanpa mengirim (wajah tetap diunggah)")
a = p.parse_args()
cek_negatif(pathlib.Path(a.prompt).read_text())
if not 0.05 <= a.denoise <= 1.0:
    sys.exit(f"DITOLAK: --denoise {a.denoise}; pakai 0.40 (satu-satunya yang terukur)")
MRT = max_raw_t(a.denoise, a.langkah)
if round(a.denoise, 2) != 0.40 or a.langkah != 8:
    print(f"PERINGATAN: hanya denoise 0,40 yang terukur di pi-H3. --denoise {a.denoise} --langkah {a.langkah} -> max_raw_t {MRT} "
          "dihitung dengan rumus, belum diuji", flush=True)
U = a.url.rstrip("/"); POD_OUT = a.comfy.rstrip("/") + "/output/"
info = json.load(open(a.mentah_json))
VIDEO = a.video_pod or POD_OUT + info["di_pod"].replace("output/", "", 1)
PREFIX = "drama/" + pathlib.Path(a.mentah_json).stem + "-fr-" + uuid.uuid4().hex[:4]


def unggah(fp):
    b = uuid.uuid4().hex; nm = "fr-" + uuid.uuid4().hex[:8] + "-" + fp.name
    body = (f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{nm}"\r\nContent-Type: application/octet-stream\r\n\r\n').encode() + fp.read_bytes() + \
           (f'\r\n--{b}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n--{b}--\r\n').encode()
    return json.load(urllib.request.urlopen(urllib.request.Request(U + "/upload/image", data=body, headers={"Content-Type": "multipart/form-data; boundary=" + b}), timeout=600))["name"]

# --- gerbang sebelum GPU: node dan model FaceRefine versi pi-H3 ada di pod ---
WAJIB_NODE = ("H3FaceTrackCrop", "H3FaceStitch", "H3PerFrameDenoise", "H3InjectVideoLatent", "H3FaceTransformInfo",
              "MiniMaxH3NativeAudioLock", "MiniMaxH3SigmaShift", "MolmoH3EncoderLoader", "MolmoH3ReferenceToVideo",
              "VHS_LoadVideoPath", "VHS_VideoCombine", "pi-Flow Scheduler", "Load LakonLab Adapter")
WAJIB_MODEL = {"UNETLoader": ("unet_name", ["minimax_h3_ref2va_pruned_int8_convrot.safetensors"]),
               "LoraLoaderModelOnly": ("lora_name", ["h3-realism-people-t2v-i2v-r2v.safetensors"]),
               "Load LakonLab Adapter": ("adapter_name", ["pi_h3_2step_adapter.safetensors"]),
               "VAELoader": ("vae_name", ["minimax_h3_video_vae_int8_convrot.safetensors", "minimax_h3_audio_vae_fp32.safetensors"])}
PASANG = "Jalankan alat/pasang-pod.sh di pod (§7), tunggu PASANG-SELESAI, lalu restart ComfyUI"


def pilihan(oi, node, kolom):
    """Daftar berkas di kolom combo /object_info (bentuk [[...], {...}] atau ["COMBO", {"options": [...]}]), atau None."""
    masuk = oi.get(node, {}).get("input", {})
    spek = masuk.get("required", {}).get(kolom) or masuk.get("optional", {}).get(kolom)
    if not spek:
        return None
    if isinstance(spek[0], list):
        return spek[0]
    if spek[0] == "COMBO" and len(spek) > 1 and isinstance(spek[1], dict):
        return spek[1].get("options")
    return None


try:
    OI = json.load(urllib.request.urlopen(U + "/object_info", timeout=60))
except Exception as e:
    sys.exit(f"GAGAL menghubungi {U}/object_info: {e}  (cek terowongan SSH ke pod)")
kurang = [n for n in WAJIB_NODE if n not in OI]
if kurang:
    sys.exit(f"DITOLAK: node belum terbaca di pod: {', '.join(kurang)}. (pi-Flow Scheduler dan Load LakonLab Adapter = node "
             f"ComfyUI-piFlow; H3Face... = ComfyUI-H3-FaceRefine.) {PASANG}")
for node, (kolom, berkas) in WAJIB_MODEL.items():
    ada = pilihan(OI, node, kolom)
    if ada is None:
        print(f"PERINGATAN: daftar {kolom} di {node} tidak terbaca dari /object_info; {', '.join(berkas)} tidak bisa dicek di depan", flush=True)
        continue
    for b in berkas:
        if b not in ada:
            sys.exit(f"DITOLAK: pod belum punya {b} (kolom {kolom} di {node}). {PASANG}")

g = json.load(open(pathlib.Path(__file__).with_name("graf-facerefine.json")))
g["1"] = {"class_type": "VHS_LoadVideoPath", "inputs": {"video": VIDEO, "force_rate": 0, "custom_width": 0, "custom_height": 0,
          "frame_load_cap": 0, "skip_first_frames": 0, "select_every_nth": 1}}
g["2"]["inputs"].update({"detector": "face_yolov8m.pt", "fallback_detector": "none", "cut_detection": "auto (pyscenedetect)", "select": "largest_face", "select_index": 0,
                         "identity_track": True, "identity_model": "insightface", "identity_reference": ["6", 0]})
g["4"]["inputs"]["vae_name"] = "minimax_h3_video_vae_int8_convrot.safetensors"
g["6"]["inputs"]["image"] = unggah(pathlib.Path(a.wajah))
g["108"]["inputs"]["unet_name"] = "minimax_h3_ref2va_pruned_int8_convrot.safetensors"
g["12"]["inputs"].update({"lora_name": "h3-realism-people-t2v-i2v-r2v.safetensors", "strength_model": 0.5})
g["80"] = {"class_type": "Load LakonLab Adapter", "inputs": {"model": ["12", 0], "adapter_name": "pi_h3_2step_adapter.safetensors",
           "adapter_strength": 1.0}}
g["120"] = {"class_type": "MiniMaxH3SigmaShift", "inputs": {"model": ["80", 0], "shift_video": 12.0, "shift_audio": 3.0}}
g["13"]["inputs"]["model"] = ["120", 0]
g.pop("109", None)
g["109"] = {"class_type": "MolmoH3EncoderLoader", "inputs": {}}
r2v = g["9"]["inputs"]
g["9"] = {"class_type": "MolmoH3ReferenceToVideo", "inputs": {"clip": ["109", 0], "vae": ["4", 0], "audio_vae": ["5", 0],
          "prompt": pathlib.Path(a.prompt).read_text(), "width": r2v["width"], "height": r2v["height"], "length": r2v["length"],
          "ref_image_size": "match", "ref_images.ref_image_1": ["6", 0], "ref_audios.ref_audio_1": ["1", 2]}}
g["15"]["inputs"]["sampler_name"] = "euler"
# BasicScheduler beta 8 + denoise -> pi-Flow Scheduler 2 langkah dengan titik awal noise yang sama (graf V2 uji pi-H3)
g["16"] = {"class_type": "pi-Flow Scheduler", "inputs": {"model": g["16"]["inputs"]["model"], "steps": 2, "min_raw_t": 0.0,
           "max_raw_t": MRT, "final_step_size_scale": 0.6}}
g["17"]["inputs"]["noise_seed"] = a.seed
g["23"]["inputs"]["filename_prefix"] = PREFIX
g["40"] = {"class_type": "H3FaceTransformInfo", "inputs": {"transform": ["2", 1], "max_rows": 60}}   # laporan kotak wajah per frame
if a.kering:
    pathlib.Path(a.kering).write_text(json.dumps(g, indent=1))
    sys.exit(f"KERING: graf ditulis ke {a.kering}, tidak dikirim")



def get(path, t=60):
    return json.load(urllib.request.urlopen(U + path, timeout=t))


try:
    pid = json.load(urllib.request.urlopen(urllib.request.Request(U + "/prompt", data=json.dumps({"prompt": g, "client_id": "drama-fr-" + uuid.uuid4().hex[:6]}).encode(),
                    headers={"Content-Type": "application/json"}), timeout=120))["prompt_id"]
except urllib.error.HTTPError as e:
    sys.exit("DITOLAK " + e.read().decode()[:3000])
print("kirim", pid, PREFIX, flush=True)
hilang = 0
while True:
    time.sleep(15)
    try:
        h = get(f"/history/{pid}").get(pid)
        if not h:
            q = get("/queue"); ada = any(x[1] == pid for x in q["queue_running"] + q["queue_pending"])
            hilang = 0 if ada else hilang + 1
            if hilang >= 2: sys.exit(f"HILANG {pid}")
            continue
    except Exception:
        continue
    st = h["status"]
    if st.get("status_str") != "success":
        sys.exit("GAGAL " + json.dumps([m for m in st.get("messages", []) if m[0] == "execution_error"])[:2500])
    m = {x[0]: x[1].get("timestamp") for x in st["messages"]}
    for o in h["outputs"].values():
        for x in o.get("gifs", []):
            if x["filename"].endswith("-audio.mp4"):
                rel = (x["subfolder"] + "/" if x["subfolder"] else "") + x["filename"]
                print("POD", POD_OUT + rel)
                j = pathlib.Path(a.mentah_json); fj = j.with_name(j.stem + "-fr.json")
                fj.write_text(json.dumps(dict(info, di_pod="output/" + rel, facerefine_dari=info["di_pod"]), indent=1)); print("JSON", fj)
                if a.unduh:
                    q = urllib.parse.urlencode({"filename": x["filename"], "subfolder": x["subfolder"], "type": "output"})
                    urllib.request.urlretrieve(f"{U}/view?{q}", a.unduh)
    for nid, o in h["outputs"].items():
        for kk, vv in o.items():
            if kk not in ("gifs", "images"): print("LAPORAN", nid, kk, str(vv)[:4000])
    print("JADI", PREFIX, "GPU", round((m["execution_success"] - m["execution_start"]) / 1000), "dtk", flush=True)
    break
<<<AKHIR>>>

<<<BERKAS alat/graf-facerefine.json>>>
{
 "15": {
  "inputs": {
   "sampler_name": "er_sde"
  },
  "class_type": "KSamplerSelect",
  "_meta": {
   "title": "Sampler"
  }
 },
 "16": {
  "inputs": {
   "scheduler": "simple",
   "steps": 4,
   "denoise": 0.4,
   "model": [
    "31",
    2
   ]
  },
  "class_type": "BasicScheduler",
  "_meta": {
   "title": "6. DENOISE - the key dial"
  }
 },
 "17": {
  "inputs": {
   "noise_seed": 42
  },
  "class_type": "RandomNoise",
  "_meta": {
   "title": "Noise (fix while testing)"
  }
 },
 "18": {
  "inputs": {
   "noise": [
    "17",
    0
   ],
   "guider": [
    "14",
    0
   ],
   "sampler": [
    "15",
    0
   ],
   "sigmas": [
    "16",
    0
   ],
   "latent_image": [
    "31",
    0
   ]
  },
  "class_type": "SamplerCustomAdvanced",
  "_meta": {
   "title": "7. Sample"
  }
 },
 "22": {
  "inputs": {
   "paste_region": "face_only",
   "mask_dilation": 24,
   "feather": 24,
   "colour_match": 1,
   "blend": 1,
   "undetected_frames": "fade_out",
   "feather_scales_with_crop": false,
   "base_images": [
    "1",
    0
   ],
   "refined_crops": [
    "19",
    0
   ],
   "transform": [
    "2",
    1
   ]
  },
  "class_type": "H3FaceStitch",
  "_meta": {
   "title": "H3 Face Stitch Back"
  }
 },
 "4": {
  "inputs": {
   "vae_name": "Minimax/minimax_h3_video_vae_fp16.safetensors"
  },
  "class_type": "VAELoader",
  "_meta": {
   "title": "Load VAE \u2014 video"
  }
 },
 "5": {
  "inputs": {
   "vae_name": "minimax_h3_audio_vae_fp32.safetensors"
  },
  "class_type": "VAELoader",
  "_meta": {
   "title": "Load VAE \u2014 audio"
  }
 },
 "9": {
  "inputs": {
   "prompt": "ISI",
   "ref_image_size": "match",
   "clip": [
    "109",
    0
   ],
   "width": [
    "2",
    4
   ],
   "height": [
    "2",
    5
   ],
   "length": [
    "2",
    6
   ],
   "vae": [
    "4",
    0
   ],
   "audio_vae": [
    "5",
    0
   ],
   "ref_images.ref_image_0": [
    "6",
    0
   ],
   "ref_audios.ref_audio_0": [
    "1",
    2
   ]
  },
  "class_type": "MiniMaxH3ReferenceToVideo",
  "_meta": {
   "title": "3. Conditioning + EMPTY AV latent"
  }
 },
 "10": {
  "inputs": {
   "av_latent": [
    "9",
    1
   ],
   "images": [
    "2",
    0
   ],
   "vae": [
    "4",
    0
   ]
  },
  "class_type": "H3InjectVideoLatent",
  "_meta": {
   "title": "H3 Inject Video Latent (img2img)"
  }
 },
 "13": {
  "inputs": {
   "model": [
    "12",
    0
   ],
   "av_latent": [
    "10",
    0
   ],
   "audio_vae": [
    "5",
    0
   ],
   "audio": [
    "1",
    2
   ]
  },
  "class_type": "MiniMaxH3NativeAudioLock",
  "_meta": {
   "title": "5. Lock audio -> LIPSYNC"
  }
 },
 "31": {
  "inputs": {
   "denoise_multiplier_small_face": 1.0,
   "denoise_multiplier_large_face": 0.35,
   "scale_mode": "absolute_px",
   "face_px_small": 30,
   "face_px_large": 120,
   "gamma": 1,
   "smooth_frames": 9,
   "model": [
    "13",
    0
   ],
   "av_latent": [
    "13",
    1
   ],
   "transform": [
    "2",
    1
   ]
  },
  "class_type": "H3PerFrameDenoise",
  "_meta": {
   "title": "H3 Per-Frame Denoise"
  }
 },
 "14": {
  "inputs": {
   "model": [
    "31",
    2
   ],
   "conditioning": [
    "9",
    0
   ]
  },
  "class_type": "BasicGuider",
  "_meta": {
   "title": "Guider"
  }
 },
 "19": {
  "inputs": {
   "samples": [
    "18",
    0
   ],
   "vae": [
    "4",
    0
   ]
  },
  "class_type": "VAEDecode",
  "_meta": {
   "title": "8. Decode refined crops"
  }
 },
 "23": {
  "inputs": {
   "frame_rate": 24,
   "loop_count": 0,
   "filename_prefix": "uji/fr1-sungai",
   "format": "video/h264-mp4",
   "pingpong": false,
   "save_output": true,
   "images": [
    "22",
    0
   ],
   "audio": [
    "1",
    2
   ],
   "pix_fmt": "yuv420p",
   "crf": 16,
   "save_metadata": false,
   "trim_to_audio": false
  },
  "class_type": "VHS_VideoCombine",
  "_meta": {
   "title": "10. Save (ORIGINAL audio)"
  }
 },
 "12": {
  "inputs": {
   "lora_name": "minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors",
   "strength_model": 1.0,
   "model": [
    "108",
    0
   ]
  },
  "class_type": "LoraLoaderModelOnly",
  "_meta": {
   "title": "Turbo LoRA \u2014 steps must match"
  }
 },
 "6": {
  "inputs": {
   "image": "ISI.png"
  },
  "class_type": "LoadImage",
  "_meta": {
   "title": "Load Image \u2014 Ref 1, character identity"
  }
 },
 "1": {
  "class_type": "VHS_LoadVideo",
  "inputs": {
   "video": "ISI.mp4",
   "force_rate": 0,
   "custom_width": 0,
   "custom_height": 0,
   "frame_load_cap": 0,
   "skip_first_frames": 0,
   "select_every_nth": 1
  }
 },
 "2": {
  "inputs": {
   "detector": "bbox/face_yolov8m.pt",
   "confidence": 0.35,
   "crop_factor": 3,
   "canvas_width": 768,
   "canvas_height": 768,
   "canvas_mode": "auto_capped_768",
   "smooth_window": 21,
   "size_smooth_window": 51,
   "smooth_method": "gaussian",
   "size_mode": "per_frame",
   "identity_track": false,
   "identity_threshold": 0.28,
   "select": "largest_face",
   "fallback_detector": "segm/person_yolov8m-seg.pt",
   "fallback_head_frac": 0.5,
   "select_index": 0,
   "identity_model": "insightface",
   "cut_detection": "none",
   "cut_threshold": 3,
   "absent_shots": "off",
   "X": 0,
   "Y": 0,
   "frame_index": 0,
   "images": [
    "1",
    0
   ]
  },
  "class_type": "H3FaceTrackCrop",
  "_meta": {
   "title": "H3 Face Track + Crop"
  }
 },
 "108": {
  "inputs": {
   "unet_name": "Minimax-h3_Singularity_ref2va_v1.3_int8.safetensors",
   "weight_dtype": "default"
  },
  "class_type": "UNETLoader",
  "_meta": {
   "title": "H3 model"
  }
 },
 "109": {
  "inputs": {
   "clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
   "type": "minimax",
   "device": "default"
  },
  "class_type": "CLIPLoader",
  "_meta": {
   "title": "Text encoder"
  }
 }
}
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

<<<BERKAS alat/rakit-episode.py>>>
#!/usr/bin/env python3
"""rakit-episode.py: rakit episode dari EDL: potongan gambar per klip + audio episode utuh di bawahnya.

  python3 rakit-episode.py rakit/edl.json suara/audio-episode-musik.wav final/episode.mp4 [--lebar 1152 --tinggi 2048 --fps 60]

edl.json = [[mulai, selesai, "pasca/b1.mp4", detik_sumber], ...]  (jam = jam trek audio episode)
- Batas potongan diambil dari jam KATA (jam-induk.json), di hening antar-kalimat, bukan dari jam klip.
- Tiap potongan di-encode sendiri lalu disambung concat demuxer (hemat RAM, aman untuk laptop).
- Audio = trek episode utuh apa adanya (suara + efek + musik), tidak dipotong per klip.
Encoder: h264_nvenc kalau ada GPU NVIDIA, selain itu libx264.
"""
import argparse, json, pathlib, subprocess

p = argparse.ArgumentParser()
p.add_argument("edl"); p.add_argument("audio"); p.add_argument("keluar")
p.add_argument("--lebar", type=int, default=1152); p.add_argument("--tinggi", type=int, default=2048); p.add_argument("--fps", type=int, default=60)
a = p.parse_args()
nv = "h264_nvenc" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
enc = ["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "17"] if nv else ["-c:v", "libx264", "-preset", "medium", "-crf", "17"]
edl = json.load(open(a.edl)); out = pathlib.Path(a.keluar).resolve(); kerja = out.parent / (out.stem + "-potongan"); kerja.mkdir(parents=True, exist_ok=True)
daftar = []
for i, (m, s, klip, src) in enumerate(edl):
    n = round((s - m) * a.fps); o = kerja / f"{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-ss", f"{src:.3f}", "-i", klip, "-frames:v", str(n), "-an",
                    "-vf", f"scale={a.lebar}:{a.tinggi}:flags=lanczos,fps={a.fps},setsar=1", *enc, "-pix_fmt", "yuv420p", str(o)], check=True)
    daftar.append(f"file '{o}'"); print(f"{m:6.2f}-{s:6.2f} {klip} dari {src:.2f}")
(kerja / "daftar.txt").write_text("\n".join(daftar) + "\n")
gambar = kerja / "gambar.mp4"; akhir = edl[-1][1]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-f", "concat", "-safe", "0", "-i", str(kerja / "daftar.txt"), "-c", "copy", str(gambar)], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-i", str(gambar), "-i", a.audio, "-af", f"atrim=0:{akhir},afade=t=out:st={akhir - 1.2}:d=1.2",
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
print("JADI", out)
<<<AKHIR>>>

<<<BERKAS alat/finishing.py>>>
#!/usr/bin/env python3
"""finishing.py: finishing ala film/FTV: grade per babak, halation, kartu judul, vignette, grain (dari drama "Orderan Terakhir").

Turunan dracin/alat/finishing-pro.py (ffmpeg di PC, encode HEVC NVENC), disesuaikan untuk drama tanpa jurus:
  grade per babak : hangat (malam kering) -> dingin pucat (hujan, bangku) -> hangat lembut (reda, pulang)   [ganti Lumetri per babak]
  halation        : highlight lampu diburamkan, diwarnai oranye, screen 35%
  kartu judul     : "HALTE" di sepertiga atas drone pembuka, fade + kilau menyapu
  vignette + grain film halus
Ukuran diambil dari video masuk (final pasca 1152x2048 60 fps). Audio disalin.

    python3 finishing.py masuk.mp4 keluar.mp4 --babak 15.2,52.6 --judul 0.7,4.2 --teks "Judul Ceritamu" [--mulai S --durasi D]
"""
import argparse, json, pathlib, subprocess, sys
import numpy as np, cv2

p = argparse.ArgumentParser()
p.add_argument("masuk"); p.add_argument("keluar")
p.add_argument("--mulai", type=float, default=0.0); p.add_argument("--durasi", type=float, default=0.0)
p.add_argument("--babak", default="15.3,46.0", help="batas babak 1|2 dan 2|3 (detik)")
p.add_argument("--judul", default="0.7,4.2", help="awal,akhir kartu judul; 'none' = tanpa")
p.add_argument("--teks", default="Judul Cerita")
a = p.parse_args()
T0 = a.mulai
B1, B2 = (float(x) - T0 for x in a.babak.split(","))
JUDUL = None if a.judul == "none" else tuple(float(x) - T0 for x in a.judul.split(","))
info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", a.masuk]))["streams"][0]
W, H = info["width"], info["height"]; FR = eval(info["r_frame_rate"])

# kilau menyapu untuk judul (RGBA, 1/2 resolusi area judul)
kerja = pathlib.Path(a.keluar).with_suffix("").as_posix() + "-kilau"; pathlib.Path(kerja).mkdir(exist_ok=True)
kw, kh, n = W, int(H * 0.16), int(1.3 * FR)
yy, xx = np.mgrid[0:kh, 0:kw].astype(np.float32)
for i in range(n):
    pos = -0.3 * kw + 1.6 * kw * i / (n - 1)
    band = np.exp(-(((xx + (yy - kh / 2) * 0.5) - pos) / (kw * 0.05)) ** 2)
    al = (band * 0.45 * 255).clip(0, 255).astype(np.uint8)
    cv2.imwrite(f"{kerja}/{i:04d}.png", np.dstack([np.full_like(al, 200), np.full_like(al, 230), np.full_like(al, 255), al]))

# grade per babak: tiga versi warna, dipilih per waktu (batas babak = potongan, jadi pergantian keras tidak terlihat)
G1 = "colorbalance=rs=0.02:bs=-0.03:rm=0.04:bm=-0.03:rh=0.03:bh=-0.04,eq=saturation=1.05:contrast=1.03"     # malam kering, lampu oranye
G2 = "colorbalance=rs=-0.02:bs=0.05:rm=-0.03:bm=0.04:rh=-0.01:bh=0.02,eq=saturation=0.86:contrast=1.05:gamma=0.97"  # hujan, sendu
G3 = "colorbalance=rs=0.01:bs=-0.01:rm=0.03:bm=-0.01:rh=0.02:bh=-0.02,eq=saturation=1.0:brightness=0.015:contrast=1.02"  # reda, hangat lembut
judul = ""
if JUDUL:
    j0, j1 = JUDUL
    kartu = f"{kerja}/kartu.png"
    subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "judul-ftv.py"), a.teks, str(W), str(H), kartu], check=True)
fc = (
    f"[0:v]format=gbrp,split=4[g1][g2][g3][h1];"
    f"[g1]{G1},format=gbrp[c1];[g2]{G2},format=gbrp[c2];[g3]{G3},format=gbrp[c3];"   # eq mengubah ke YUV; blend harus di RGB (kalau tidak: magenta)
    f"[c1][c2]blend=all_expr='if(lt(T,{B1}),A,B)'[c12];[c12][c3]blend=all_expr='if(lt(T,{B2}),A,B)'[gr];"
    f"[h1]scale={W//4}:{H//4},curves=all='0/0 0.72/0 1/1',gblur=sigma=9,colorchannelmixer=rr=1:gg=0.5:bb=0.2,scale={W}:{H}[hal];"
    f"[gr][hal]blend=all_mode=screen:all_opacity=0.35,format=yuv420p[b0];"
    + (f"[2:v]format=rgba,fade=t=in:st={JUDUL[0]}:d=0.7:alpha=1,fade=t=out:st={JUDUL[1]-0.7}:d=0.7:alpha=1[kt];[b0][kt]overlay=0:0:enable='between(t,{JUDUL[0]},{JUDUL[1]})'[b1];" if JUDUL else "[b0]null[b1];")
    + (f"[1:v]format=rgba,setpts=PTS-STARTPTS+{JUDUL[0]+0.5:.3f}/TB[kil];[b1][kil]overlay=x=0:y=H*0.27-{kh//8}:eof_action=pass:"
       f"enable='between(t,{JUDUL[0]+0.5:.3f},{JUDUL[1]:.3f})'[b2];" if JUDUL else "[b1]null[b2];")
    + "[b2]vignette=angle=PI/4.6,noise=alls=6:allf=t,format=yuv420p[v]"
)
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"] + (["-ss", str(a.mulai)] if a.mulai else []) + (["-t", str(a.durasi)] if a.durasi else [])
cmd += ["-i", a.masuk] + (["-framerate", str(FR), "-i", f"{kerja}/%04d.png", "-loop", "1", "-framerate", str(FR), "-t", str(JUDUL[1] + 0.5), "-i", f"{kerja}/kartu.png"] if JUDUL else [])
cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "hevc_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "20", "-b:v", "0", "-tag:v", "hvc1",
        "-c:a", "copy", "-movflags", "+faststart", a.keluar]
sys.exit(subprocess.run(cmd).returncode)
<<<AKHIR>>>

<<<BERKAS alat/judul-ftv.py>>>
#!/usr/bin/env python3
"""judul-ftv.py <teks> <lebar> <tinggi> <keluar.png>: kartu judul ala FTV: serif miring krem-emas, glow hangat, garis tipis + "sebuah cerita pendek".
Font Noto Serif Display Italic (OFL, sudah terpasang di PC). Hasil RGBA transparan selebar video.
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

teks, W, H, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
F = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Italic.ttf"
fs = int(W * 0.088); f = ImageFont.truetype(F, fs); fk = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerifDisplay-Regular.ttf", int(W * 0.032))
kanvas = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(kanvas)
bb = d.textbbox((0, 0), teks, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
x, y = (W - tw) // 2 - bb[0], int(H * 0.27)
# glow hangat
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).text((x, y), teks, font=f, fill=(255, 170, 80, 210))
glow = glow.filter(ImageFilter.GaussianBlur(fs * 0.18))
kanvas = Image.alpha_composite(kanvas, glow); d = ImageDraw.Draw(kanvas)
d.text((x + 3, y + 4), teks, font=f, fill=(0, 0, 0, 120))          # bayangan
d.text((x, y), teks, font=f, fill=(246, 226, 190, 255))           # krem-emas
# garis tipis + keterangan kecil di bawah judul
gy = y + bb[3] + int(fs * 0.35); gw = int(tw * 0.42)
d.line([(W // 2 - gw // 2, gy), (W // 2 + gw // 2, gy)], fill=(246, 226, 190, 200), width=max(2, W // 500))
sub = "sebuah cerita pendek"; sb = d.textbbox((0, 0), sub, font=fk)
d.text(((W - (sb[2] - sb[0])) // 2 - sb[0], gy + int(fs * 0.18)), sub, font=fk, fill=(246, 226, 190, 220))
kanvas.save(out)
print("JADI", out, tw, th)
<<<AKHIR>>>

<<<BERKAS alat/buat-subtitle.py>>>
#!/usr/bin/env python3
"""buat-subtitle.py <jam-induk.json> <lebar> <tinggi> <keluar.ass> [posisi_y 0..1]

Subtitle dari jam kata Scribe (jam-induk.json potong-dialog.py): tiap kalimat (dipecah di . ? !) jadi satu baris tampil,
mulai 0,1 dtk sebelum kata pertama, selesai 0,35 dtk sesudah kata terakhir (tidak menimpa baris berikutnya).
Ejaan lisan Scribe dikembalikan ke ejaan naskah (gak -> nggak, taunya -> tahunya). Posisi bawah di area dada (bawaan 0,78 tinggi),
supaya tidak menutup wajah di close-up vertikal (aturan bersama 9 Nov 2026).
"""
import json, re, sys

jam, W, H, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
Y = float(sys.argv[5]) if len(sys.argv) > 5 else 0.78
EJA = {"gak": "nggak", "Gak": "Nggak", "taunya": "tahunya", "Ee": "Eh"}
baris = []
for g in json.load(open(jam)):
    cur = []
    for w, a, b in g["kata"]:
        cur.append((EJA.get(w.rstrip(".,?!"), w.rstrip(".,?!")) + w[len(w.rstrip(".,?!")):], a, b))
        if re.search(r"[.?!]$", w):
            baris.append(cur); cur = []
    if cur: baris.append(cur)
def ts(t):
    t = max(t, 0); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
ev = []
for i, b in enumerate(baris):
    s, e = b[0][1] - 0.10, b[-1][2] + 0.35
    if i + 1 < len(baris): e = min(e, baris[i + 1][0][1] - 0.12)
    teks = " ".join(x[0] for x in b)
    teks = teks[0].upper() + teks[1:]
    ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Drama,,0,0,0,,{{\\fad(120,160)}}{teks}")
fs = int(W * 0.046); mv = int(H * (1 - Y))
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Drama,Lato Semibold,{fs},&H00F5F5F5,&H000000FF,&H00101010,&H8C000000,0,0,0,0,100,100,0.5,0,1,{max(2, fs // 18)},{max(1, fs // 22)},2,{int(W * 0.09)},{int(W * 0.09)},{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(out, "w").write(hdr + "\n".join(ev) + "\n")
print(len(ev), "baris subtitle ->", out)
for x in ev: print(" ", x.split(",,", 1)[0].split(",")[1], x.rsplit("}", 1)[1])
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

<<<BERKAS templat/dialog.json>>>
{
 "_catatan": "SATU take untuk SEMUA kalimat episode. Tag [..] = SUBTEKS (siapa ke siapa, sedang merasa apa), dalam bahasa Inggris, pendek. Jangan pakai tag teriak/proyeksi ([shouting], [voice raised]). Teks kalimat ditulis persis naskah. audio_effects = jarak & ruang (jalan terbuka); jangan background_noise_id (latarnya ikut berhenti saat orang diam).",
 "model_id": "eleven_v4",
 "language_code": "id",
 "settings": {"stability": 0.5},
 "audio_effects": {"environment_id": "street", "distance": 0.2, "send_level": 0.3},
 "inputs": [
  {"voice_id": "{{VOICE_ID_TOKOH_B}}", "text": "[reading from his phone, not looking up yet] Atas nama... {{NAMA_A}}?"},
  {"voice_id": "{{VOICE_ID_TOKOH_A}}", "text": "[stunned, quiet] {{NAMA_B}}?"},
  {"voice_id": "{{VOICE_ID_TOKOH_B}}", "text": "[caught off guard, awkward small laugh] Eh... iya. Aku."},
  {"voice_id": "{{VOICE_ID_TOKOH_A}}", "text": "[flat, not looking at him] {{KALIMAT}}"},
  {"voice_id": "{{VOICE_ID_TOKOH_B}}", "text": "[small exhale, warm and honest, quiet] {{KALIMAT}}"}
 ]
}
<<<AKHIR>>>

<<<BERKAS templat/efek.json>>>
{
 "_catatan": "Jam = jam trek dialog-induk (dari potong-dialog.py). target_db = keras rata-rata lapisan (suasana -30..-46, kejadian -28..-34). Suara orang sekitar 10 dB di atas suasana. Tiap teks diakhiri 'No voices, no music.'",
 "panjang": 64.6,
 "lapisan": [
  {"nama": "kota", "teks": "Distant city traffic at night on a road, far away soft hum and an occasional car passing, very quiet. No voices, no music, no horns.", "dtk": 30, "loop": true, "mulai": 0.0, "target_db": -46},
  {"nama": "motor-datang", "teks": "A small underbone motorbike approaching from far down a road, getting closer, slowing down, light brake squeak, stopping, then the engine idling. No voices, no music.", "dtk": 8, "mulai": 0.8, "target_db": -34, "fade_in": 0.5},
  {"nama": "hujan-mulai", "teks": "A sudden tropical downpour starting abruptly at night on a corrugated tin roof: first a few heavy single drops, then within two seconds full heavy rain drumming on the roof and hissing on the asphalt. No thunder, no voices, no music.", "dtk": 8, "mulai": 15.5, "target_db": -34, "fade_in": 1.5, "fade_out_mulai": 23.6, "fade_out": 1.0},
  {"nama": "hujan-deras", "teks": "Steady heavy rain at night drumming on a corrugated tin roof right above, water pouring off the roof edge onto wet pavement. Even and continuous, no thunder, no voices, no music.", "dtk": 30, "loop": true, "mulai": 23.6, "target_db": -34, "fade_in": 1.0, "fade_out_mulai": 51.1, "fade_out": 2.0},
  {"nama": "langkah", "teks": "Three footsteps of wet sneakers walking through shallow rain puddles on pavement, each step a clear water splash, then he stops. No voices, no music, no rain.", "dtk": 2, "mulai": 17.2, "target_db": -28},
  {"nama": "duduk", "teks": "A person sitting down on a perforated metal bench at a bus stop, the metal bench creaks softly. No voices, no music.", "dtk": 2, "mulai": 22.9, "target_db": -36},
  {"nama": "tetes", "teks": "Only slow single water drips falling from the edge of a tin roof into small puddles after the rain has stopped, quiet wet night street. No rain, no voices, no music.", "dtk": 12, "mulai": 53.1, "target_db": -40, "fade_in": 1.0}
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

<<<BERKAS templat/gambar-still.txt>>>
Open and look at all the reference images in this folder first.

{{ACUAN_TEMPAT}} are photographs of the place: {{DESKRIPSI_TEMPAT_DENGAN_BENDA_DAN_LETAKNYA}}. Keep exactly that place, that time of day and that light.
{{ACUAN_TOKOH_A}} shows {{NAMA_A}}: {{DESKRIPSI_A_SINGKAT}}. {{KERING_ATAU_BASAH_A}}.
{{ACUAN_TOKOH_B}} shows {{NAMA_B}}: {{DESKRIPSI_B_SINGKAT}}. {{KERING_ATAU_BASAH_B}}.

acuan-tata.png is a simple 3D layout (from denah.py). It sets the exact camera position, lens and framing, and exactly where the two dummies are and how they are turned: the dummy in the {{WARNA_BAJU_A}} jacket is {{NAMA_A}} on the LEFT, the dummy in the {{WARNA_BAJU_B}} jacket is {{NAMA_B}} on the RIGHT.

Make one photograph named still-{{POSISI}}.png, vertical 9:16 portrait, with exactly the same camera position, angle, lens and framing as acuan-tata.png, both people exactly where the dummies are and the same size in the frame: {{AKSI_DIAM}}. {{JARAK: e.g. "close to each other but not touching, a small gap of about a hand's width between them"}}. Neither of them looks into the camera.

An ordinary unedited smartphone photo: real noise, real skin with pores, uneven real light. No text, no watermark, no brand logos.
<<<AKHIR>>>

<<<BERKAS templat/prompt-multishot.txt>>>
r34l1sm

subject_definitions:
<Subject 1> is {{NAMA_A}}, the {{DESKRIPSI_A: e.g. very pretty young Indonesian woman with light-tan sawo matang skin}} of <Picture 2>: {{WAJAH_A_SATU_TANDA_KHAS}}; {{BAJU_A}}. She sits on the LEFT, exactly as in <Picture 1>.
<Subject 2> is {{NAMA_B}}, the {{DESKRIPSI_B}} of <Picture 3>: {{WAJAH_B}}; {{BAJU_B}}. He sits on the RIGHT, exactly as in <Picture 1>.
<Subject 3> is {{TEMPAT}} of <Picture 1>, {{WAKTU_CUACA}}: {{BENDA_LATAR_BELAKANG_A}} behind her, {{BENDA_LATAR_BELAKANG_B}} behind him.
<Audio 1> is the complete finished soundtrack of this video: {{SUASANA}}, her voice and his voice taking turns. Use <Audio 1> exactly as it is. Speaker S1 is the voice of <Subject 1>. Speaker S2 is the voice of <Subject 2>.

summary:
[reference generation + audio reference] The target video is a {{DETIK}}-second dialogue scene in {{JUMLAH}} shots at {{TEMPAT_SINGKAT}}, every shot a close single of one person, the two sitting side by side as in <Picture 1>: {{RINGKAS_ISI_DIALOG}}.

retention_analysis:
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - her face from <Picture 2> with {{TANDA_KHAS_A}}, {{RAMBUT_A}}, {{BAJU_A_SINGKAT}}; seated on the left as in <Picture 1>.
<Subject 2> (appears in [Shot 2]): fully_preserved - his face from <Picture 3>, {{RAMBUT_B}}, {{BAJU_B_SINGKAT}}; seated on the right as in <Picture 1>.
<Subject 3> (appears in every shot): fully_preserved - {{BENDA_TEMPAT}} of <Picture 1>.
<Audio 1>: fully_copy - the whole soundtrack is kept exactly as recorded; each person's lips move only with their own words heard in it.

detailed_description:
Lip-sync: every word in <Audio 1> comes from the lips of the person whose voice it is, at that exact moment, with clear articulation, the jaw and lips moving on every syllable; when a voice stops, those lips close. Everyone who is listening keeps their lips closed.
The target video is ordinary vertical 9:16 phone footage at {{TEMPAT_SINGKAT}} of <Picture 1>, the phone held still in each shot, natural colours, real everyday skin with fine pores. Everything moves naturally at real-life speed. Each shot is a clean hard cut to a medium close-up of one person, seen from the front, from the chest up. The two of them sit side by side exactly as in <Picture 1>, {{NAMA_A}} on the left and {{NAMA_B}} on the right, bodies facing forward; she turns her head toward the right side of the frame to look at him, he turns his head toward the left side of the frame to look at her; both look away from the camera.
[Shot 1] A medium close-up of <Subject 1>, {{LATAR_A}} soft behind her, her head turned toward the right side of the frame. From {{A1}} to {{B1}} seconds <Subject 1> (S1), {{SUBTEKS_1}}, says the words heard in <Audio 1>, her lips and jaw moving on every syllable: <d>[Indonesian] {{KALIMAT_1}}</d> Then her lips close.
[Shot 2] At 00:0{{CUT_2}} the shot cuts to a medium close-up of <Subject 2>, {{LATAR_B}} soft behind him, his head turned toward the left side of the frame. {{AKSI_DI_JEDA_SEBELUM_BICARA}}. From {{A2}} to {{B2}} seconds <Subject 2> (S2), {{SUBTEKS_2}}, says the words heard in <Audio 1>, his lips and jaw moving on every syllable: <d>[Indonesian] {{KALIMAT_2}}</d> Then his lips close.
[Shot 3] At 00:{{CUT_3}} the shot cuts back to the medium close-up of <Subject 1>. {{REAKSI_DIAM: e.g. Her lips stay closed; a small smile starts at the corners of her mouth.}}

overall_soundscape:
Exactly the sound of <Audio 1>: {{SUASANA}}, her voice and his voice.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/prompt-shot-jauh.txt>>>
r34l1sm

subject_definitions:
<Subject 1> is {{NAMA}}, the {{DESKRIPSI}} of <Picture 2>: {{WAJAH}}; {{BAJU}}.
<Subject 2> is {{TEMPAT}} of <Picture 1>, {{WAKTU_CUACA}}: {{BENDA_DAN_LETAKNYA}}.
<Audio 1> is the complete finished soundtrack of this video: {{BUNYI_URUT_DENGAN_JAMNYA}}. Use <Audio 1> exactly as it is; every action happens exactly when it is heard.

summary:
[reference generation + audio reference] The target video is one {{DETIK}}-second wide shot of {{TEMPAT_SINGKAT}}: {{AKSI_TANPA_DIALOG}}.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - the identity and the outfit of <Picture 2>.
<Subject 2> (appears in [Shot 1]): fully_preserved - {{BENDA_TEMPAT}} of <Picture 1>, all staying where they are.
<Audio 1>: fully_copy - the whole soundtrack is kept exactly as recorded.

detailed_description:
The target video is an ordinary vertical 9:16 phone video recorded from {{POSISI_KAMERA}}, whose first frame is exactly the photograph <Picture 1>, with {{SIAPA_DAN_BENDA}} exactly where they are in it. The phone is held still, so the frame stays exactly the same from the first frame to the last frame. Everything moves naturally at real-life speed. {{NADA_WARNA_DAN_CUACA_DITULIS_SEBAGAI_BENDA}}.
[Shot 1] (0 to {{DETIK}} seconds) {{AKSI_PER_DETIK: e.g. At 0.6 seconds ...; From 1.0 seconds ...}}. {{TOKOH}} looks {{ARAH}}, away from the camera, until the last frame.

overall_soundscape:
Exactly the sound of <Audio 1>: {{BUNYI_RINGKAS}}.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/fr-wajah.txt>>>
subject_definitions:
<Picture 1> is the face of {{NAMA}}, a {{DESKRIPSI: e.g. young Indonesian man with brown skin, a lean Southeast Asian face, dark brown eyes, a thin moustache and short stubble, short messy black hair}}. {{BAJU_SINGKAT}}.
<Subject 1> is {{NAMA}}: face <Picture 1>.

summary:
[reference generation] A tight live-action shot of {{NAMA}}'s head and shoulders at {{TEMPAT}}.

retention_analysis:
<Subject 1>: fully_preserved - the exact face of <Picture 1>, real human proportions, a real person.

detailed_description:
Real live-action footage on a phone camera, {{CAHAYA_TEMPAT}}, true natural colours, fine sensor grain. The face is sharp and clearly defined in every frame: clear eyes, defined eyebrows, nose and lips, real skin with fine pores; the face always keeps the exact features of <Picture 1>, and the expression and mouth follow the original video.

overall_soundscape:
The original sound of the video.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/edl.json>>>
[
 [0.00, 4.70, "pasca/c01-drone.mp4", 0.00],
 [4.70, 11.70, "pasca/c02-motor-fr.mp4", 0.10],
 [11.70, 15.20, "pasca/c03-nadia.mp4", 0.40],
 [15.20, 29.30, "pasca/b1-bangku.mp4", 0.00],
 [29.30, 43.00, "pasca/b2-bangku.mp4", 0.10],
 [43.00, 49.50, "pasca/c10-berdiri-fr.mp4", 0.20],
 [49.50, 55.40, "pasca/c11-helm.mp4", 0.20],
 [55.40, 60.20, "pasca/c12-drone.mp4", 2.50]
]
<<<AKHIR>>>

