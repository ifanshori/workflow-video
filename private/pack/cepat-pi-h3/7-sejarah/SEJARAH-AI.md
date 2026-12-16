> **BACA SEMUA SAMPAI SELESAI, sampai baris terakhir, sebelum melakukan apa pun.** Banyak agen berhenti membaca di tengah
> lalu melewatkan aturan penting yang ada di bagian akhir dan di lampiran. Jangan mulai kerja sebelum seluruh berkas terbaca.
>
> **VERSI CEPAT (mesin pi-H3 2 langkah).** Paket ini punya versi KUALITAS untuk resep yang sama di folder `kualitas-prism/`
> (mesin PRISM 8 langkah, lebih lambat). SEBELUM menyewa pod, beri tahu pemilik versi
> mana yang sedang dipakai dan tanyakan apakah ia mau tetap memakai versi ini. Kalau ia memilih versi kualitas: berhenti, minta
> ia memasukkan berkas .md dari folder itu, dan jangan mencampur skrip dua versi di folder kerja yang sama.

# SEJARAH AI: Shorts sejarah dan profil tokoh, paket satu berkas (Paket Komplit AI · v1.2 · November 2026)

> **Untuk kamu yang membeli:** buka agen AI-mu di laptop (Claude Code di terminal atau di aplikasi Claude Desktop Mac/Windows,
> pilih **Code**, bukan Chat; atau Codex, Antigravity, atau agen lain yang bisa membaca berkas dan menjalankan perintah terminal),
> masukkan berkas ini ke jendelanya, lalu ketik:
> **"Baca berkas ini sampai habis, lalu bantu aku bikin Short sejarah AI pertamaku."**
> Selebihnya agen yang memandu. Kamu cukup memilih topik, menjawab pertanyaannya, memasukkan kunci akunmu sendiri, dan menilai hasilnya.

Resep ini membuat **video vertikal 9:16 berdurasi ±1,5-2 menit** (YouTube Shorts, Reels, TikTok) dengan narator, klip AI
MiniMax H3 per kalimat, kartu fakta, peta animasi, dan subtitle karaoke. Dua jenis video:

- **(a) Peristiwa sejarah per tanggal** ("Hari ini, 28 Oktober 1928, ...").
- **(b) Profil tokoh dari berita yang sedang ramai** ("Siapa sebenarnya ...?"): tokoh nyata hanya tampil **dari belakang**
  atau dengan **wajah fiktif**; foto arsip domain publik boleh dipakai di 3 detik pertama, dengan kredit.

Mesinnya diambil dari produksi sungguhan Paket Komplit AI (November 2026), lalu ditulis ulang supaya jalan di laptop dan akunmu sendiri.
Angka dari seri yang sama (alur yang sama; mesin klip video-video ini mesin lama, bukan pi-H3, dan setelan mix-nya sedikit berbeda dari versi paket):
- Short profil seorang kepala daerah yang sedang ramai: **231 ribu view** di YouTube (19 Nov 2026).
- Short cerita tokoh dari berita ramai (perkara hukum yang sedang berjalan): **220.828 view** di Facebook (11 Nov 2026).
- Pembanding jujur: empat video sejarah per tanggal (61-70 dtk) di halaman yang sama hanya 41-247 view.
  Topik ramai menang jauh; bagian mana yang paling berperan (topik, hook, panjang, peta) belum terpisah.

**Yang baru di v1.2** (26 Nov 2026):
- Mesin klip diganti total ke **pi-H3 2 langkah**: UNET `minimax_h3_ref2va_pruned_int8_convrot` (Comfy-Org) + adapter
  `pi_h3_2step_adapter` (Lakonik) + `pi-Flow Scheduler` 2 langkah. Molmo2, BlockSparseAttention, ukuran, dan frame tetap.
  Terukur pada satu klip uji (s04, 0,9 MP, 192 frame) di vast RTX 5090 32 GB: **37,0 dtk** GPU; mesin v1.1 di pod yang sama 94,5 dtk.
- PRISM, jadwal beta57, dan RES4LYF tidak dipakai lagi. `pasang-pod.sh` memasang node ComfyUI-piFlow (@4355cc4) dan
  `requirements-molmo.txt` Molmo2, lalu memeriksa ukuran byte UNET dan adapter.
- Batas aman ukuran ≤1,5 MP (resep ini 0,9 MP). pi-H3 kadang membingkai tokoh lebih dekat: cek render pertama (§10, §11).
- Mesin v1.2 baru diuji per klip (graf langsung ke ComfyUI, seed dan bahan sama). Satu Short utuh lewat paket ini belum
  dibuat dengan mesin baru; angka waktu per Short di §2 masih perkiraan.

**Yang baru di v1.1** (hasil uji penuh resep v1.0 pada satu profil tokoh, sampai video jadi, Nov 2026):
- Fakta: cek **per kalimat naskah** sebelum suara, dengan kutipan dari dua sumber yang benar-benar memuat klaimnya
  (`alat/cek-sumber.py`). Di uji, satu kalimat lolos padahal sumber keduanya tidak memuat klaim itu.
- `kirim.py --cek`/`pasang-pod.sh` membaca daftar pilihan ComfyUI dalam bentuk lama dan bentuk COMBO baru; pod yang tidak
  persis resep ditolak dengan pesan jelas.
- Musik dibuat video + 18 dtk dan ujungnya diperiksa (v1.0: lagu memudar ke senyap di kartu akhir).
- `rantai.sh` mengenali klip dari namanya: ganti plat ATAU prompt saja, seed tetap; versi lama tidak ditimpa.
- Label peta tidak terpotong; kartu akhir lebih lama (5,5 dtk) dan kreditnya lebih besar; snapshot membersihkan cache-nya.
- Alat memilih narator (`suara.py cari/dengar/tambah/audisi`), ukuran naskah dalam detik, aturan pendapat "dua kubu",
  jenis lisensi foto Commons, dan angka terukur baru di §2.

---

## 0. UNTUK AGEN AI: baca bagian ini dulu

Kamu membantu pemilik laptop ini membuat Short sejarah/profil tokoh:
topik → riset fakta (`SUMBER.md`) → naskah → cek fakta per kalimat → suara narator (ElevenLabs) + cap waktu kata (Scribe) → musik → daftar klip +
plat lokasi + acuan tokoh dari belakang (Codex/Nano Banana) → klip MiniMax H3 (pi-H3 2 langkah) di pod GPU sewaan → cek klip → peta + foto arsip →
rakit HyperFrames di laptop → mix → kirim.

1. **Baca seluruh berkas sampai baris terakhir sebelum melakukan apa pun.** Aturan penting tersebar (terutama §1, §10, §17);
   yang terlewat baru ketahuan sesudah GPU dibayar.
2. **Bongkar lampiran** (bagian terakhir, di antara `<<<BERKAS jalur>>>` dan `<<<AKHIR>>>`). Tanyakan folder proyeknya
   (usul: `~/sejarah-ai/<judul-video>`), lalu jalankan pembongkar §19. Satu video = satu folder.
3. **Kerjakan fase demi fase (§4-§16), berurutan.** Tunjukkan hasil tiap fase dan minta pemilik menilai sebelum lanjut.
   Kalau ragu maksud pemilik, tanya **satu** pertanyaan pendek dengan pilihan; jangan menebak dengan usulan panjang.
4. **Kunci dan kata sandi:** pemilik menyimpannya sendiri (`~/.elevenlabs_key`, `~/.vast_api_key`, atau variabel lingkungan).
   Jangan pernah menampilkan, mencetak, mengulang, atau menulis isi kunci ke log atau berkas proyek.
5. **Yang berbayar selalu minta izin dulu**, dengan perkiraan biayanya (pod GPU, suara, musik, gambar di luar langganan).
   Satu versi saja; jangan membuat dua-tiga varian "untuk dibandingkan". Pod yang sudah tidak dipakai: **hancurkan lewat
   `alat/vast.py hapus`** sesudah pemilik setuju (dimatikan saja tidak cukup; disk tetap ditagih).
6. **Satu dulu, baru banyak.** Render satu klip, periksa, baru sisanya. Skrip berhenti di galat pertama; jangan diakali.
7. **Periksa hasil sendiri sebelum melapor**, dengan ukuran (lembar frame, durasi, LUFS, snapshot). Kalau kamu tidak bisa
   mendengar audio, katakan begitu. Laporkan apa adanya: angka yang kamu ukur, klaim dokumen, dan dugaanmu dipisah jelas.
8. **Versi baru = nama berkas baru** (`-v2`, `-v3`). Jangan menimpa hasil yang sudah dilihat pemilik.
9. **Proses panjang di latar** (`setsid nohup ... &`): selalu pasang penunggu yang benar-benar selesai saat proses selesai
   (tunggu PID dari `kerja/*.pid` atau baris `SELESAI` di log), uji perintah tunggunya sekali, dan kabari pemilik begitu selesai.
   Jangan `pkill -f <pola umum>`; matikan proses lewat PID yang ditulis skrip.
10. **Patuhi §1.** Kalau pemilik meminta sesuatu yang melanggarnya, jelaskan singkat dan tawarkan versi yang sesuai.

## 1. Aturan isi dan lisensi (wajib)

### Isi
Resep ini memang membahas **tokoh dan peristiwa nyata**. Karena itu aturannya lebih ketat dari resep tokoh rekaan:

- **Fakta:** setiap fakta di naskah punya **minimal dua sumber** di `SUMBER.md`, dengan kutipan verbatim dari MASING-MASING
  sumber, sebelum naskah ditulis. Sesudah naskah jadi dan **sebelum suara direkam**, tiap kalimat dicek lagi: kedua kutipannya
  benar-benar memuat klaim itu (angka, jabatan, kata kerja), lewat `alat/cek-sumber.py` (§5). Yang cuma satu sumber, spekulasi
  media, atau angka yang tidak cocok: tidak masuk. **Dilarang hoaks dan klaim spekulatif.**
- **Pendapat:** pendapat satu pihak (pendukung, penolak, pengamat) boleh dari satu media, asal ditulis sebagai pendapat dan
  medianya disebut ("..., kata X kepada <media>"). Fakta di dalam pendapat itu tetap butuh dua sumber.
- **Perkara hukum yang masih berjalan:** tulis "diduga", "ditetapkan tersangka", "menurut penyidik", "belum ada putusan".
  Jangan menyatakan bersalah. Jangan menulis motif yang belum dijelaskan pihak berwenang. Kalau tanggapan pihak tokoh belum ada,
  sebutkan "belum ada tanggapan". Tuduhan lama ditulis sebagai tuduhan beserta hasilnya. Kritik ditulis atas nama pengkritiknya.
- **Wajah tokoh nyata:** tidak pernah dibuat AI. Tokoh nyata tampil **dari belakang** (rambut, postur, busana mirip) atau sebagai
  sosok dengan **wajah fiktif** yang jelas berbeda. Acuan tokoh dibuat dari **deskripsi teks**, bukan dari fotonya.
- **Foto asli:** hanya foto arsip **domain publik / CC0** (Wikimedia Commons), hanya di hook 0-3 dtk (atau untuk kerumunan nyata),
  dengan kredit di kartu akhir dan caption. Foto asli **tidak pernah** dijadikan acuan ke Codex/Nano Banana atau ke H3.
  Templat domain publik khusus Indonesia (mis. PD-IDGov) berarti domain publik di Indonesia saja; `foto-commons.py` mencatat jenisnya
  dan memberi peringatan, pemilik yang memutuskan.
- **Suara:** hanya narator dari Voice Library atau Voice Design ElevenLabs. Suara tokoh nyata **tidak diklon**. Ucapan tokoh
  dijadikan kalimat tidak langsung ("Katanya, ...").
- **Tanpa adegan kekerasan** yang melibatkan tokoh nyata (dipukul, ditangkap paksa, berdarah). Kerusuhan/peristiwa keras
  digambarkan lewat tempat sesudah kejadian (jalan kosong, puing), bukan lewat orang.
- **Label AI menyala** saat posting, dan kartu akhir menulis "adegan lain dramatisasi AI, bukan rekaman asli". Video AI tidak
  boleh disamarkan sebagai rekaman asli.
- Tanpa SARA, fitnah, ujaran kebencian, konten seksual, atau anak di bawah umur sebagai tokoh.

### Lisensi
**MiniMax H3** dipakai di bawah *MiniMax H3 Community License Agreement*
(https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE). Ringkasan (bukan nasihat hukum; teks lisensinya yang berlaku):
- Lokasi pod GPU bebas, di negara mana pun (termasuk AS dan Eropa). Pilih penawaran termurah dengan internet cepat.
- Komersial boleh selama omzet di bawah 20 juta dolar AS per tahun. Produk komersial menampilkan tulisan **"MiniMax H3"**
  (cukup di caption). Hasil video milik pembuatnya; pembuat juga yang bertanggung jawab atas isinya. Berkas ini tidak membagikan bobot model.
  NOTICE: *"MiniMax H3 is licensed under the MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax. All Rights Reserved."*

| komponen | sumber | lisensi |
|---|---|---|
| minimax_h3_ref2va_pruned_int8_convrot (UNET) + VAE video/audio | huggingface.co/Comfy-Org/MiniMax-H3 | MiniMax H3 Community License |
| pi-H3 2 langkah (adapter `pi_h3_2step_adapter`) | huggingface.co/Lakonik/pi-H3 | MiniMax H3 Community License (turunan model H3) |
| ComfyUI-piFlow (node adapter + pi-Flow Scheduler) | github.com/Lakonik/ComfyUI-piFlow | Apache-2.0 |
| Molmo2-8B H3 encoder | huggingface.co/Alissonerdx/Molmo2-8B-Minimax-H3 | Apache-2.0 |
| RIFE 4.7 (opsional, 60 fps) | github.com/Fannovel16/ComfyUI-Frame-Interpolation | lihat repo |
| DLSS5 (opsional) | github.com/Konohamaru04/ComfyUI-NVIDIA-DLSS-Frame-Interpolation | build komunitas, bukan rilis resmi NVIDIA |
| HyperFrames (perender HTML → video) | npm `hyperframes`, github.com/heygen-com/hyperframes | Apache-2.0 |
| GSAP (animasi) | cdn.jsdelivr.net/npm/gsap | GSAP Standard "no charge" License |
| League Gothic, Oswald | Google Fonts (dibawa HyperFrames) | SIL Open Font License |
| Data peta Natural Earth | naturalearthdata.com | domain publik |
| Foto arsip | Wikimedia Commons | hanya domain publik/CC0 (CC BY hanya dengan kredit) |
| Musik | ElevenLabs Music, Mixkit, atau Suno akunmu sendiri | mengikuti paketmu / Mixkit Stock Music Free License |

Lagu terkenal dari YouTube/Spotify **jangan** dipakai: kena klaim hak cipta.

## 2. Yang dibutuhkan

**Di laptop** (macOS, Linux, atau Windows dengan WSL): agen AI, **Python 3.10+**, **ffmpeg**, **Node.js 18+** (untuk
`npx hyperframes@0.8.221`; render pertama mengunduh Chromium sendiri), OpenSSH, curl. Codex CLI hanya kalau gambar dibuat lewat Codex.
Agen: periksa satu per satu (`python3 --version`, `ffmpeg -version`, `node -v`, `ssh -V`, `curl --version`) dan bantu pasang yang belum ada.

**Akun** (perkiraan November 2026, cek halaman resminya):

| akun | untuk | perkiraan |
|---|---|---|
| satu langganan agen AI | menjalankan langkah-langkah ini | ±$20/bulan |
| Codex **atau** Nano Banana (aplikasi Gemini) | ±15-18 plat lokasi + 1-2 acuan tokoh per video | ikut langganan yang ada |
| ElevenLabs berbayar | narasi eleven_v4, Scribe (cap waktu kata), Music | paket Creator mulai $22/bulan; pastikan memuat eleven_v4 dan Music |
| vast.ai | pod RTX 5090 32 GB, RAM ≥40 GB, disk ≥150 GB | ±$0,4-1,4/jam, bayar sesuai pakai |
| (opsional) Suno milikmu | pengganti ElevenLabs Music | sesuai paketmu |

**Biaya dan waktu satu Short** (yang terukur dari produksi, sisanya ditulis apa adanya):
- **GPU render klip (mesin v1.2, pi-H3 2 langkah):** **37,0 dtk** untuk satu klip 8 dtk (klip uji s04: 0,9 MP, 192 frame,
  plat + acuan dari belakang, seed 9404) di vast RTX 5090 32 GB, uji kami 26 Nov 2026. Graf v1.1 (PRISM, beta57 8 langkah) di pod
  yang sama: 94,5 dtk. **Terukur di produksi** (26 Nov 2026, satu Short 14 klip, 0,9 MP, 192 frame, 1 plat + paling banyak
  1 acuan dari belakang, RTX 5090): **35-39 dtk per klip**, jadi satu Short ±14-16 klip ≈ **±9-10 menit GPU murni**, ditambah
  klip yang diulang dan pemasangan pod pertama (uji pod 26 Nov: ±5 menit, model ±21 GB diunduh 107 MiB/dtk).
  Di Short yang sama: 14 dari 14 klip berbingkai sama dengan plat (tidak lebih rapat); 1 klip close-up benda (piala + bola)
  kameranya bergeser pelan ke samping, klip lebar dan statis lain diam. Cek bingkai tetap wajib (§10).
- **Render HyperFrames:** video 96 dtk = 1 mnt 54 dtk di PC produksi dengan GPU kelas GTX 1660; video 122 dtk = 3 mnt 44 dtk di PC
  yang sama saat sedang sibuk (uji Nov 2026). Laptop tanpa GPU: belum terukur.
- **Musik Suno** (kalau pakai Suno): ±$0,12 per permintaan (2 varian) lewat penyedia API yang kami pakai; harga akunmu bisa beda.
- **ElevenLabs** (uji Nov 2026, paket Creator): narasi eleven_v4 dari `vo.txt` 2.314 huruf (termasuk tag) = **1.018 kredit**.
  Scribe tidak menambah hitungan karakter. Dua lagu Music (124 dtk + 140 dtk) paling banyak ±4.175 kredit (batas atas; kuncinya
  dipakai bersama sesi lain).
- **Waktu agen:** uji Nov 2026: ±2 jam dari membongkar berkas sampai video jadi, termasuk riset 28 menit (subagen, 140 pemanggilan
  alat, ±309 ribu token) dan ±50 menit menunggu antrean pod yang dipakai bersama. Di pod sendiri antrean itu tidak ada (dugaan).

## 3. Bentuk video yang dihasilkan

| bagian | isi | aturan |
|---|---|---|
| 0-3 dtk | foto arsip tokoh/peristiwa (domain publik) + kartu hook | baris pertama hook sudah terlihat di frame 0; subtitle disembunyikan selama foto |
| ±3-10 dtk | kartu hook berlanjut (2-4 baris muncul bergantian) | hook = pertanyaan kontras yang menyebut ujung cerita |
| isi | satu klip H3 8 dtk per kalimat narasi, push-in pelan, larut 0,4 dtk | **tiap klip punya plat lokasi sendiri, tiap klip tampil sekali**, tidak ada klip dari video lain |
| isi | kartu fakta (label kecil kuning + isi besar) di sepertiga atas | **satu lapisan teks pada satu waktu**: kartu fakta tidak bertumpuk dengan hook/peta/penutup |
| opsional | peta animasi (rute/kumpul) dari data Natural Earth | peta menggantikan kartu fakta di segmennya |
| akhir narasi | pertanyaan penutup dua kubu | memancing komentar |
| 5,5 dtk terakhir | kartu akhir: tanggal, judul, (nama serimu), kredit foto + "dramatisasi AI" (32 px, ≤ ±20 kata; sumber lengkap di caption) | dimulai ±0,4 dtk sesudah kata terakhir |
| sepanjang video | subtitle karaoke (top 1480 px), kata kunci membesar | dari jam kata Scribe |
| audio | narasi + musik 0,1 tanpa peredaman, -14 LUFS | musik tidak boleh berhenti sebelum video selesai |

Kanvas 1080×1920, klip H3 736×1280 24 fps (dirender 0,9 MP, diperbesar HyperFrames). Video profil yang tayang dirender
**24 fps dari klip mentah**, tanpa DLSS/RIFE; 60 fps (§15) opsional.

## 4. Fase 1: Topik dan riset (`SUMBER.md`)

1. **Pilih topik bersama pemilik.** Tawarkan 2-4 pilihan dari berita HARI INI (cari dengan alat pencarian web agenmu), lalu
   tunggu pilihannya. Yang terbukti ramai (dugaan dari tiga contoh, belum diuji terkendali): **tokoh + isu panas + dua kubu
   pro-kontra yang jelas + satu momen emosional** ("dikhianati", "cium tangan", "detik-detik"). Yang sepi: klarifikasi/minta maaf
   tanpa konflik, dan ringkasan data. Untuk jenis (a), cari peristiwa yang tanggalnya hari ini atau minggu ini.
   Penonton seri kami (YouTube, Nov 2026): 76% laki-laki, ±40% berumur 55+, hampir semua menonton di HP dari umpan Shorts.
2. **Riset** (kalau agenmu bisa, serahkan ke subagen supaya isi halaman tidak memenuhi percakapan): isi `templat/SUMBER.md` →
   `SUMBER.md`, mulai dari daftar pertanyaan riset di templat itu. Tiap fakta: **satu kutipan verbatim pendek per sumber** (kutipan
   sumber 2 diambil dari halaman sumber 2 sendiri), dua sumber, tanggal, tandai `utuh` (kutipan dicocokkan dengan teks mentah
   halamannya), `utuh*` (lewat alat peringkas, belum dihitung) atau `potongan` (belum dihitung).
   Fakta yang sumbernya bertentangan: pilih bentuk paling aman ("tahun 1952" kalau tanggalnya beda-beda).
   Pendapat satu pihak dicatat di tabel "Pendapat" (satu media cukup, lihat §1). Subagen riset bisa salah menaruh kutipan:
   di uji, satu baris riset mencantumkan dua sumber padahal hanya satu yang memuat klaimnya. Karena itu ada §5 langkah cek.
3. Isi bagian **"Jangan dimasukkan"** dan **"CEK ULANG SEBELUM TAYANG"** (status yang bisa berubah dalam hitungan hari).
4. Tunjukkan `SUMBER.md` ke pemilik.

## 5. Fase 2: Naskah

Ikuti `templat/naskah.md` (aturan kalimat, aturan perkara hukum, kerangka (a) dan (b), contoh naskah Sumpah Pemuda).
- Ukuran: **narasi 92-115 dtk** (kata pertama sampai kata terakhir; `kata.py` mencetaknya). `naskah.txt` ditulis dengan ANGKA
  ("8 Juni 1921"), `vo.txt` dengan kata. Perkiraan dari uji Nov 2026 (satu sampel: 226 kata naskah.txt = 275 kata lisan = 117,6 dtk):
  **±177-221 kata naskah.txt**, atau detik ≈ kata naskah.txt / 1,92.
- Kalimat pertama hook pertanyaan kontras; kalimat terakhir pertanyaan ke penonton + "Tulis di komentar."
- Bahasa tutur, kalimat utuh dan pendek, jabatan lengkap, kutipan jadi kalimat tidak langsung.
- Kedua kubu: fakta tetap dua sumber; pendapat satu pihak boleh satu media asal disebut ("menurut X, dikutip <media>"). Kubu yang
  tidak punya sumber yang bisa disebut cukup muncul umum di pertanyaan penutup.
- Simpan `suara/naskah.txt` (polos, dengan angka) dan tulis draf `caption.md` dari `templat/caption.md` sekalian.
- **Cek fakta per kalimat (wajib, sebelum suara):** isi tabel "Cek naskah per kalimat" di `SUMBER.md` (satu baris per klaim).
  Untuk tiap baris, buka lagi halaman KEDUA sumbernya, cari kutipannya di teks mentah (bukan ringkasan alat), dan periksa bahwa
  kutipan itu memuat angka, jabatan, dan kata kerjanya. Lalu:
  `python3 alat/cek-sumber.py SUMBER.md suara/naskah.txt --baca`
  Skrip memeriksa bentuknya (kalimat tercatat, dua sumber berbeda, angka ada di dua kutipan, pendapat menyebut medianya); makna
  tetap dibaca agen. Kalimat yang gagal: **ubah jadi versi yang didukung dua sumber, atau buang**. Contoh nyata dari uji:
  "Sesudah enam jenderal diculik dan dibunuh, dia mengambil alih komando Angkatan Darat" lolos ke video, padahal sumber kedua hanya
  menulis "six military officers" (perwira, bukan jenderal) dan tidak menyebut komando. Versi yang didukung dua sumber:
  "Sesudah enam perwira Angkatan Darat diculik dan dibunuh, dia memimpin pasukan melawan gerakan itu."
- Tunjukkan naskah + hasil cek ke pemilik dan minta persetujuan. Kalimat yang berubah sesudah ini: cek ulang dulu.

## 6. Fase 3: Suara narator (dibuat DULU, sebelum gambar dan GPU)

1. **Pilih satu suara** di ElevenLabs (Voice Library, filter bahasa Indonesia; atau Voice Design). Kriteria yang dipakai seri kami:
   **laki-laki dewasa, suara berat dan tenang, bertutur seperti orang bercerita (bukan penyiar berita yang tergesa), pelafalan
   Indonesia natural, tempo ±2 kata/dtk.** Jangan suara tokoh nyata, artis, atau klon siapa pun. Catat `voice_id` di `RESEP.md`.
   Pakai suara yang sama untuk semua video seri supaya dikenali penonton. Cukup satu pilihan; tanpa audisi panjang.
   Lewat agen (akun baru biasanya belum punya suara berbahasa Indonesia):
   `python3 alat/suara.py cari --bahasa id --gender male --kata storyteller` (daftar bernomor, gratis) →
   `python3 alat/suara.py dengar 2 5 9` (contoh suara bawaan ke `suara/audisi/`, gratis; **pemilik yang mendengarkan**) →
   `python3 alat/suara.py tambah 5` (masuk ke akun pemilik, mencetak `voice_id`) → kalau masih ragu, `python3 alat/suara.py audisi
   <voice_id>` (paragraf pertama vo.txt, berbayar kecil, paling banyak 2-3 calon). Suara yang sudah ada di akun:
   `python3 alat/suara.py daftar --bahasa id`. Subperintah ini belum diuji dengan API asli; kalau ditolak, pakai situsnya
   (Voices → Explore → bahasa Indonesia → Add to my voices).
2. **Tulis `suara/vo.txt`** dari naskah (contoh `templat/vo.txt`): tag ekspresi bahasa Inggris di depan kalimat
   (`[serious, intrigued documentary narrator]`, `[storyteller]`, `[curious]`, `[measured]`, `[pause]`, `[long pause]`,
   `[slow, reflective]`, `[direct, inviting the viewer]`), paragraf per bab, **angka ditulis sebagai kata**.
   Jangan memakai `[slowly, solemn]` + "..." di tiap kalimat: terukur membuat jeda seragam dan kaku.
3. `python3 alat/suara.py <voice_id> suara/vo.txt suara/vo.mp3` (berbayar, minta izin; uji: 2.314 huruf = 1.018 kredit).
   Setelan terukur: `eleven_v4`, stability 0,35.
   Hasil `vo.mp3` sudah diberi hening 0,6 dtk di depan.
4. `python3 alat/kata.py suara/vo.mp3 suara/naskah.txt` → `suara/kata.json` (jam per kata). Baca laporannya: kata HILANG = ulangi
   take; kata yang Scribe tulis lain (nama orang/tempat, angka) dicatat untuk `ganti_kata` di film.json; tempo, jeda, dan panjang
   narasi (92-115 dtk). Catat "kata terakhir selesai" dan `total` yang dicetak (dipakai §7 dan §14).
5. Minta pemilik **mendengar** `vo.mp3`. Revisi hanya kalau pemilik minta atau ada kata hilang.

## 7. Fase 4: Musik (lagu BARU tiap video)

Lagu dibuat **lebih panjang dari video: total + 18 dtk** (total = kata terakhir selesai + 5,9 dtk; `kata.py` mencetaknya). Lagu
buatan AI memudar di ±10 dtk terakhirnya walau gaya-nya menulis "no fade out" (terukur: lagu 124,2 dtk untuk video 122,2 dtk mulai
turun di dtk 113 dan hampir senyap di kartu akhir; lagu 140 dtk untuk video yang sama baru turun di dtk 133). `mix.sh` memotong
lagu di akhir video dan memberi fade 2 dtk sendiri.
- **ElevenLabs Music** (berbayar, minta izin): tulis `musik/gaya.txt` per video (contoh `templat/musik-gaya.txt`: instrumen,
  tempo, suasana, "no vocals", "plays continuously ... no fade out"), lalu
  `python3 alat/musik.py musik/gaya.txt <total> musik/musik.mp3` (skrip sendiri meminta total + 18 dtk). Skrip memeriksa bagian
  yang dipakai video: **ujung 5 dtk sebelum video selesai tidak boleh meredup** (kalau meredup: DITOLAK, buat lagi dengan nama
  baru), bagian sepi di tengah diberi PERINGATAN.
  Sesuaikan nuansa dengan tokoh/daerahnya (contoh dari seri kami: profil tokoh Sunda pakai degung kacapi suling; orkestra ditolak
  pemilik karena "kurang sunda").
- **Mixkit** (gratis): mixkit.co/free-stock-music, unduh mp3 instrumental ke `musik/musik.mp3`, catat judul + tautannya.
- **Suno akun pemilik sendiri**: buat instrumental, unduh ke `musik/musik.mp3`.
- Lagu dari mana pun: periksa dulu `python3 alat/musik.py --cek musik/musik.mp3 <total>` (gratis).
Jangan memakai ulang lagu video sebelumnya (penonton seri kami langsung mengenalinya).

## 8. Fase 5: Daftar klip, plat lokasi, acuan tokoh

1. **Daftar klip** `klip/shot.tsv` (dari `templat/shot.tsv`): satu baris per kalimat narasi (±15-18 klip untuk ±100 dtk):
   `nama · plat · acuan · seed · isi`. Klip pertama mulai sesudah foto hook. **Setiap baris punya plat sendiri**
   (`bangun-film.py` menolak plat yang dipakai dua kali). Seed berurutan (9401, 9402, ...).
2. **Isi tiap klip** (aturan dari klip yang gagal di produksi):
   - Tempat kosong dengan gerak alam (angin, bendera, bayangan awan, kertas tertiup, kabut pagi yang memang diminta) atau
     **satu** orang dekat dengan **satu** aksi jelas. Shot lebar berisi banyak orang kecil berjalan = slop (muncul lalu hilang).
   - Tokoh nyata: **dari belakang, kepala lurus ke depan**, kamera tepat di belakangnya (menoleh = pipi/wajah samping terlihat).
   - Tanpa kerumunan frontal lebih dari 6 wajah, tanpa barisan identik; kerumunan nyata → foto arsip.
   - Tidak ada benda yang bergerak sendiri: bendera naik → ada orang yang menarik talinya. Bendera Indonesia: merah di atas.
   - Atribut yang dihitung penonton (bintang pangkat, jumlah orang) mengikuti **gambar acuan**, bukan kalimat prompt:
     buat acuan terpisah per tingkat dan periksa di frame.
3. **Plat** (`templat/gambar-plat.txt`): satu prompt per plat di `plat/p/<plat>.txt`. Sebut zaman, tempat, cahaya, isi, "no people",
   "no readable text ... no watermark". Plat = `<Picture 1>` klip itu.
4. **Acuan tokoh dari belakang** (`templat/gambar-tokoh-belakang.txt`) di `acuan/p/<nama>.txt`: **ditulis dari deskripsi**
   (umur, postur, rambut, busana yang mirip), "seen strictly from behind ... face is not visible at all". Tokoh muda dan tua =
   dua acuan. Orang Indonesia ditulis eksplisit: **"Indonesian ... brown Southeast Asian skin, short black hair"**.
   Busana yang tepat budaya: "plain black velvet peci, dark Western suit" (tanpa itu H3 pernah memakaikan sorban);
   perempuan berkerudung = "long sleeves to the wrists".
5. **Buat gambarnya:** Codex: `bash alat/gambar.sh plat <nama>` / `bash alat/gambar.sh acuan <nama>` (satu dulu, lihat, baru
   sisanya). Nano Banana: tempel isi prompt di aplikasi Gemini satu per satu, unduh **ukuran penuh**, simpan ke `plat/<nama>.jpg`
   atau `acuan/<nama>.jpg`.
6. **Periksa tiap gambar** (tulisan/logo palsu, wajah yang terlihat di acuan belakang, orang di plat, busana salah) dan tunjukkan
   ke pemilik sebelum GPU.
7. **Jalur gerak harus bebas.** Kalau tokoh berjalan menuju kamera atau melintas, tidak boleh ada benda dekat lensa (tiang,
   pagar, sandaran) di jalurnya. Model akan menembus atau menghapus benda itu, dan kalimat seperti "passing to the right of
   the post" tidak menolong (terukur). Buang bendanya dari plat, geser sudutnya, atau ubah aksi supaya tokoh berhenti sebelum
   garis benda itu. Klip yang tampak bersih belum bukti platnya aman: model bisa diam-diam membuang benda itu di frame pertama.

## 9. Fase 6: Sewa dan pasang pod GPU

Pod disewa, disambungkan, dan dihancurkan oleh agen lewat `alat/vast.py` (API resmi vast.ai). Pemilik cukup sekali
membuat akun dan kunci API.

**A. Sekali saja: akun dan kunci API.** Pandu pemilik langkah demi langkah, satu langkah sekali:
1. Daftar di **https://cloud.vast.ai** (email atau akun Google).
2. Isi saldo: menu **Billing** → **Add Credit**, minimal $5. Sewa ditolak kalau kreditnya nol (kartu tersambung saja tidak cukup).
3. Buat kunci API: ikon akun di kanan atas → **Keys** (https://cloud.vast.ai/manage-keys/) → tab **API Keys** → **+ New**
   → beri nama, mis. `agen-sejarah` → **Create** → salin kuncinya (hanya tampil sekali).
4. Pemilik menyimpan kunci itu SENDIRI, jangan ditempel ke obrolan. Mac/Linux, di terminal:
   `read -s K && echo "$K" > ~/.vast_api_key && chmod 600 ~/.vast_api_key` (tempel kuncinya, Enter; tidak tampil di layar).
   Windows: buka Notepad, tempel kuncinya saja, simpan sebagai `.vast_api_key` di folder pengguna (`C:\Users\<nama>\`).
   Kunci ElevenLabs disimpan dengan cara yang sama ke `~/.elevenlabs_key`.
   Kalau terlanjur ditempel di obrolan: sarankan menghapus kunci itu di situsnya dan membuat yang baru.
5. `python3 alat/vast.py cek` → harus "KUNCI OK". Lalu `python3 alat/vast.py kunci-ssh` (belum punya kunci SSH:
   `ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519` dulu).

**B. Tiap kali butuh GPU** (siapkan semua plat, acuan, dan prompt DULU supaya pod tidak menganggur):
1. `python3 alat/vast.py cari` → 5 RTX 5090 yang **internetnya kencang (≥1000 Mbps) dan biaya bandwidth-nya paling murah**
   (bukan di Tiongkok karena Hugging Face diblokir di sana). vast.ai menagih unduhan per GB dan tarifnya beda sampai 10x
   antar-host: unduhan model ±56 GB bisa ±$0,15 atau ±$2,2. Daftarnya diurutkan dari **perkiraan total** ($/jam × waktu kerja
   + biaya unduh/unggah), bukan dari $/jam saja. Pilih baris teratas. Kalau kosong: `cari --min-mbps 700`.
   **Minta izin pemilik dengan menyebut $/jam dan perkiraan totalnya.**
2. Sesudah pemilik bilang ya: `python3 alat/vast.py sewa --ya --maks <$/jam yang disetujui>` →
   `python3 alat/vast.py tunggu <id_pod>` (±5-10 menit). Catat `id_pod` di `RESEP.md`.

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
   → pantau `ssh pod 'tail -n 20 /root/pasang.log'` sampai `PASANG-SELESAI`. Baris `GAGAL` → perbaiki dulu.
   DLSS opsional (hanya untuk §15): `DLSS=1`.
5. Terowongan (biarkan jalan selama bekerja): `ssh -N -o ControlMaster=no -o ExitOnForwardFailure=yes -L 8188:localhost:18188 pod`.
   Cek terowongan dari jawabannya, bukan dari prosesnya: `curl -sf -m 10 http://127.0.0.1:8188/queue >/dev/null && echo TEROWONGAN OK`.
   (Kalau `~/.ssh/config` memakai ControlMaster, `ssh -N` tanpa `-o ControlMaster=no` menitipkan terowongan ke koneksi lama lalu
   langsung keluar, sehingga PID-nya tidak berarti. Terukur di uji.)
6. `python3 alat/kirim.py --cek` → harus `POD SIAP (resep persis: ref2va + pi-H3 2 langkah + BlockSparseAttention)`.
   Yang diperiksa: UNET ref2va, VAE, adapter `pi_h3_2step_adapter.safetensors` (di `models/loras`), node Molmo2, node
   `Load LakonLab Adapter` dan `pi-Flow Scheduler` (ComfyUI-piFlow), dan BlockSparseAttention. Daftar pilihan dibaca dalam bentuk
   lama dan bentuk COMBO baru ComfyUI.
   Kalau model, adapter, atau node piFlow belum ada, `kirim.py` dan `rantai.sh` **menolak merender**, tanpa cadangan: perbaiki pod
   dulu (baris GAGAL/PERINGATAN di `pasang.log`, `ssh pod supervisorctl restart comfyui`, `--cek` lagi). Satu-satunya cadangan:
   atensi padat kalau BlockSparseAttention tidak ada. Kombinasi itu belum terukur; pakai hanya kalau pemilik setuju:
   `--izinkan-cadangan` / `CADANGAN=1 bash alat/rantai.sh`.
   Mesin, jadwal, dan atensi yang benar-benar dipakai dicatat di `klip/render/<klip>.json` dan diringkas di akhir log rantai.

## 10. Fase 7: Prompt dan render klip

**Satu klip = satu berkas `klip/prompt/<nama>.txt`, ditulis tangan kalimat demi kalimat** (jangan dibangkitkan skrip).
Bentuk enam bagian, contoh lengkap: `templat/prompt-klip-tempat.txt` (tempat kosong) dan `templat/prompt-klip-tokoh.txt`
(tokoh dari belakang). Baris pertama `r34l1sm` seperti semua prompt yang terukur di produksi dan di uji pi-H3 (graf resep ini
tidak memakai LoRA gaya; adapter pi-H3 adalah adapter percepatan 2 langkah, bukan LoRA gaya).
- **Nol kata negatif di seluruh prompt, termasuk soal kamera** (no/not/never/without/nothing/nobody; aturan pemilik 27 Nov 2026: "no zoom" pasti zoom). Tulis keadaan positifnya. `kirim` menolak prompt yang memuatnya; dialog di `<d>…</d>` dikecualikan.
- `subject_definitions`: `<Subject 1>` = tempat dari `<Picture 1>` (sebut isinya satu per satu), `<Subject 2>` = tokoh dari
  `<Picture 2>`, dengan etnis, umur, rambut, kulit, busana, "seen only from behind, the back of his head toward the camera". Akhiri dengan
  "The ... and every background come from <Picture 1>."
- `summary`: `[reference generation] The target video is an 8-second, single-shot ...` + satu aksi.
- `retention_analysis`: `fully_preserved` untuk tempat (benda yang sama dengan subject_definitions), `partially_preserved` untuk tokoh.
- `detailed_description`: gaya ("real live-action documentary news footage" untuk masa kini; "real archival-looking documentary
  footage ... faded vintage colours with gentle film grain" untuk masa lalu), "tall vertical 9:16 frame, low contrast, natural
  colours, deep focus", **"The camera holds one locked-off static shot for the whole video, ending at the same distance at which
  it started."**, "The ... is a solid, rigid, still set", siapa saja yang bergerak, "Every wall and surface is plain and unmarked."
  Kalau ada yang pernah muncul padahal tidak diinginkan (api, asap): JANGAN menulis larangan ("no smoke" memanggil asap).
  Ganti platnya dengan tempat tanpa benda pemicunya (uji: asap dupa tetap muncul walau dilarang; plat baru yang menolong),
  lalu tulis keadaan positifnya: "the air is clear and still".
  **Jangan meminta debu, partikel, atau serpihan melayang**: di uji, "specks of dust" berubah jadi serat putih melayang di
  tengah klip.
  Lalu `[Shot 1] ...` satu aksi, diakhiri "This one shot holds as a single continuous take for the whole 8 seconds."
- `overall_soundscape`: suara tempat (tidak dipakai di video jadi, tetapi bagian wajib). `non_diegetic_music: N/A`.

**Render klip pertama di depan** (urutan `--ref` = Picture 1..N):
```
python3 alat/kirim.py --prompt klip/prompt/s01-jalan.txt --ref plat/pl-jalan-batavia-1928.jpg \
  --seed 9401 --keluar klip/render/s01-jalan-s9401.mp4
bash alat/strip.sh klip/render/s01-jalan-s9401.mp4
```
Resep di `kirim.py` (mesin v1.2, pi-H3 2 langkah; terukur 37,0 dtk GPU pada satu klip uji, §2): UNET
`minimax_h3_ref2va_pruned_int8_convrot` + adapter `pi_h3_2step_adapter` (kekuatan 1,0) tanpa LoRA, Molmo2, SigmaShift 12/3,
comfy kitchen attention + BlockSparseAttention vsa 10%, `pi-Flow Scheduler` 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6),
euler, 0,9 MP (736×1280), 192 frame, acuan "match". Sigma datang dari pi-Flow Scheduler, bukan dari daftar jadwal ComfyUI.
Catatan dari uji pi-H3 (26 Nov 2026):
- pi-H3 **kadang membingkai lebih dekat** (tokoh lebih besar) daripada mesin lama: 3 dari 7 adegan uji, termasuk klip sejarah s04.
  Periksa jarak dan ukuran tokoh di lembar klip pertama sebelum menjalankan rantai.
- **Batas aman ukuran ≤1,5 MP.** Di 2 MP adegan tangan memunculkan 3-4 tangan; di 1,0 dan 1,5 MP normal. Resep ini 0,9 MP:
  jangan menaikkan `--mp` di atas 1,5.
`kirim.py` menolak sebelum GPU jalan kalau prompt kurang bagian, `<Picture N>` tidak cocok dengan `--ref`, atau pod belum siap.
Terputus di tengah: jalankan ulang perintah yang sama = melanjutkan job yang sama (tidak mengirim dobel).

**Sisanya lewat rantai di latar** sesudah klip pertama lolos cek (§11):
```
setsid nohup bash alat/rantai.sh > kerja/rantai.log 2>&1 < /dev/null &
sleep 2; P=$(cat kerja/rantai.pid); while kill -0 $P 2>/dev/null; do sleep 30; done; tail -n 5 kerja/rantai.log
```
`rantai.sh` membaca `klip/shot.tsv`, berhenti di klip gagal pertama, dan membuat lembar `cek/<berkas klip>.jpg` untuk tiap klip.
Klip dikenali dari **nama**-nya: hasil pertama `klip/render/<nama>-s<seed>.mp4`, versi ulang `<nama>-s<seed>-v2.mp4`, `-v3`, ...
Klip dilewati hanya kalau versi terakhirnya dibuat dari isi yang sama (teks prompt, gambar plat/acuan, seed); kalau salah satunya
berubah, klip itu dirender ke versi baru dan versi lama tetap ada. Di akhir log ada ringkasan mesin/jadwal/atensi tiap klip.
Penunggu di atas memakai PID (bukan `pgrep -f`, yang ikut mencocokkan dirinya sendiri).
Selagi menunggu, periksa lembar klip yang sudah jadi dan kerjakan §12-§13.

## 11. Fase 8: Cek tiap klip (UKUR, jangan menebak)

Buka `cek/<berkas klip>.jpg` (6 frame, mis. `cek/s05-pasar-s9405-v2.jpg`) untuk SETIAP klip, lalu catat di `klip/CACAT.md`:
- wajah tokoh nyata terlihat (pipi, telinga, profil samping) → cacat;
- wajah orang Indonesia jadi bule atau India → cacat (§17);
- orang/benda yang muncul lalu hilang, benda menumpuk, figur kecil lalu-lalang;
- asap, kabut, berkas sinar, atau uap yang tidak diminta; api;
- tulisan, logo, bendera dengan warna/urutan salah; busana yang tidak cocok budaya Indonesia;
- kamera bergeser atau zoom;
- tokoh tampak jauh lebih dekat/besar daripada yang diminta prompt (pi-H3 kadang membingkai lebih dekat, §10): laporkan ke
  pemilik, dia yang menilai.
Cacat hanya di sebagian detik → pakai sisanya (`"pakai_dari": 4.2` di film.json, seperti klip yang menoleh di 1-3 dtk lalu lurus).
Cacat sepanjang klip → **ganti satu hal saja** (seed di shot.tsv ATAU satu kalimat di prompt ATAU plat baru dengan nama baru di
shot.tsv), lalu `bash alat/rantai.sh <nama>`: klip itu dirender ke versi baru (`...-v2.mp4`) dengan seed yang sama kalau seed tidak
diganti. Render ulang tanpa mengubah apa pun (mis. sesudah pod diganti): `bash alat/rantai.sh --ulang <nama>`. Perbarui `berkas`
klip itu di film.json (log mencetak baris `PERBARUI`). Klip yang tetap gagal boleh dibuang; klip sebelumnya menutup jendelanya
(diperlambat sampai 1,6×). Uji Nov 2026 dengan mesin v1.1: 2 dari 16 klip diulang (12,5%); untuk mesin v1.2 belum terukur.

## 12. Fase 9: Peta animasi (opsional, satu-dua per video)

Kapan: perjalanan (A → B → kembali), utusan dari banyak daerah ke satu kota, lokasi kejadian.
1. Sekali saja, unduh data (±40 MB, domain publik) ke `data/`:
   https://github.com/nvkelso/natural-earth-vector/raw/master/geojson/ne_10m_admin_1_states_provinces.geojson
   (halaman resmi: https://www.naturalearthdata.com/downloads/10m-cultural-vectors/).
2. Salin `templat/peta.json` → `peta/peta-1.json`, isi kotak wilayah, titik (koordinat kota), rute, durasi (±4,8 dtk).
   Nama daerah yang tampil di peta harus ada di `SUMBER.md`.
3. `python3 alat/peta.py peta/peta-1.json` → `peta/peta-1.html`. Lalu pasang di film.json (`"peta"`).
   Label dijaga di dalam bingkai pada skala kamera awal dan akhir: kanan titik, kiri, atau di bawahnya, dikecilkan atau dipecah dua
   baris di koma kalau perlu; label yang tetap tidak muat atau titik yang keluar bingkai = PERINGATAN (keluar 1).
Terukur di uji dengan data Natural Earth asli: 0,8 dtk, bentuk pulau benar. Tetap periksa lewat snapshot (§14).

## 13. Fase 10: Foto arsip untuk hook

Cari foto tokoh/peristiwa di commons.wikimedia.org yang lisensinya **public domain / CC0** (potret resmi lembaga pemerintah
sering domain publik; baca halaman berkasnya). Lalu:
`python3 alat/foto-commons.py "File:<judul persis>" foto-arsip/` → foto + baris kredit di `foto-arsip/LISENSI.txt`, termasuk jenis
lisensinya dari templat halaman berkas. PERINGATAN "domain publik DI INDONESIA saja" (mis. PD-IDGov): sampaikan ke pemilik, dia
yang memutuskan memakainya atau mencari foto lain.
Masukkan kreditnya ke kartu akhir (`akhir.kredit`) dan caption. Tanpa foto yang lolos lisensi: hapus `foto_hook` di film.json
(video dibuka langsung dengan klip + kartu hook).

## 14. Fase 11: Rakit, render, cek

1. Salin `templat/film.json` → `film.json` dan isi (semua detiknya CONTOH):
   - `vo_akhir` = kata terakhir selesai + 0,2 (dicetak kata.py); `akhir.mulai` = `vo_akhir` + 0,2; `total` = `akhir.mulai` + 5,5
     (v1.0: + 3,5; kreditnya tidak sempat terbaca).
   - `klip`: urutan shot.tsv; `mulai` = `"kata:<awal kalimat narasi>"` (dicari di kata.json; tulis seperti Scribe menulisnya,
     mis. angka "1997," bukan "sembilan puluh tujuh") atau detik. Klip pertama mulai di `foto_hook.sampai` (3,0).
   - `hook` (baris + detik muncul), `fakta` (kartu per momen: tahun/jabatan/kutipan pendek), `penutup`, `akhir`, `peta`.
   - `akhir.kredit` pendek (≤ ±20 kata: foto + "adegan lain dramatisasi AI, bukan rekaman asli" + "sumber di caption").
     `bangun-film.py` menolak kredit yang tidak sempat terbaca selama kartu akhir.
   - Kartu akhir 5,5 dtk membuat jendela klip terakhir 2 dtk lebih panjang daripada v1.0. Kalau `bangun-film.py` menolak karena
     klip terakhir butuh perlambatan di atas 1,6×: majukan `mulai` klip terakhir sedikit, atau pakai `pakai_dari` lebih awal (0).
   - `ganti_kata` (ejaan nama di subtitle), `kata_kunci` (kata yang membesar di subtitle).
2. `python3 alat/bangun-film.py film.json` → folder `film/`. Skrip menolak dengan pesan jelas kalau ada berkas hilang, klip/plat
   dipakai dua kali, jendela klip butuh perlambatan di atas 1,6×, dua lapisan teks bertumpuk, atau kredit akhir kepanjangan.
3. **Snapshot di tengah SETIAP lapisan teks, peta, dan kartu akhir** sebelum render, lalu lihat PNG-nya:
   `bash alat/snapshot.sh 1.5,6,12.4,...` → `cek/snap-<jam>/`. Skrip memakai ruang sementara sendiri di `kerja/` dan menghapusnya
   sesudah selesai (snapshot tanpa itu meninggalkan 0,3-0,6 GB ekstrak frame per folder di `/tmp`).
   Cek: teks hook tidak menutupi wajah di foto arsip (geser foto lewat `foto_hook.atas`, mis. 600), teks tidak terpotong di tepi,
   subtitle tidak bertumpuk dengan kartu, peta terbaca.
4. Render: `bash alat/jadikan.sh v1` (di latar untuk video panjang: `setsid nohup bash alat/jadikan.sh v1 > kerja/jadikan-v1.log
   2>&1 < /dev/null &`, tunggu baris `SELESAI`/`GAGAL`). Isinya: `hyperframes check` → render 24 fps → `mix.sh` (musik 0,1,
   loudnorm -14 dua tahap) → `hasil/v1-kirim.mp4` (< 50 MB) → `hasil/v1-kontak.jpg`.
5. Periksa: lembar kontak, `ffprobe` durasi audio = video, LUFS ±-14 (dicetak). Lalu **tonton bersama pemilik** dari awal sampai akhir.
6. Perubahan → sunting film.json, `bangun-film.py` lagi, `jadikan.sh v2` (nama baru).

## 15. Fase 12 (opsional): 60 fps

Video profil yang tayang memakai klip mentah 24 fps. Kalau pemilik mau lebih halus, selagi pod masih ada:
`python3 alat/pasca.py klip/render/<nama>-s<seed>.json pasca/<nama>.mp4 --tanpa-dlss` per klip (RIFE 60 fps di resolusi asli,
jalan di pod). DLSS 2x (perlu `DLSS=1` saat pasang) membuat klip 1472×2560 yang berat dirender di laptop; tidak dianjurkan untuk resep ini.
Lalu ganti `berkas` tiap klip di film.json ke `pasca/<nama>.mp4`, bangun ulang, `bash alat/jadikan.sh v2-60 60`
(render 60 fps ±2,5× lebih lama; belum terukur untuk resep ini).

## 16. Fase 13: Serahkan, unggah, hancurkan pod

1. Lengkapi `caption.md`: judul (kata emosi di depan, pertanyaan di akhir, ≤100 huruf), caption, kredit foto, sumber,
   "Video dibuat dengan AI (MiniMax H3)". Ulangi **CEK ULANG SEBELUM TAYANG** dari SUMBER.md tepat sebelum diunggah.
2. Sebutkan ke pemilik jalur `hasil/<versi>-kirim.mp4`, durasi, ukuran, dan apa yang sudah/belum dicek.
3. Unggah: urusan pemilik. **Aktifkan label konten AI** di platformnya.
   (Data seri kami, Nov 2026: untuk format ini YouTube Shorts jauh lebih kuat daripada Facebook; satu profil 109 ribu view di
   YouTube saat versi Facebook-nya 267 view.)
4. **Hancurkan pod** sesudah semua klip (dan pasca) ditarik ke laptop dan pemilik setuju:
   `python3 alat/vast.py hapus <id_pod> --ya`, lalu `python3 alat/vast.py daftar` harus kosong. Kalau alat bilang "MASIH ADA":
   lapor ke pemilik bahwa pod BELUM terhapus dan masih ditagih.

## 17. Kalau gagal (pernah terjadi di produksi; **[pi-H3]** = dari uji mesin v1.2, 26 Nov 2026; **[v1.2, pesan baru]** = pesan alat baru, belum pernah muncul)

| gejala | sebab terukur | yang dilakukan |
|---|---|---|
| orang Indonesia berwajah Eropa | etnis tidak disebut di prompt | "Indonesian ... brown Southeast Asian skin, short black hair" di subject_definitions DAN retention_analysis |
| orang Indonesia berwajah India | cuma "brown skin" | tambah "round Southeast Asian face, low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin" (untuk sosok fiktif yang wajahnya tampak) |
| wajah samping tokoh nyata terlihat | prompt menyuruh menoleh / kamera di bahu | "his head facing straight forward the whole time", kamera tepat di belakang; atau pakai detik yang lurus (`pakai_dari`) |
| kabut/berkas sinar seperti asap di depan jendela; uap dari cangkir | plat/benda yang memancing asap | udara bersih di prompt, buang benda beruap, plat baru |
| figur kecil lalu-lalang lalu hilang | shot lebar banyak orang kecil "berjalan sambil ..." | ruang kosong + gerak alam, atau satu subjek dekat |
| benda menumpuk lalu hilang | aksi tangan menarik/mendorong di rak penuh benda | aksi tanpa memindahkan benda |
| figur latar berpenutup kepala ala sorban | cuma "peci and headscarves" | "dark Western suits, plain black velvet peci" |
| perempuan berkerudung berlengan pendek | lengan tidak disebut | "long sleeves to the wrists" |
| jumlah bintang pangkat salah | H3 mengikuti gambar acuan, bukan kalimat | acuan terpisah per tingkat; periksa bahu di frame |
| kartu akhir sunyi / musik habis 3 dtk sebelum akhir | sidechain/amix berhenti saat narasi habis | `mix.sh` sudah memakai apad + cek panjang audio |
| musik memudar ke senyap di kartu akhir | lagu dibuat cuma video + 2 dtk; lagu AI memudar ±10 dtk sebelum habis (terukur) | lagu = total + 18 dtk; `musik.py --cek` menolak ujung yang meredup |
| `--cek` v1.0: pilihan yang terpasang dilaporkan TIDAK ADA (terjadi pada jadwal beta57 mesin lama) | v1.0 hanya membaca bentuk daftar lama, bukan bentuk COMBO baru ComfyUI | v1.1 ke atas membaca dua bentuk; kalau tetap belum ada, perbaiki pod (render ditolak sampai itu) |
| **[v1.2, pesan baru]** `--cek`: node `pi-Flow Scheduler` / `Load LakonLab Adapter` belum terpasang | ComfyUI-piFlow belum terclone, ComfyUI belum dimulai ulang, atau ComfyUI inti lebih tua dari 0.45 (pasang-pod mencetak versinya) | baca `pasang.log`, `ssh pod supervisorctl restart comfyui`, `--cek` lagi; tidak ada cadangan tanpa piFlow |
| **[pi-H3]** Molmo2 galat `No module named accelerate`, lalu `Molmo2CausalLMOutputWithPast ... unexpected keyword cache` | `requirements-molmo.txt` belum terpasang (transformers 5.x) | `pasang-pod.sh` memasangnya; kalau baris `GAGAL: pip requirements-molmo` muncul, perbaiki dulu |
| **[v1.2, pesan baru]** `SALAH UKURAN` untuk UNET ref2va atau adapter pi-H3 | unduhan terputus | jalankan `pasang-pod.sh` lagi (aria2c melanjutkan) |
| **[pi-H3]** tokoh lebih dekat/besar daripada yang diminta | pi-H3 kadang membingkai lebih dekat (3 dari 7 adegan uji) | cek render pertama; obat yang terukur belum ada, pemilik yang menilai |
| **[pi-H3]** 3-4 tangan di adegan tangan | ukuran 2 MP | tetap ≤1,5 MP (resep ini 0,9 MP) |
| kalimat naskah "lolos" padahal sumber kedua tidak memuat klaimnya | tabel riset menaruh satu klaim di bawah dua sumber tanpa kutipan sumber kedua | tabel cek per kalimat + `cek-sumber.py` + baca ulang halaman kedua sumber (§5) |
| klip diulang dengan plat baru tidak pernah dirender ("sudah ...") | v1.0 mengenali klip dari seed | v1.1 mengenali dari nama + isi (prompt, plat, acuan, seed); `--ulang <nama>` untuk memaksa |
| serat/bintik putih melayang di tengah klip | prompt meminta "specks of dust" | jangan minta debu atau partikel; pakai detik yang bersih (`pakai_sampai`) |
| asap biru dari pedupaan walau prompt melarang asap | plat/tempat memancing dupa (makam, sesaji) | plat baru: "no incense burners, no offerings, no candles, nothing burning" |
| label peta terpotong di tepi ("KEMUSUK, YOGYAKA") | v1.0 tidak menghitung lebar label dan zoom kamera | v1.1 menggeser/mengecilkan/memecah label; tetap cek snapshot |
| kredit akhir terlalu kecil / cepat (peringatan `hyperframes check`) | 26 px, 30 kata dalam 3,5 dtk | 32 px, kartu 5,5 dtk, kredit ≤ ±20 kata (bangun-film menolak yang kepanjangan) |
| `/tmp` membengkak sesudah snapshot | snapshot tanpa TMPDIR meninggalkan ekstrak frame | `bash alat/snapshot.sh` (ruang sementara sendiri, dihapus sesudahnya) |
| ujung video tiba-tiba keras | loudnorm satu tahap menaikkan ujung yang memudar | `mix.sh` memakai dua tahap linear + fade 2 dtk |
| `frasa ... tidak ketemu di narasi` | Scribe menulis angka/ejaan lain | buka `suara/kata.json`, tulis frasa persis seperti Scribe |
| teks hook menutupi wajah di foto arsip | foto ditaruh terlalu atas | `foto_hook.atas` lebih besar; snapshot lagi |
| render HyperFrames mati "Target closed" / SIGTRAP / error -122 | ruang sementara penuh (Chrome tidak bisa membuat profil) | cek ruang disk; `jadikan.sh` memakai ruang sementara sendiri di `kerja/` dan menghapusnya sesudah render |
| render gagal di 60-90% dengan `ENOENT ... frame_000xx.jpg` | belum terbukti | ulangi sekali dengan nama versi baru |
| render berhenti sendiri saat terminal ditutup | proses ikut mati bersama induknya | jalankan lewat `setsid nohup` (§14) |
| `kirim.py` MACET / diam lama | terowongan putus | cek `curl -sf -m 10 http://127.0.0.1:8188/queue`; nyalakan ulang `ssh -N -o ControlMaster=no -L 8188:localhost:18188 pod`, jalankan ulang perintah yang sama (dilanjutkan) |
| `DITOLAK ComfyUI (400)` / `pod belum siap` | node/model belum terbaca | tunggu `PASANG-SELESAI`, `ssh pod supervisorctl restart comfyui`, `kirim.py --cek` |
| `unduhan terpotong` | koneksi | jalankan ulang perintah yang sama |
| ComfyUI mati saat pasca | RAM pod habis | jangan perbesar potongan pasca; satu job sekali |

Jangan `kill -9` ComfyUI yang sedang memakai GPU (kartu bisa tersangkut sampai instance di-restart dari dasbor);
pakai `supervisorctl restart comfyui`.

## 18. Simpan resep yang berhasil

Begitu satu video jadi: tulis `RESEP.md` di folder proyek: voice_id + setelan suara, gaya musik, tabel klip (plat, acuan, seed,
versi, mesin/jadwal/atensi, cacat), film.json yang dipakai, kalimat yang diubah/dibuang saat cek sumber, catatan gagal hari itu. Video berikutnya: folder baru → topik → SUMBER → naskah → suara → musik →
plat/acuan baru (tidak memakai ulang plat/klip video lain) → render → cek → rakit → unggah.

## 19. Pembongkar lampiran

Dari folder proyek (berkas ini disalin ke folder yang sama dengan nama `SEJARAH-AI.md`):
```
python3 - <<'PY'
import pathlib, re
t = pathlib.Path("SEJARAH-AI.md").read_text(encoding="utf-8")
for jalur, isi in re.findall(r"^<<<BERKAS (\S+)>>>\n(.*?)^<<<AKHIR>>>$", t, flags=re.S | re.M):
    p = pathlib.Path(jalur); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(isi, encoding="utf-8")
    print("tulis", p)
for d in ("suara", "musik", "plat/p", "acuan/p", "klip/prompt", "klip/render", "cek", "foto-arsip", "peta", "data", "pasca", "hasil", "kerja"):
    pathlib.Path(d).mkdir(parents=True, exist_ok=True)
PY
chmod +x alat/*.sh alat/*.py
```
Folder `templat/` dan `alat/` boleh disalin ke folder video berikutnya; isi lain (suara, plat, klip) selalu baru per video.

---

## LAMPIRAN: semua skrip dan templat

<<<BERKAS alat/vast.py>>>
#!/usr/bin/env python3
"""vast.py - sewa, sambungkan, dan hapus pod GPU vast.ai lewat API (tanpa membuka situsnya).

Kunci API dibaca dari ~/.vast_api_key (atau variabel VAST_API_KEY) dan TIDAK PERNAH dicetak.
Cara membuat kunci: lihat bab "Sewa pod lewat API" di berkas resep.

  python3 alat/vast.py cek                      # kunci berlaku? saldo cukup?
  python3 alat/vast.py kunci-ssh                # daftarkan ~/.ssh/id_ed25519.pub ke akun vast (sekali saja)
  python3 alat/vast.py cari                     # 5 RTX 5090 internet kencang, urut perkiraan total (sewa + bandwidth)
  python3 alat/vast.py sewa --ya --maks 0.8     # SEWA termurah ≤$0,8/jam (berbayar) - hanya sesudah pemilik bilang ya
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
                print("pod nyala, SSH belum bisa masuk - coba lagi 15 dtk", flush=True); time.sleep(15)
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
    sys.exit(f"Pod {pid} MASIH ADA sesudah 60 dtk - BELUM terhapus, masih ditagih. Ulangi perintah hapus atau cek di vast.ai")


P = {"cek": cmd_cek, "kunci-ssh": cmd_kunci_ssh, "cari": cmd_cari, "sewa": cmd_sewa, "tunggu": cmd_tunggu, "daftar": cmd_daftar, "hapus": cmd_hapus}
if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in P: sys.exit(__doc__)
    a = sys.argv[2:]
    if "--min-mbps" in a: MIN_MBPS = int(a[a.index("--min-mbps") + 1])
    if "--unduh" in a: UNDUH_GB = float(a[a.index("--unduh") + 1])
    if "--ram" in a: RAM_MB = int(a[a.index("--ram") + 1]) * 1000          # mis. --ram 64
    if "--disk" in a: DISK_GB = int(a[a.index("--disk") + 1])               # mis. --disk 200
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

<<<BERKAS alat/pasang-pod.sh>>>
#!/bin/bash
# pasang-pod.sh - pasang semua yang dibutuhkan resep Sejarah AI di pod GPU baru. Jalankan DI POD sebagai root:
#   scp alat/pasang-pod.sh pod:/root/ && ssh pod 'setsid nohup bash /root/pasang-pod.sh > /root/pasang.log 2>&1 < /dev/null &'
#   ssh pod 'tail -f /root/pasang.log'        # tunggu baris PASANG-SELESAI
# Dibuat untuk template ComfyUI resmi vast.ai (ComfyUI di /workspace/ComfyUI, python di /venv/main).
# Pod lain: COMFY=/jalur/ComfyUI PY=/jalur/python bash pasang-pod.sh
# DLSS (opsional, butuh Wine): DLSS=1 bash pasang-pod.sh   - lihat bab lisensi dan NOTICE.txt
# Yang diunduh ±56 GB. Disk minimal 120 GB.
# v1.2: mesin klip pi-H3 2 langkah. UNET ref2va int8 (Comfy-Org) + adapter pi-H3 2 langkah (Lakonik) + node ComfyUI-piFlow
# @4355cc4 + requirements-molmo Molmo2, seperti yang dipasang di pod uji pi-H3 (vast RTX 5090, 26 Nov 2026).
# PRISM dan RES4LYF (jadwal beta57) tidak dipasang lagi.
# Realism LoRA dan FaceRefine ikut terpasang tapi tidak dipakai graf resep ini (dibiarkan supaya pemasangannya sama dengan yang sudah teruji).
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
# ComfyUI-piFlow (Apache-2.0) di commit yang dipakai uji pi-H3: node "Load LakonLab Adapter" dan "pi-Flow Scheduler".
# Tidak punya requirements tambahan. Butuh ComfyUI inti >= 0.45 (uji pi-H3: v0.46.0).
PIFLOW_COMMIT=4355cc47944e3dbfb175d5f4be3f5af0cfdc08f1
if [ "$(git -C ComfyUI-piFlow rev-parse HEAD 2>/dev/null)" != "$PIFLOW_COMMIT" ]; then
  rm -rf ComfyUI-piFlow && git init -q ComfyUI-piFlow && git -C ComfyUI-piFlow fetch -q --depth 1 https://github.com/Lakonik/ComfyUI-piFlow $PIFLOW_COMMIT \
    && git -C ComfyUI-piFlow checkout -q FETCH_HEAD || gagal "node ComfyUI-piFlow"
fi
lap "piFlow @ $(git -C ComfyUI-piFlow rev-parse --short=7 HEAD 2>/dev/null)"
CV=$(sed -n 's/^__version__ *= *"\([0-9.]*\)".*/\1/p' $C/comfyui_version.py 2>/dev/null)
lap "ComfyUI inti: ${CV:-tidak terbaca}"
if [ -n "$CV" ] && [ "$(printf '%s\n0.45.0\n' "$CV" | sort -V | head -1)" != "0.45.0" ]; then
  # Terukur 26 Nov 2026: template ComfyUI resmi vast.ai berisi ComfyUI 0.11.1 dengan HEAD terlepas, jadi "git pull" tidak jalan.
  lap "ComfyUI $CV terlalu lama untuk piFlow (>= 0.45.0): dinaikkan ke versi terbaru"
  (cd $C && git fetch -q origin && git checkout -q origin/master && $PY -m pip install -q --root-user-action=ignore -r requirements.txt) \
    || gagal "menaikkan ComfyUI (cd $C && git fetch origin && git checkout origin/master)"
  CV=$(sed -n 's/^__version__ *= *"\([0-9.]*\)".*/\1/p' $C/comfyui_version.py 2>/dev/null)
  lap "ComfyUI sekarang $CV. WAJIB restart ComfyUI sesudah skrip ini selesai"
fi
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

# Molmo2: requirements-molmo.txt WAJIB (transformers 4.57.1 + accelerate). Tanpa itu, menurut uji pi-H3: galat
# 'No module named accelerate', lalu 'Molmo2CausalLMOutputWithPast ... unexpected keyword cache' di transformers 5.x.
# Dipasang apa adanya (tanpa kunci pip) seperti di pod uji pi-H3, sesudah pip node lain.
$PY -m pip install -q --root-user-action=ignore --no-deps molmo_utils || gagal "molmo_utils"
if [ -f ComfyUI-Molmo2-H3/requirements-molmo.txt ]; then
  $PY -m pip install -q --root-user-action=ignore -r ComfyUI-Molmo2-H3/requirements-molmo.txt || gagal "pip requirements-molmo"
else
  gagal "ComfyUI-Molmo2-H3/requirements-molmo.txt tidak ada"
fi
lap "versi: $($PY -c 'import torch, transformers, accelerate; print("torch", torch.__version__, "transformers", transformers.__version__, "accelerate", accelerate.__version__)' 2>&1 | tail -1)"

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
# ukuran persis (byte) mesin pi-H3, sama dengan pasang-pih3 sesi uji
cek_ukuran() { s=$(stat -c %s "$M/$1" 2>/dev/null || echo 0)
  [ "$s" = "$2" ] && lap "ukuran OK $s  $1" || gagal "SALAH UKURAN $1: $s, harus $2 (unduhan terputus? jalankan pasang-pod.sh lagi)"; }
cek_ukuran diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 20970379616
cek_ukuran loras/pi_h3_2step_adapter.safetensors 503383808

# 5. muat ulang ComfyUI supaya node baru terbaca (aman: pod ini milikmu sendiri, antrean masih kosong)
supervisorctl restart comfyui >/dev/null 2>&1 || lap "restart ComfyUI manual (bukan template vast?)"
sleep 40
# Daftar pilihan dibaca dalam dua bentuk ComfyUI: lama [[...], {...}] dan baru ["COMBO", {"options": [...]}].
# Cara bacanya sama dengan kirim.py.
CEK_PY='
import json, sys
d = json.load(sys.stdin)
w = ["MolmoH3EncoderLoader", "MolmoH3ReferenceToVideo", "MiniMaxH3SigmaShift", "ResolutionSelector", "ModelAttentionBackend",
     "VAEDecodeAudio", "VHS_VideoCombine", "VHS_LoadVideoPath", "RIFE VFI", "Load LakonLab Adapter", "pi-Flow Scheduler"]
def pilihan(node, kolom):
    inp = d.get(node, {}).get("input", {})
    s = inp.get("required", {}).get(kolom) or inp.get("optional", {}).get(kolom)
    if isinstance(s, list) and s:
        if isinstance(s[0], list):
            return s[0]
        if s[0] == "COMBO" and len(s) > 1 and isinstance(s[1], dict) and isinstance(s[1].get("options"), list):
            return s[1]["options"]
    return None
def ada(node, kolom, berkas):
    b = pilihan(node, kolom)
    return "TIDAK TERBACA" if b is None else ("ada" if berkas in b else "TIDAK ADA")
pasca = ("VHS_LoadVideoPath", "RIFE VFI")   # hanya untuk pasca.py (60 fps), tidak diperiksa kirim.py
kurang = [k for k in w if k not in d and k not in pasca]
print(sum(k in d for k in w), "dari", len(w), end=" ")
unet = ada("UNETLoader", "unet_name", "minimax_h3_ref2va_pruned_int8_convrot.safetensors")
adp = ada("Load LakonLab Adapter", "adapter_name", "pi_h3_2step_adapter.safetensors")
vsa = "ada" if "BlockSparseAttention" in d else "TIDAK ADA"
print("| UNET ref2va:", unet, "| adapter pi-H3:", adp, "| BlockSparseAttention:", vsa)
if kurang:
    print("PERINGATAN: node belum terbaca:", ", ".join(kurang))
if [k for k in pasca if k not in d]:
    print("catatan: node pasca (60 fps) belum terbaca:", ", ".join(k for k in pasca if k not in d))
if kurang or unet != "ada" or adp != "ada" or vsa != "ada":
    print("PERINGATAN: pod tidak persis resep. kirim.py akan MENOLAK merender sampai ini diperbaiki (tanpa BlockSparseAttention: hanya dengan izin pemilik).")
'
N=$(curl -s localhost:18188/object_info 2>/dev/null | $PY -c "$CEK_PY" 2>/dev/null)
lap "node resep yang terbaca: ${N:-?} (port internal 18188; kalau '?', cek dari laptop lewat terowongan: python3 alat/kirim.py --cek)"
case "$N" in *PERINGATAN*) GAGAL=1;; esac
[ "$GAGAL" = 0 ] && echo PASANG-SELESAI || echo "PASANG-SELESAI-DENGAN-GAGAL (baca baris GAGAL/PERINGATAN di atas)"
<<<AKHIR>>>

<<<BERKAS alat/kirim.py>>>
#!/usr/bin/env python3
"""kirim.py - render SATU klip MiniMax H3 (reference-to-video, 8 dtk, 9:16) ke ComfyUI di pod GPU, lalu unduh hasilnya.

Resep klip Shorts sejarah/profil (v1.2, mesin pi-H3 2 langkah):
  UNET minimax_h3_ref2va_pruned_int8_convrot + adapter pi_h3_2step_adapter (node "Load LakonLab Adapter", kekuatan 1,0),
  TANPA LoRA, encoder Molmo2, SigmaShift 12/3, comfy kitchen attention + BlockSparseAttention (vsa 10%, mulai 0,2),
  jadwal "pi-Flow Scheduler" 2 langkah (max_raw_t 0,93, final_step_size_scale 0,6), euler, 0,9 MP (736x1280),
  192 frame = 8 dtk, acuan ukuran "match". Sigma datang dari pi-Flow Scheduler; jadwal beta57/RES4LYF tidak dipakai lagi.
  Terukur (uji 26 Nov 2026, vast RTX 5090 32 GB, satu klip s04 dengan graf ini): 37,0 dtk; graf v1.1 di pod yang sama 94,5 dtk.
  Kalau model, adapter, node piFlow, atau BlockSparseAttention tidak terbaca di pod, skrip MENOLAK merender.
  Satu-satunya cadangan: atensi padat kalau BlockSparseAttention tidak ada (belum terukur; hanya kalau pemilik setuju:
  --izinkan-cadangan). Tidak ada cadangan untuk piFlow: tanpa node itu klip tidak dirender.
  Daftar pilihan ComfyUI dibaca dalam dua bentuk: lama [[a, b, ...], {...}] dan baru ["COMBO", {"options": [a, b, ...]}].

Pakai:
  python3 alat/kirim.py --cek                                     # pod siap? (model, adapter, node piFlow, VSA)
  python3 alat/kirim.py --prompt klip/prompt/s01.txt --ref plat/s01.jpg [--ref acuan/tokoh-belakang.jpg] \
      --keluar klip/render/s01-s9401.mp4 --seed 9401 [--mp 0.9] [--frame-n 192] [--url http://127.0.0.1:8188]

Urutan --ref = <Picture 1..N> di prompt (1-4 gambar). Picture 1 = plat lokasi klip itu (satu plat per klip), Picture 2..
= acuan tokoh dari belakang. Hasil: <keluar>.mp4 (24 fps mentah, suara H3 ikut tapi tidak dipakai di rakitan) +
<keluar>.json (prompt_id, letak berkas di pod untuk pasca.py, detik GPU, mesin, jadwal dan atensi yang BENAR-BENAR dipakai,
dan sidik isi prompt + gambar acuan; rantai.sh memakai sidik itu untuk tahu apakah klip perlu dirender ulang).
Menjalankan ulang perintah yang sama sesudah terputus = MELANJUTKAN job yang sudah terkirim (lewat <keluar>.kirim.json),
bukan mengirim job kedua.
"""
import argparse, hashlib, json, os, pathlib, subprocess, sys, time, urllib.error, urllib.request, uuid, re

# Nol kata negatif di prompt H3, termasuk soal kamera (aturan user 27 Nov 2026: "no zoom" itu pasti zoom; kata yang disebut
# justru dipanggil). Dialog di dalam <d>...</d> dikecualikan karena itu ucapan tokoh.
NEGATIF = re.compile(r"\b(no|not|never|nothing|nobody|none|neither|nor|nowhere|no-one|without|avoid|cannot|\w+n['’]t)\b", re.I)


def cek_negatif(teks):
    bersih = re.sub(r"<d>.*?</d>", " ", teks, flags=re.S)
    neg = sorted({m.group(0).lower() for m in NEGATIF.finditer(bersih)})
    if neg:
        sys.exit(f"DITOLAK: prompt memuat kata negatif {neg}. Tulis semuanya dalam bentuk positif, termasuk kamera "
                 "(mis. 'the frame stays exactly the same from the first frame to the last frame'). Kata yang disebut justru dipanggil.")

GRAF = pathlib.Path(__file__).with_name("graf-sejarah.json")
WAJIB_MODEL = {
    "UNETLoader": ("unet_name", ["minimax_h3_ref2va_pruned_int8_convrot.safetensors"]),
    "VAELoader": ("vae_name", ["minimax_h3_video_vae_int8_convrot.safetensors", "minimax_h3_audio_vae_fp32.safetensors"]),
    "Load LakonLab Adapter": ("adapter_name", ["pi_h3_2step_adapter.safetensors"]),   # dari folder models/loras
}
WAJIB_NODE = ("MolmoH3EncoderLoader", "MolmoH3ReferenceToVideo", "MiniMaxH3SigmaShift", "ResolutionSelector",
              "ModelAttentionBackend", "VAEDecodeAudio", "VHS_VideoCombine",
              "Load LakonLab Adapter", "pi-Flow Scheduler")   # dua terakhir dari ComfyUI-piFlow @4355cc4
# Catatan mesin dan jadwal yang ditulis ke <keluar>.json tiap klip (rantai.sh membandingkan nilai PERSIS ini)
MESIN = "ref2va int8 + pi-H3 2 langkah"
JADWAL = "pi-flow 2"
BAGIAN = ("subject_definitions:", "summary:", "retention_analysis:", "detailed_description:",
          "overall_soundscape:", "non_diegetic_music:")


def api(url, jalur, data=None, timeout=60, mentah=False, ulang=6):
    err = None
    for coba in range(ulang):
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
    raise ConnectionError(f"{url}{jalur}: {err}")


def unggah(url, p):
    # nama unggahan = sidik isi (md5): berkas baru bernama sama tidak tertukar dengan versi lama di pod
    isi = p.read_bytes()
    nama = f"{hashlib.md5(isi).hexdigest()[:12]}-{p.name}"
    b = uuid.uuid4().hex
    badan = (f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{nama}\"\r\n"
             f"Content-Type: application/octet-stream\r\n\r\n").encode() + isi + \
            f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    r = urllib.request.urlopen(urllib.request.Request(url + "/upload/image", data=badan,
                               headers={"Content-Type": f"multipart/form-data; boundary={b}"}), timeout=600)
    return json.loads(r.read())["name"]


def pilihan(info, node, kolom):
    """Daftar pilihan satu kolom COMBO, atau None kalau node/kolomnya tidak ada atau bentuknya tidak dikenal.
    Bentuk lama: [["a", "b"], {...}]. Bentuk baru: ["COMBO", {"options": ["a", "b"]}]."""
    inp = info.get(node, {}).get("input", {})
    s = inp.get("required", {}).get(kolom) or inp.get("optional", {}).get(kolom)
    if not isinstance(s, (list, tuple)) or not s:
        return None
    if isinstance(s[0], (list, tuple)):
        return list(s[0])
    if s[0] == "COMBO" and len(s) > 1 and isinstance(s[1], dict) and isinstance(s[1].get("options"), (list, tuple)):
        return list(s[1]["options"])
    return None


def sidik(teks, refs):
    """Sidik isi: sha256 teks prompt + md5 tiap gambar acuan (urut). Sama persis dengan yang dihitung rantai.sh."""
    return {"prompt": hashlib.sha256(teks.encode("utf-8")).hexdigest()[:16],
            "ref": [hashlib.md5(pathlib.Path(r).read_bytes()).hexdigest()[:12] for r in refs]}


def periksa_pod(url):
    """-> info, salah, vsa (True/False)"""
    try:
        info = api(url, "/object_info", timeout=120, ulang=2)
    except ConnectionError as e:
        sys.exit(f"GAGAL menghubungi ComfyUI ({e}). Terowongan jalan? ssh -N -L 8188:localhost:18188 pod")
    salah = []
    for node in WAJIB_NODE:
        if node not in info:
            salah.append(f"node {node} belum terpasang (pasang-pod.sh, lalu restart ComfyUI)")
    for node, (kolom, berkas) in WAJIB_MODEL.items():
        if node in WAJIB_NODE and node not in info:
            continue   # sudah dilaporkan sebagai node yang belum terpasang
        daftar = pilihan(info, node, kolom)
        if daftar is None:
            salah.append(f"daftar {kolom} di {node} tidak terbaca (node belum ada, atau bentuk object_info belum dikenal skrip ini)")
            continue
        for b in berkas:
            if b not in daftar:
                salah.append(f"model {b} ({node}) belum ada: jalankan pasang-pod.sh, tunggu PASANG-SELESAI")
    vsa = "BlockSparseAttention" in info
    return info, salah, vsa


def kabar_cadangan(vsa):
    """Baris peringatan untuk tiap bagian resep yang tidak tersedia ([] = resep persis)."""
    return [] if vsa else ["BlockSparseAttention TIDAK ADA di pod -> cadangan: atensi padat"]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--cek", action="store_true", help="periksa pod saja, tidak merender")
    a.add_argument("--prompt"); a.add_argument("--ref", action="append", default=[]); a.add_argument("--keluar")
    a.add_argument("--seed", type=int, default=9401)
    a.add_argument("--mp", type=float, default=0.9, help="megapiksel 9:16; 0.9 = 736x1280 (terukur)")
    a.add_argument("--frame-n", type=int, default=192, help="panjang klip; harus 17k+5 (192 = 8 dtk)")
    a.add_argument("--url", default="http://127.0.0.1:8188")
    a.add_argument("--kering", default="", help="tulis graf ke berkas ini tanpa mengirim (untuk memeriksa)")
    a.add_argument("--izinkan-cadangan", action="store_true",
                   help="render juga kalau BlockSparseAttention tidak ada (atensi padat, belum terukur; hanya dengan izin pemilik)")
    o = a.parse_args()
    url = o.url.rstrip("/")
    cadangan_ok = o.izinkan_cadangan or os.environ.get("CADANGAN") == "1"

    if o.cek:
        _, salah, vsa = periksa_pod(url)
        for s in salah:
            print("BELUM:", s)
        print("BlockSparseAttention:", "ada" if vsa else "TIDAK ADA")
        if salah:
            sys.exit(1)
        if kabar_cadangan(vsa):
            print("POD SIAP TAPI TIDAK PERSIS RESEP: kirim.py menolak merender sampai pemilik setuju memakai cadangan "
                  "(--izinkan-cadangan, atau CADANGAN=1 untuk rantai.sh). Lebih baik perbaiki podnya dulu (pasang-pod.sh).")
            sys.exit(2)
        print("POD SIAP (resep persis: ref2va + pi-H3 2 langkah + BlockSparseAttention)")
        return
    if not (o.prompt and o.ref and o.keluar):
        sys.exit("Butuh --prompt, --ref (minimal satu: plat lokasi), dan --keluar. Lihat: python3 alat/kirim.py -h")

    # --- gerbang: semua dicek SEBELUM GPU dipakai ---
    teks = pathlib.Path(o.prompt).read_text(encoding="utf-8").strip()
    cek_negatif(teks)
    for s in BAGIAN:
        if s not in teks:
            sys.exit(f"DITOLAK: prompt wajib punya bagian {s} (lihat templat/prompt-klip-*.txt)")
    if not 1 <= len(o.ref) <= 4:
        sys.exit("DITOLAK: --ref 1 sampai 4 gambar, urut sesuai <Picture 1..N> (Picture 1 = plat lokasi)")
    for i in range(1, len(o.ref) + 1):
        if f"<Picture {i}>" not in teks:
            sys.exit(f"DITOLAK: prompt tidak menyebut <Picture {i}> ({o.ref[i - 1]})")
    if f"<Picture {len(o.ref) + 1}>" in teks:
        sys.exit(f"DITOLAK: prompt menyebut <Picture {len(o.ref) + 1}> tapi --ref cuma {len(o.ref)}")
    for p in o.ref:
        if not pathlib.Path(p).is_file():
            sys.exit(f"DITOLAK: berkas tidak ada: {p}")
    if (o.frame_n - 5) % 17:
        sys.exit(f"DITOLAK: --frame-n {o.frame_n} bukan 17k+5 (contoh: 141, 192, 243)")
    k = pathlib.Path(o.keluar); k.parent.mkdir(parents=True, exist_ok=True)
    tunda = k.with_suffix(".kirim.json")

    info, salah, vsa = periksa_pod(url)
    if salah:
        sys.exit("DITOLAK, pod belum siap:\n  " + "\n  ".join(salah))
    cad = kabar_cadangan(vsa)
    if cad and not cadangan_ok:
        sys.exit("DITOLAK, pod tidak persis resep (kecepatan dan rasa kombinasi cadangan belum terukur):\n  " + "\n  ".join(cad) +
                 "\n  Perbaiki pod (pasang-pod.sh, restart ComfyUI, kirim.py --cek), ATAU tanya pemilik lalu pakai "
                 "--izinkan-cadangan (rantai.sh: CADANGAN=1).")
    sd = sidik(teks, o.ref)

    pid = None
    pakai = {"mesin": MESIN, "jadwal": JADWAL, "atensi": "vsa" if vsa else "padat"}
    if tunda.exists():
        lama = json.loads(tunda.read_text())
        pakai = lama.get("pakai", pakai)
        if lama.get("prompt") == teks and lama.get("ref") == o.ref and lama.get("seed") == o.seed:
            # job lama masih di pod? (job yang antre kosong di /history, jadi antrean juga dicek, dua kali)
            for _ in range(2):
                try:
                    q = json.dumps(api(url, "/queue", timeout=30, ulang=2))
                    h = api(url, f"/history/{lama['prompt_id']}", timeout=30, ulang=2)
                except ConnectionError as e:
                    sys.exit(f"GAGAL menghubungi ComfyUI ({e})")
                if lama["prompt_id"] in q or h.get(lama["prompt_id"]):
                    pid = lama["prompt_id"]; break
                time.sleep(30)
            if pid:
                print(f"LANJUT job {pid} yang sudah terkirim (tidak mengirim ulang).", flush=True)
            else:
                print(f"job lama {lama['prompt_id']} tidak ada lagi di pod (ComfyUI dimulai ulang?), kirim baru", flush=True)
    if not pid:
        g = json.loads(GRAF.read_text())
        pakai = {"mesin": MESIN, "jadwal": JADWAL, "atensi": "vsa" if vsa else "padat"}
        for m in cad:   # hanya sampai sini kalau pemilik mengizinkan cadangan
            print("PERINGATAN CADANGAN (diizinkan pemilik, belum terukur):", m, flush=True)
        if not vsa:
            g.pop("44"); g["33"]["inputs"]["model"] = ["40", 0]
        prefix = f"sejarah/{k.stem}-{uuid.uuid4().hex[:4]}"
        g["16"]["inputs"].update(prompt=teks, length=o.frame_n)
        g["22"]["inputs"]["megapixels"] = o.mp
        for i in range(4):
            g.pop(str(300 + i), None); g["16"]["inputs"].pop(f"ref_images.ref_image_{i}", None)
        for i, r in enumerate(o.ref):
            g[str(300 + i)] = {"class_type": "LoadImage", "inputs": {"image": unggah(url, pathlib.Path(r))}}
            g["16"]["inputs"][f"ref_images.ref_image_{i}"] = [str(300 + i), 0]
        g["37"]["inputs"]["noise_seed"] = o.seed
        g["46"]["inputs"]["filename_prefix"] = prefix
        if o.kering:
            pathlib.Path(o.kering).write_text(json.dumps(g, indent=1))
            sys.exit(f"KERING: graf ditulis ke {o.kering}, tidak dikirim")
        try:
            pid = api(url, "/prompt", {"prompt": g, "client_id": "sejarah-" + uuid.uuid4().hex[:8]}).get("prompt_id")
        except ConnectionError as e:
            sys.exit(f"GAGAL mengirim: {e}")
        if not pid:
            sys.exit("DITOLAK: ComfyUI tidak memberi prompt_id")
        tunda.write_text(json.dumps({"prompt_id": pid, "prompt": teks, "ref": o.ref, "seed": o.seed, "pakai": pakai}, indent=1))
        print(f"kirim {pid}  {o.frame_n} frame ({o.frame_n / 24:.2f} dtk)  seed {o.seed}  "
              f"jadwal {pakai['jadwal']}  atensi {pakai['atensi']}", flush=True)

    t0 = time.time(); putus = None
    while True:
        time.sleep(10)
        if time.time() - t0 > 3600:
            sys.exit(f"GAGAL: job {pid} belum selesai dalam 1 jam (ComfyUI mati? cek log pod). Jalankan ulang = lanjut.")
        try:
            h = api(url, f"/history/{pid}", timeout=30, ulang=1).get(pid)
            putus = None
        except ConnectionError:
            putus = putus or time.time()
            if time.time() - putus > 480:
                sys.exit(f"MACET: ComfyUI tidak bisa dihubungi 8 menit. Cek terowongan, lalu jalankan ulang perintah yang sama "
                         f"(job {pid} dilanjutkan, tidak dikirim dobel).")
            continue
        if not h:
            continue  # masih antre atau sedang jalan (job yang antre memang kosong di /history)
        st = h.get("status", {})
        if st.get("status_str") == "error":
            tunda.unlink(missing_ok=True)
            sys.exit("GAGAL render: " + json.dumps(st.get("messages", []))[-1500:])
        if not st.get("completed"):
            continue
        hasil = h.get("outputs", {}).get("46", {}).get("gifs", [])
        if not hasil:
            sys.exit("GAGAL: job selesai tanpa berkas video (cek log pod)")
        f = next((x for x in hasil if "audio" in x["filename"]), hasil[0])
        try:
            data = api(url, f"/view?filename={f['filename']}&subfolder={f['subfolder']}&type=output", timeout=900, mentah=True)
        except ConnectionError as e:
            sys.exit(f"GAGAL mengunduh ({e}). Jalankan ulang perintah yang sama: hasil diambil tanpa render ulang.")
        k.write_bytes(data)
        paket = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                                "stream=nb_read_packets", "-of", "csv=p=0", str(k)], capture_output=True, text=True).stdout.strip()
        if paket != str(o.frame_n):
            sys.exit(f"GAGAL: unduhan terpotong ({paket} dari {o.frame_n} frame). Jalankan ulang perintah yang sama.")
        ms = {m[0]: m[1].get("timestamp", 0) for m in st.get("messages", [])}
        dtk = (ms.get("execution_success", 0) - ms.get("execution_start", 0)) / 1000
        k.with_suffix(".json").write_text(json.dumps({
            "prompt_id": pid, "seed": o.seed, "frame_n": o.frame_n, "ref": o.ref, "prompt": o.prompt,
            "di_pod": f"output/{f['subfolder']}/{f['filename']}".replace("//", "/"), "detik_gpu": dtk,
            "mesin": pakai.get("mesin", "?"), "jadwal": pakai["jadwal"], "atensi": pakai["atensi"], "sidik": sd}, indent=1))
        tunda.unlink(missing_ok=True)
        persis = (pakai.get("mesin"), pakai["jadwal"], pakai["atensi"]) == (MESIN, JADWAL, "vsa")
        print(f"JADI {k}  {o.frame_n} frame, {dtk:.0f} dtk GPU, {len(data) / 1e6:.1f} MB, "
              f"jadwal {pakai['jadwal']}, atensi {pakai['atensi']}" +
              ("" if persis else "  (CADANGAN, bukan resep persis)"))
        return


if __name__ == "__main__":
    main()
<<<AKHIR>>>

<<<BERKAS alat/graf-sejarah.json>>>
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
 "12": {
  "class_type": "VAEDecodeAudio",
  "inputs": {
   "samples": [
    "26",
    0
   ],
   "vae": [
    "13",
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
   "length": 192,
   "ref_image_size": "match",
   "ref_images.ref_image_0": [
    "300",
    0
   ],
   "ref_images.ref_image_1": [
    "301",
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
   "megapixels": 0.9,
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
    "16",
    1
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
    "44",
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
 "44": {
  "class_type": "BlockSparseAttention",
  "inputs": {
   "model": [
    "40",
    0
   ],
   "selection": "vsa",
   "selection.keep_percent": 10.0,
   "start_percent": 0.2,
   "end_percent": 1.0,
   "dense_blocks": "",
   "min_tokens": 12288,
   "extra_tokens": 256,
   "sink_conditioning": "exact_kv_and_rows",
   "verbose": false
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
    "12",
    0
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
 "80": {
  "class_type": "Load LakonLab Adapter",
  "inputs": {
   "model": [
    "43",
    0
   ],
   "adapter_name": "pi_h3_2step_adapter.safetensors",
   "adapter_strength": 1.0
  }
 }
}
<<<AKHIR>>>

<<<BERKAS alat/rantai.sh>>>
#!/bin/bash
# rantai.sh - render klip H3 satu per satu dari klip/shot.tsv, BERHENTI di klip gagal pertama. Jalankan dari folder proyek.
#   bash alat/rantai.sh                          # semua baris shot.tsv
#   bash alat/rantai.sh s03-lorong s05-yogya     # hanya klip itu (nama = kolom 1 shot.tsv)
#   bash alat/rantai.sh --ulang s15-makam        # paksa render ulang klip itu dengan seed yang SAMA, ke nama versi baru
# Klip dikenali dari NAMA-nya di shot.tsv, bukan dari seed. Versi pertama: klip/render/<nama>-s<seed>.mp4,
# versi berikutnya klip/render/<nama>-s<seed>-v2.mp4, -v3, ... Versi lama tidak pernah ditimpa.
# Klip dilewati ("sudah") hanya kalau versi terakhirnya dibuat dari isi yang SAMA: teks prompt, gambar plat dan acuan
# (sidik md5), dan seed. Jadi "ganti satu hal saja" (plat ATAU satu kalimat prompt ATAU seed) cukup dengan mengganti
# hal itu lalu menjalankan rantai lagi: klip yang isinya berubah dirender ke versi baru, sisanya dilewati.
# Sesudah versi baru jadi, ganti "berkas" klip itu di film.json (baris PERBARUI di log).
# Pod belum siap (model/adapter/node piFlow belum ada): kirim.py menolak, tanpa cadangan.
# Hanya BlockSparseAttention yang punya cadangan (atensi padat, belum terukur), dan hanya dengan izin pemilik:
#   CADANGAN=1 bash alat/rantai.sh
# Tiap klip: prompt klip/prompt/<nama>.txt, Picture 1 = plat/<plat>.jpg, Picture 2.. = acuan/<acuan>.jpg (dipisah +),
# lembar 6 frame cek/<nama berkas klip>.jpg.
# Di latar (agar tahan terminal tertutup):
#   setsid nohup bash alat/rantai.sh > kerja/rantai.log 2>&1 < /dev/null &
#   PID-nya ditulis ke kerja/rantai.pid; tunggu dengan: while kill -0 $(cat kerja/rantai.pid) 2>/dev/null; do sleep 30; done
# Baris log: "kirim", "JADI", "GAGAL", ringkasan mesin/jadwal/atensi tiap klip, lalu "SELESAI-SEMUA" atau "SELESAI-SEMUA GAGAL di <nama>".
set -u
mkdir -p kerja klip/render cek
echo $$ > kerja/rantai.pid
URL=${URL:-http://127.0.0.1:8188}
[ -f klip/shot.tsv ] || { echo "GAGAL: klip/shot.tsv tidak ada (salin dari templat/shot.tsv)"; echo "SELESAI-SEMUA GAGAL di awal"; exit 1; }

DAFTAR=(); ULANG=" "
while [ $# -gt 0 ]; do
  case "$1" in
    --ulang) [ $# -ge 2 ] || { echo "GAGAL: --ulang butuh nama klip"; echo "SELESAI-SEMUA GAGAL di awal"; exit 1; }
             DAFTAR+=("$2"); ULANG+="$2 "; shift 2;;
    -*) echo "GAGAL: pilihan tidak dikenal: $1"; echo "SELESAI-SEMUA GAGAL di awal"; exit 1;;
    *) DAFTAR+=("$1"); shift;;
  esac
done
# (tanpa mapfile: bash 3.2 bawaan macOS belum punya)
if [ ${#DAFTAR[@]} -eq 0 ]; then
  while IFS= read -r n; do [ -n "$n" ] && DAFTAR+=("$n"); done < <(grep -v '^#' klip/shot.tsv | awk -F'\t' 'NF>=4 {print $1}')
fi
[ ${#DAFTAR[@]} -gt 0 ] || { echo "GAGAL: klip/shot.tsv tidak berisi baris klip"; echo "SELESAI-SEMUA GAGAL di awal"; exit 1; }

# putuskan NAMA SEED PAKSA PROMPT REF... -> satu baris: "SUDAH <mp4>" / "LANJUT <mp4>" / "BARU <mp4> <alasan>"
putuskan() {
python3 - "$@" <<'PY'
import hashlib, json, pathlib, re, sys
nama, seed, paksa, prompt, *refs = sys.argv[1:]
dasar = f"klip/render/{nama}-s{seed}"
def jalur(v):
    return pathlib.Path(dasar + (".mp4" if v == 1 else f"-v{v}.mp4"))
ada = set()
for p in pathlib.Path("klip/render").glob(f"{nama}-s{seed}*"):
    m = re.fullmatch(re.escape(f"{nama}-s{seed}") + r"(?:-v(\d+))?\.(mp4|json|kirim\.json)", p.name)
    if m:
        ada.add(int(m.group(1) or 1))
if not ada:
    print("BARU", jalur(1), "(pertama)"); sys.exit()
v = max(ada); k = jalur(v); j = k.with_suffix(".json")
if not (k.exists() and j.exists()):
    print("LANJUT", k); sys.exit()   # kiriman yang terputus: kirim.py melanjutkan job yang sama
if paksa == "1":
    print("BARU", jalur(v + 1), "(dipaksa --ulang, seed sama)"); sys.exit()
lama = json.loads(j.read_text(encoding="utf-8"))
teks = pathlib.Path(prompt).read_text(encoding="utf-8").strip()
kini = {"prompt": hashlib.sha256(teks.encode("utf-8")).hexdigest()[:16],
        "ref": [hashlib.md5(pathlib.Path(r).read_bytes()).hexdigest()[:12] for r in refs]}
sl = lama.get("sidik")
if sl is None:   # klip dari v1.0 (tanpa sidik): bandingkan jalur berkas saja
    berubah = [] if lama.get("ref") == refs else ["daftar plat/acuan"]
else:
    berubah = [] if sl.get("prompt") == kini["prompt"] else ["prompt"]
    if len(sl.get("ref", [])) != len(kini["ref"]):
        berubah.append("jumlah acuan")
    else:
        berubah += [("plat" if i == 0 else f"acuan {i}") for i, (a, b) in enumerate(zip(sl["ref"], kini["ref"])) if a != b]
if berubah:
    print("BARU", jalur(v + 1), "(berubah: " + ", ".join(berubah) + ")")
else:
    print("SUDAH", k)
PY
}

JADI_INI=()
ringkas() {
  if [ ${#JADI_INI[@]} -gt 0 ]; then
    echo "ringkasan klip yang dirender kali ini (mesin / jadwal / atensi yang benar-benar dipakai):"
    python3 - "${JADI_INI[@]}" <<'PY'
import json, sys
sys.path.insert(0, "alat"); sys.dont_write_bytecode = True
from kirim import MESIN, JADWAL   # nilai resep persis diambil dari kirim.py, supaya tidak ada dua salinan
cad = 0
for f in sys.argv[1:]:
    d = json.load(open(f, encoding="utf-8"))
    m, j, a = d.get("mesin", "?"), d.get("jadwal", "?"), d.get("atensi", "?")
    persis = (m, j, a) == (MESIN, JADWAL, "vsa")
    cad += not persis
    print(f"  {f[:-5]}.mp4  mesin {m}  jadwal {j}  atensi {a}  {d.get('detik_gpu', 0):.0f} dtk GPU" + ("" if persis else "  CADANGAN"))
if cad:
    print(f"PERINGATAN: {cad} klip memakai cadangan (bukan resep persis). Sampaikan ke pemilik.")
PY
  fi
}
gagal() { echo "GAGAL $1${2:+: $2}"; ringkas; echo "SELESAI-SEMUA GAGAL di $1 $(date +%T)"; exit 1; }

for N in "${DAFTAR[@]}"; do
  L=$(awk -F'\t' -v n="$N" '$1==n' klip/shot.tsv)
  [ -n "$L" ] || gagal "$N" "tidak ada di shot.tsv"
  P=$(echo "$L" | cut -f2); AC=$(echo "$L" | cut -f3); SEED=$(echo "$L" | cut -f4)
  REF=("plat/$P.jpg")
  if [ "$AC" != "-" ]; then for x in ${AC//+/ }; do REF+=("acuan/$x.jpg"); done; fi
  for r in "klip/prompt/$N.txt" "${REF[@]}"; do
    [ -s "$r" ] || gagal "$N" "berkas tidak ada: $r"
  done
  PAKSA=0; case "$ULANG" in *" $N "*) PAKSA=1;; esac
  KEP=$(putuskan "$N" "$SEED" "$PAKSA" "klip/prompt/$N.txt" "${REF[@]}") \
    || gagal "$N" "tidak bisa membaca versi klip"
  OUT=$(echo "$KEP" | awk '{print $2}')
  case "$KEP" in
    SUDAH*) echo "sudah $N ($OUT, isi sama)"; continue;;
    *) echo "versi $N: $(echo "$KEP" | cut -d' ' -f1) $(echo "$KEP" | cut -d' ' -f3-)";;
  esac
  ARGS=(); for r in "${REF[@]}"; do ARGS+=(--ref "$r"); done
  echo "kirim $N -> $OUT $(date +%T)"
  python3 alat/kirim.py --url "$URL" --prompt "klip/prompt/$N.txt" "${ARGS[@]}" --seed "$SEED" --keluar "$OUT"
  if [ $? -ne 0 ] || [ ! -s "$OUT" ] || [ ! -s "${OUT%.mp4}.json" ]; then gagal "$N"; fi
  B=$(basename "${OUT%.mp4}")
  bash alat/strip.sh "$OUT" "cek/$B.jpg"
  echo "JADI $N $OUT $(date +%T)"
  case "$B" in *-v[0-9]*) echo "PERBARUI film.json: klip $N -> \"berkas\": \"$OUT\"";; esac
  JADI_INI+=("${OUT%.mp4}.json")
done
ringkas
echo "SELESAI-SEMUA $(date +%T)"
<<<AKHIR>>>

<<<BERKAS alat/strip.sh>>>
#!/bin/bash
# strip.sh KLIP.mp4 [KELUAR.jpg] - lembar 6 frame (0,2 / 1,6 / 3,0 / 4,4 / 5,8 / 7,6 dtk) berjajar, untuk diperiksa SEBELUM rakit.
# Yang dicari: wajah tokoh nyata terlihat (harus dari belakang), wajah bule/India pada orang Indonesia, benda/orang yang muncul
# lalu hilang, tulisan/logo, asap atau kabut yang tidak diminta, kamera yang bergeser, bendera dengan warna salah.
set -e
F="$1"; O="${2:-cek/$(basename "${1%.mp4}").jpg}"
[ -s "$F" ] || { echo "GAGAL: klip tidak ada: $F"; exit 1; }
mkdir -p "$(dirname "$O")"
T=$(mktemp -d)
i=0; for t in 0.2 1.6 3.0 4.4 5.8 7.6; do ffmpeg -v error -y -ss $t -i "$F" -frames:v 1 -vf scale=270:-2 "$T/$i.jpg"; i=$((i+1)); done
ffmpeg -v error -y $(for j in 0 1 2 3 4 5; do echo -i "$T/$j.jpg"; done) -filter_complex hstack=inputs=6 "$O"
rm -r "$T"
echo "lembar $O"
<<<AKHIR>>>

<<<BERKAS alat/pasca.py>>>
#!/usr/bin/env python3
"""pasca.py - haluskan klip H3 mentah jadi 60 fps (RIFE), lalu tajamkan 2x (DLSS5), semuanya DI POD.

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
TAG = "pasca-" + uuid.uuid4().hex[:6]; ANT = f"{C}/output/sejarah"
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
         "6": simpan(f"sejarah/{TAG}-r{i:02d}", ["3", 0])}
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
         "6": simpan(f"sejarah/{TAG}-d{i:02d}", ["7", 0])}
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
"""suara.py - pilih narator di ElevenLabs, lalu buat SATU take narasi (voice over) seluruh video sekali jalan.

Memilih suara (sekali per seri; pemilik yang mendengar dan memutuskan):
  python3 alat/suara.py cari [--bahasa id] [--gender male] [--usia middle_aged] [--kata "storyteller"] [--n 20]
        Voice Library (GET /v1/shared-voices). Mencetak daftar bernomor (nama, umur, aksen, kegunaan, deskripsi,
        jumlah pemakai) dan menyimpannya di kerja/suara-cari.json. Gratis.
  python3 alat/suara.py dengar 3 7 12
        Unduh contoh suara bawaan Voice Library (preview, utamakan contoh berbahasa Indonesia) nomor itu ke
        suara/audisi/. Gratis. Pemilik MENDENGARKAN sendiri; agen yang tidak bisa mendengar audio tidak menilai suara.
  python3 alat/suara.py tambah 7 [nama-baru]
        Masukkan suara nomor itu ke akun pemilik (POST /v1/voices/add/...). Mencetak voice_id untuk dipakai di bawah.
        Tanya pemilik dulu (memakai satu slot suara di akunnya).
  python3 alat/suara.py daftar [--bahasa id] [--gender male]
        Suara yang SUDAH ada di akun (GET /v1/voices), dengan voice_id-nya.
  python3 alat/suara.py audisi <voice_id> [--teks berkas.txt]
        Satu contoh pendek dengan naskahmu sendiri (bawaan: paragraf pertama suara/vo.txt, maks ±300 huruf) ke
        suara/audisi/<voice_id>.mp3. BERBAYAR kecil (kredit TTS): minta izin, paling banyak 2-3 calon.
  Catatan jujur: subperintah cari/dengar/tambah/daftar/audisi ditulis dari kode SDK Python resmi ElevenLabs (Nov 2026) dan diuji
  dengan server tiruan, belum dengan API asli. Kalau ditolak, pilih suara lewat situs (Voices > Explore > filter bahasa
  Indonesia > Add to my voices), lalu salin voice_id dari halaman suaranya.

Membuat narasi:
  python3 alat/suara.py <voice_id> suara/vo.txt suara/vo.mp3 [--stability 0.35] [--model eleven_v4] [--hening 0.6]

Setelan produksi (terukur, Shorts profil Nov 2026): model eleven_v4, language_code "id", stability 0,35, similarity 0,8,
tag ekspresi bahasa Inggris di depan kalimat ([serious, intrigued documentary narrator], [curious], [pause] ...).
Biaya terukur (uji Nov 2026): vo.txt 2.314 huruf termasuk tag = 1.018 kredit eleven_v4.
Hasil: suara/vo-raw.mp3 (mentah dari ElevenLabs) dan suara/vo.mp3 = mentah + hening 0,6 dtk di depan
(kartu hook di frame 0 terbaca dulu sebelum narator bicara). Scribe (alat/kata.py) dijalankan pada vo.mp3 yang SUDAH
diberi hening, supaya jam kata cocok dengan video.
Kalau paket ElevenLabs-mu belum punya eleven_v4: --model eleven_v3 (belum terukur di resep ini).
Satu take saja. Ulang hanya kalau kata hilang/terpotong (cek dengan alat/kata.py) atau pemilik minta revisi.
Kunci: ELEVENLABS_API_KEY atau baris pertama ~/.elevenlabs_key. Kunci tidak pernah dicetak. Berbayar: minta izin dulu.
"""
import argparse, json, os, pathlib, re, subprocess, sys, urllib.error, urllib.parse, urllib.request

API = os.environ.get("EL_API", "https://api.elevenlabs.io").rstrip("/")   # diganti hanya untuk uji
CARI = pathlib.Path("kerja/suara-cari.json")
AUDISI = pathlib.Path("suara/audisi")


def kunci():
    k = os.environ.get("ELEVENLABS_API_KEY") or ""
    if not k:
        f = pathlib.Path.home() / ".elevenlabs_key"
        if not f.exists():
            sys.exit("BELUM ADA KUNCI: simpan kunci ElevenLabs di ~/.elevenlabs_key (lihat bab Suara di berkas resep)")
        k = f.read_text().split()[0]
    return k


def panggil(jalur, data=None, mentah=False, url=None):
    req = urllib.request.Request(url or API + jalur, data=None if data is None else json.dumps(data).encode(),
                                 headers={"xi-api-key": kunci(), **({} if data is None else {"Content-Type": "application/json"})})
    try:
        r = urllib.request.urlopen(req, timeout=600).read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs menolak ({e.code}): {e.read().decode()[:800]}")
    return r if mentah else json.loads(r)


def tts(voice_id, teks, model, stability, similarity):
    badan = {"text": teks, "model_id": model, "language_code": "id",
             "voice_settings": {"stability": stability, "similarity_boost": similarity}}
    return panggil(f"/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128", badan, mentah=True)


def nama_berkas(s):
    return re.sub(r"[^A-Za-z0-9_-]+", "-", s).strip("-")[:40] or "suara"


def pilih(nomor):
    if not CARI.exists():
        sys.exit("Belum ada hasil pencarian: jalankan dulu  python3 alat/suara.py cari ...")
    vs = json.loads(CARI.read_text(encoding="utf-8"))
    out = []
    for n in nomor:
        if not (n.isdigit() and 1 <= int(n) <= len(vs)):
            sys.exit(f"nomor {n} tidak ada di hasil pencarian terakhir (1-{len(vs)})")
        out.append((int(n), vs[int(n) - 1]))
    return out


def sub_cari(argv):
    a = argparse.ArgumentParser(prog="suara.py cari")
    a.add_argument("--bahasa", default="id"); a.add_argument("--gender", default="male")
    a.add_argument("--usia", default=""); a.add_argument("--kata", default=""); a.add_argument("--n", type=int, default=20)
    o = a.parse_args(argv)
    q = {"page_size": o.n, "language": o.bahasa, "gender": o.gender, "age": o.usia, "search": o.kata}
    d = panggil("/v1/shared-voices?" + urllib.parse.urlencode({k: v for k, v in q.items() if v}))
    vs = d.get("voices", [])
    CARI.parent.mkdir(parents=True, exist_ok=True)
    CARI.write_text(json.dumps(vs, ensure_ascii=False, indent=1), encoding="utf-8")
    if not vs:
        sys.exit("Tidak ada suara yang cocok. Longgarkan saringan (--usia, --kata) atau cari di situs ElevenLabs.")
    for i, v in enumerate(vs, 1):
        bhs = [x.get("language") for x in v.get("verified_languages") or []]
        print(f"{i:2d}. {v.get('name', '?')}  [{v.get('gender', '')}, {v.get('age', '')}, {v.get('accent', '')}, "
              f"{v.get('use_case', '')}]  dipakai {v.get('cloned_by_count', 0)} orang"
              + ("  terverifikasi id" if "id" in bhs else ""))
        desk = re.sub(r"\s+", " ", v.get("description") or "").strip()
        if desk:
            print(f"    {desk[:160]}")
    print(f"tersimpan {CARI}. Lanjut: python3 alat/suara.py dengar <nomor>...  (pilih 3-5 yang cocok kriteria §6.1)")


def sub_dengar(argv):
    AUDISI.mkdir(parents=True, exist_ok=True)
    for n, v in pilih(argv):
        url = next((x.get("preview_url") for x in v.get("verified_languages") or []
                    if x.get("language") == "id" and x.get("preview_url")), None) or v.get("preview_url")
        if not url:
            print(f"{n}. {v.get('name')}: tidak ada contoh suara"); continue
        p = AUDISI / f"{n:02d}-{nama_berkas(v.get('name', 'suara'))}-contoh.mp3"
        p.write_bytes(urllib.request.urlopen(url, timeout=120).read())
        print(f"{n}. {v.get('name')} -> {p}")
    print("Minta pemilik MENDENGARKAN berkas-berkas itu dan memilih satu. Contoh bawaan bisa berbahasa lain; "
          "untuk mendengar naskahmu sendiri: tambah, lalu audisi (berbayar kecil).")


def sub_tambah(argv):
    if not argv:
        sys.exit("pakai: suara.py tambah <nomor> [nama-baru]")
    (n, v), = pilih(argv[:1])
    baru = argv[1] if len(argv) > 1 else f"narator-{nama_berkas(v.get('name', 'suara'))}"
    d = panggil(f"/v1/voices/add/{v['public_owner_id']}/{v['voice_id']}", {"new_name": baru})
    print(f"DITAMBAHKAN {v.get('name')} sebagai «{baru}». voice_id untuk akunmu: {d.get('voice_id')}")
    print("Catat voice_id itu di RESEP.md. Lanjut (berbayar kecil): python3 alat/suara.py audisi <voice_id>")


def sub_daftar(argv):
    a = argparse.ArgumentParser(prog="suara.py daftar")
    a.add_argument("--bahasa", default=""); a.add_argument("--gender", default="")
    o = a.parse_args(argv)
    for v in panggil("/v1/voices").get("voices", []):
        lb = v.get("labels") or {}
        if o.bahasa and lb.get("language") != o.bahasa:
            continue
        if o.gender and lb.get("gender") != o.gender:
            continue
        desk = re.sub(r"\s+", " ", v.get("description") or "").strip()[:100]
        print(f"{v.get('voice_id')}  {v.get('name')}  [{', '.join(f'{k}={x}' for k, x in lb.items())}]  {desk}")


def sub_audisi(argv):
    a = argparse.ArgumentParser(prog="suara.py audisi")
    a.add_argument("voice_id"); a.add_argument("--teks", default="suara/vo.txt"); a.add_argument("--model", default="eleven_v4")
    o = a.parse_args(argv)
    t = pathlib.Path(o.teks)
    if not t.exists():
        sys.exit(f"{o.teks} belum ada: tulis vo.txt dulu (§6.2), atau --teks <berkas berisi satu-dua kalimat>")
    teks = t.read_text(encoding="utf-8").strip().split("\n\n")[0][:300]
    AUDISI.mkdir(parents=True, exist_ok=True)
    p = AUDISI / f"audisi-{nama_berkas(o.voice_id)}.mp3"
    p.write_bytes(tts(o.voice_id, teks, o.model, 0.35, 0.8))
    print(f"JADI {p} ({len(teks)} huruf, berbayar kecil). Minta pemilik mendengarkan.")


SUB = {"cari": sub_cari, "dengar": sub_dengar, "tambah": sub_tambah, "daftar": sub_daftar, "audisi": sub_audisi}
if len(sys.argv) > 1 and sys.argv[1] in SUB:
    SUB[sys.argv[1]](sys.argv[2:])
    sys.exit()

a = argparse.ArgumentParser()
a.add_argument("voice_id"); a.add_argument("teks"); a.add_argument("keluar")
a.add_argument("--stability", type=float, default=0.35)
a.add_argument("--similarity", type=float, default=0.8)
a.add_argument("--model", default="eleven_v4")
a.add_argument("--hening", type=float, default=0.6, help="detik hening di depan vo.mp3")
o = a.parse_args()

teks = pathlib.Path(o.teks).read_text(encoding="utf-8").strip()
if len(teks) > 4800:
    print(f"PERINGATAN: teks {len(teks)} huruf; kalau ElevenLabs menolak karena terlalu panjang, pecah per bab dan sambung dengan ffmpeg")
data = tts(o.voice_id, teks, o.model, o.stability, o.similarity)
keluar = pathlib.Path(o.keluar); keluar.parent.mkdir(parents=True, exist_ok=True)
mentah = keluar.with_name(keluar.stem + "-raw.mp3"); mentah.write_bytes(data)
ms = int(o.hening * 1000)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mentah), "-af", f"adelay={ms}:all=1", "-ar", "44100",
                "-c:a", "libmp3lame", "-b:a", "192k", str(keluar)], check=True)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(keluar)],
                           capture_output=True, text=True).stdout or 0)
print(f"JADI {keluar} ({dur:.1f} dtk, termasuk hening {o.hening} dtk di depan). Lanjut: python3 alat/kata.py {keluar} suara/naskah.txt")
<<<AKHIR>>>

<<<BERKAS alat/kata.py>>>
#!/usr/bin/env python3
"""kata.py - cap waktu per kata narasi lewat ElevenLabs Scribe, lalu periksa take-nya sebelum dirakit.

  python3 alat/kata.py suara/vo.mp3 suara/naskah.txt [--json suara/kata.json]

naskah.txt = naskah polos tanpa tag [ekspresi]. Hasil suara/kata.json = jawaban Scribe apa adanya (words: text, start, end,
type). Itu yang dibaca alat/bangun-film.py untuk subtitle karaoke dan untuk memasang awal tiap klip di kata narasi.
Yang dicetak:
  - kata naskah yang HILANG atau BERBEDA (difflib); selisih angka-vs-kata ("52" vs "lima puluh dua") wajar, bukan alarm;
  - kata yang Scribe tulis lain dari naskah (nama orang/tempat): masukkan ke "ganti_kata" di film.json;
  - tempo (kata/dtk) dan jeda > 0,7 dtk (kalimat yang tersambung terdengar aneh; jeda seragam terasa kaku);
  - panjang narasi (kata pertama sampai kata terakhir) dibanding ukuran yang tayang, 92-115 dtk;
  - detik kata terakhir selesai = dasar "vo_akhir", "akhir.mulai", dan "total" di film.json (kartu akhir 5,5 dtk).
naskah.txt memakai ANGKA seperti Scribe menulisnya ("1965", "8 Juni 1921"); vo.txt memakai kata ("sembilan belas enam puluh lima").
Kunci: ELEVENLABS_API_KEY atau baris pertama ~/.elevenlabs_key (tidak pernah dicetak). Berbayar kecil (hitungan menit audio).
"""
import argparse, difflib, json, os, pathlib, re, subprocess, sys

a = argparse.ArgumentParser()
a.add_argument("audio"); a.add_argument("naskah")
a.add_argument("--json", default="suara/kata.json"); a.add_argument("--bahasa", default="ind")
o = a.parse_args()
kunci = os.environ.get("ELEVENLABS_API_KEY") or ""
if not kunci:
    f = pathlib.Path.home() / ".elevenlabs_key"
    if not f.exists():
        sys.exit("BELUM ADA KUNCI: simpan kunci ElevenLabs di ~/.elevenlabs_key")
    kunci = f.read_text().split()[0]
r = subprocess.run(["curl", "-s", "-X", "POST", "-H", f"xi-api-key: {kunci}", "https://api.elevenlabs.io/v1/speech-to-text",
                    "-F", "model_id=scribe_v1", "-F", f"language_code={o.bahasa}", "-F", "timestamps_granularity=word",
                    "-F", f"file=@{o.audio}"], capture_output=True, text=True)
try:
    d = json.loads(r.stdout or "{}")
except json.JSONDecodeError:
    sys.exit("SCRIBE GAGAL: " + r.stdout[:400])
if "words" not in d:
    sys.exit("SCRIBE GAGAL: " + r.stdout[:400])
pathlib.Path(o.json).parent.mkdir(parents=True, exist_ok=True)
pathlib.Path(o.json).write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")

bersih = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
kata = [w for w in d["words"] if w.get("type") == "word" and bersih(w["text"])]
naskah = [bersih(x) for x in re.sub(r"\[[^\]]*\]", " ", pathlib.Path(o.naskah).read_text(encoding="utf-8")).split() if bersih(x)]
dengar = [bersih(w["text"]) for w in kata]
print(f"{len(kata)} kata terdengar, {len(naskah)} kata naskah")
hilang, beda = [], []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, naskah, dengar, autojunk=False).get_opcodes():
    if op == "delete":
        hilang.append(" ".join(naskah[i1:i2]))
    elif op == "replace":
        beda.append((" ".join(naskah[i1:i2]), " ".join(w["text"] for w in kata[j1:j2]), kata[j1]["start"]))
    elif op == "insert":
        beda.append(("(tidak ada)", " ".join(w["text"] for w in kata[j1:j2]), kata[j1]["start"]))
for h in hilang:
    print("HILANG dari take:", h)
for n, t, s in beda:
    angka = bool(re.search(r"\d", t))
    print(f"{'beda (angka, wajar)' if angka else 'BEDA'} di {s:6.2f} dtk: naskah «{n}» / Scribe «{t}»")
durasi = kata[-1]["end"] - kata[0]["start"] if kata else 0
jeda = [(kata[i]["end"], kata[i + 1]["start"] - kata[i]["end"]) for i in range(len(kata) - 1) if kata[i + 1]["start"] - kata[i]["end"] > 0.7]
print(f"tempo {len(kata) / max(durasi, 0.1):.2f} kata/dtk (video profil yang tayang: 1,94-2,05; uji Nov 2026: 1,92)")
print(f"narasi {durasi:.1f} dtk dari {len(naskah)} kata naskah.txt (ukuran yang tayang: 92-115 dtk)"
      + ("" if 92 <= durasi <= 115 else f"  PERINGATAN: di luar 92-115 dtk; pendekkan/panjangkan naskah ±{abs(durasi - (115 if durasi > 115 else 92)) * 1.92:.0f} kata"))
print(f"jeda > 0,7 dtk: {len(jeda)} (video yang tayang: 2-8 kali)  " + " ".join(f"{t:.1f}({j:.1f})" for t, j in jeda[:30]))
print(f"kata pertama mulai {kata[0]['start']:.2f} dtk, kata terakhir selesai {kata[-1]['end']:.2f} dtk "
      f"-> film.json: vo_akhir {kata[-1]['end'] + 0.2:.1f}, akhir.mulai {kata[-1]['end'] + 0.4:.1f}, total {kata[-1]['end'] + 5.9:.1f} "
      f"(musik: python3 alat/musik.py musik/gaya.txt {kata[-1]['end'] + 5.9:.1f} musik/musik.mp3)")
print(f"tersimpan {o.json}")
print("VONIS: " + ("ULANG TAKE (ada kata hilang)" if hilang else "LOLOS (dengarkan juga bersama pemilik)"))
sys.exit(1 if hilang else 0)
<<<AKHIR>>>

<<<BERKAS alat/musik.py>>>
#!/usr/bin/env python3
"""musik.py - satu musik latar instrumental lewat ElevenLabs Music, lalu periksa per detik bagian yang DIPAKAI video.

  python3 alat/musik.py musik/gaya.txt <total_video> musik/musik.mp3      # minta lagu total_video + 18 dtk (berbayar)
  python3 alat/musik.py --cek musik/musik.mp3 <total_video>               # periksa lagu yang sudah ada (gratis; juga Mixkit/Suno)

<total_video> = "total" di film.json (kata terakhir selesai + 0,4 + 5,5 dtk kartu akhir; kata.py mencetaknya).
Lagu SENGAJA lebih panjang dari video: lagu buatan AI memudar di ±10 dtk terakhirnya walau gaya.txt menulis "no fade out"
(terukur Nov 2026: lagu 124,2 dtk untuk video 122,2 dtk mulai turun di dtk 113 dan hampir senyap di dtk 118-122, persis di
kartu akhir; lagu 140 dtk untuk video yang sama baru turun di dtk 133). mix.sh memotong lagu di akhir video dan memberi
fade 2 dtk sendiri. Tambahan bawaan 18 dtk (TAMBAH=<dtk> untuk mengubah).
Yang diperiksa, hanya di bagian 0..total_video (bagian sesudahnya dibuang mix.sh):
  - UJUNG: 5 dtk terakhir sebelum video selesai tidak boleh meredup. Kalau meredup: DITOLAK (keluar 1), buat lagu lebih panjang.
  - TENGAH: detik yang >12 dB di bawah median (2 dtk pertama dilewati: awal lagu wajar naik pelan): PERINGATAN, dengarkan dulu.
  - Lagu lebih pendek dari video: PERINGATAN (mix.sh menyambung awal lagu dengan crossfade; lebih baik buat yang lebih panjang).
Bagian yang meredup sebelum waktunya: buat ulang (nama baru, mis. musik-v2.mp3) dengan kalimat
"plays continuously at the same steady volume from the first second to the last, no fade out, no ending, no silence".
Lagu baru untuk tiap video; jangan memakai ulang lagu video lain (penonton mengenalinya).
Berbayar: minta izin pemilik dulu. Kunci: ELEVENLABS_API_KEY atau ~/.elevenlabs_key (tidak pernah dicetak).
Tanpa ElevenLabs: lagu gratis Mixkit (mixkit.co/free-stock-music), atau Suno dari akun pemilik sendiri; periksa dengan --cek.
"""
import json, math, os, pathlib, subprocess, sys, urllib.error, urllib.request

UJUNG, AWAL, AMBANG = 5, 2, 12.0


def rms_per_detik(p):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(p), "-af", "aresample=48000,asetnsamples=n=48000,astats=metadata=1:reset=1,"
                        "ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"], capture_output=True, text=True).stderr
    out = []
    for x in r.splitlines():
        if "RMS_level=" in x:
            v = x.split("=")[1].strip()
            out.append(-120.0 if "inf" in v else float(v))
    return out


def durasi(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip() or 0)


def periksa(p, total):
    """-> kode keluar: 0 lolos (mungkin dengan PERINGATAN), 1 DITOLAK"""
    rms, dl = rms_per_detik(p), durasi(p)
    if not rms:
        print(f"GAGAL: tidak bisa membaca audio {p}"); return 1
    n = min(len(rms), math.ceil(total))          # detik ke-i = [i, i+1)
    dipakai = rms[:n]
    med = sorted(dipakai)[len(dipakai) // 2]
    print(f"lagu {dl:.1f} dtk, video {total:.1f} dtk, bagian dipakai 0-{min(dl, total):.1f} dtk, median {med:.1f} dB")
    kode = 0
    if dl < total + 1:
        print(f"PERINGATAN: lagu ({dl:.1f} dtk) tidak lebih panjang dari video ({total:.1f} dtk). mix.sh akan menyambung awal "
              f"lagu dengan crossfade, dan ujung alami lagu jatuh di akhir video. Lebih aman: lagu {total + 18:.0f} dtk.")
    ujung = list(range(max(AWAL, n - UJUNG), n))
    rentang = f"{ujung[0]}-{min(ujung[-1] + 1, total):g}"
    redup = [i for i in ujung if dipakai[i] < med - AMBANG]
    rata = sum(dipakai[i] for i in ujung) / max(1, len(ujung))
    if redup or rata < med - AMBANG / 2:
        print(f"DITOLAK: ujung lagu meredup tepat sebelum video selesai (dtk {rentang}: "
              + " ".join(f"{dipakai[i]:.0f}" for i in ujung) + f" dB, median {med:.0f}). Kartu akhir akan sunyi.\n"
              f"  Buat lagu yang lebih panjang (video + 18 dtk = {total + 18:.0f} dtk) dengan nama baru, lalu --cek lagi.")
        kode = 1
    tengah = [i for i in range(AWAL, max(AWAL, n - UJUNG)) if dipakai[i] < med - AMBANG]
    if tengah:
        print(f"PERINGATAN: bagian sepi di tengah, detik {tengah}. Dengarkan dulu; kalau mengganggu, buat ulang dengan kalimat "
              "'no fade out ...'.")
    if kode == 0:
        print(f"LOLOS: ujung lagu (dtk {rentang}) rata-rata {rata:.0f} dB, tidak meredup." +
              ("" if tengah else " Tidak ada bagian sepi di tengah."))
    return kode


if len(sys.argv) == 4 and sys.argv[1] == "--cek":
    sys.exit(periksa(pathlib.Path(sys.argv[2]), float(sys.argv[3])))
if len(sys.argv) != 4 or sys.argv[1].startswith("-"):
    sys.exit(__doc__)
gaya, total, keluar = pathlib.Path(sys.argv[1]).read_text().strip(), float(sys.argv[2]), pathlib.Path(sys.argv[3])
if keluar.exists():
    sys.exit(f"GAGAL: {keluar} sudah ada. Versi baru = nama baru (mis. {keluar.stem}-v2{keluar.suffix}).")
detik = total + float(os.environ.get("TAMBAH", 18))
kunci = os.environ.get("ELEVENLABS_API_KEY") or pathlib.Path.home().joinpath(".elevenlabs_key").read_text().split()[0]
badan = {"prompt": gaya, "music_length_ms": int(detik * 1000), "model_id": "music_v1", "force_instrumental": True}
req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", data=json.dumps(badan).encode(),
                             headers={"xi-api-key": kunci, "Content-Type": "application/json"})
try:
    data = urllib.request.urlopen(req, timeout=600).read()
except urllib.error.HTTPError as e:
    sys.exit(f"GAGAL ElevenLabs Music {e.code}: {e.read().decode()[:600]}")
keluar.parent.mkdir(parents=True, exist_ok=True); keluar.write_bytes(data)
print(f"JADI {keluar} (diminta {detik:.0f} dtk untuk video {total:.1f} dtk)")
sys.exit(periksa(keluar, total))
<<<AKHIR>>>

<<<BERKAS alat/gambar.sh>>>
#!/bin/bash
# gambar.sh <jenis> <nama>... - buat plat lokasi / acuan tokoh lewat Codex CLI dari prompt tulisan tangan, satu gambar per nama.
#   bash alat/gambar.sh plat s01-koridor            # prompt plat/p/s01-koridor.txt  -> plat/s01-koridor.jpg
#   bash alat/gambar.sh acuan tokoh-belakang        # prompt acuan/p/tokoh-belakang.txt -> acuan/tokoh-belakang.jpg
# Codex harus sudah login (codex --version; codex login). Model gambar: MODEL=<nama> (bawaan gpt-6.2-sol, yang dipakai
# produksi; pakai model gambar terbaik yang ada di akunmu). Satu dulu: buat satu, lihat, baru sisanya.
# Sisanya boleh paralel, 3 proses sekaligus dengan daftar nama berbeda (terukur Nov 2026: 3 x 5 plat = ±4,4 menit, 44-98 dtk per gambar):
#   bash alat/gambar.sh plat s02 s03 s04 s05 s06 > kerja/gambar-1.log 2>&1 &   (lalu -2, -3 dengan nama lain; tunggu ketiganya)
# Jalan B tanpa Codex: tempel isi prompt ke Nano Banana (aplikasi Gemini), unduh ukuran penuh, simpan ke jalur yang sama.
set -u
J="${1:?pakai: gambar.sh plat|acuan <nama>...}"; shift
MODEL=${MODEL:-gpt-6.2-sol}
case "$J" in plat|acuan) ;; *) echo "jenis harus plat atau acuan"; exit 1;; esac
for N in "$@"; do
  P="$J/p/$N.txt"; [ -s "$P" ] || { echo "GAGAL $N: prompt $P belum ada"; exit 1; }
  [ -s "$J/$N.jpg" ] && { echo "sudah $J/$N.jpg (versi baru = nama baru)"; continue; }
  K="kerja/gambar/$J-$N"; mkdir -p "$K"
  ( cd "$K" && codex exec -m "$MODEL" --skip-git-repo-check --sandbox workspace-write \
      "Use \$imagegen to make the image described below, saved in the current folder. Reply with only the file path.

$(cat "../../../$P")" < /dev/null > codex.log 2>&1 )
  F=$(ls -t "$K"/*.png "$K"/*.jpg "$K"/*.webp 2>/dev/null | head -1)
  [ -n "$F" ] || { echo "GAGAL $N: Codex tidak menghasilkan gambar (lihat $K/codex.log)"; exit 1; }
  ffmpeg -v error -y -i "$F" -q:v 2 "$J/$N.jpg"
  echo "JADI $J/$N.jpg (dari $F)"
done
<<<AKHIR>>>

<<<BERKAS alat/foto-commons.py>>>
#!/usr/bin/env python3
"""foto-commons.py "File:Nama berkas.jpg" [folder] - unduh SATU foto arsip dari Wikimedia Commons beserta lisensinya.

  python3 alat/foto-commons.py "File:Contoh potret resmi.jpg" foto-arsip/
  python3 alat/foto-commons.py "File:..." foto-arsip/ --izinkan-cc     # CC BY / CC BY-SA juga boleh (kredit WAJIB tampil)

Dipakai HANYA untuk hook 0-3 dtk (foto asli tokoh/peristiwa) dan kerumunan nyata. Foto ini TIDAK PERNAH dijadikan acuan
gambar ke Codex/Nano Banana atau ke H3; acuan tokoh dibuat dari deskripsi teks (lihat templat/gambar-tokoh-belakang.txt).
Bawaan: hanya domain publik / CC0 yang diterima. Hasil: <folder>/<nama>.jpg/.png (lebar maks 2000 px) dan satu baris di
<folder>/LISENSI.txt (judul, pembuat, lisensi, JENIS lisensi dari templat halaman berkasnya, tautan). Baris itu disalin ke
kredit kartu akhir dan caption.
Jenis lisensi: Commons menulis "Public domain" baik untuk domain publik di seluruh dunia maupun yang hanya berlaku di satu
negara. Skrip membaca templat lisensi halaman berkas (PD-IDGov, PD-Indonesia, PD-US..., CC0, CC-BY...). Templat domain publik
khusus Indonesia (contoh {{PD-IDGov}}: karya terbitan pemerintah, Pasal 43 UU 28/2014) tanpa templat domain publik untuk
negara lain = domain publik DI INDONESIA; statusnya di luar Indonesia tidak dinyatakan. Skrip tetap menerimanya, mencatat
jenisnya, dan memberi PERINGATAN supaya pemilik yang memutuskan.
Wikimedia meminta User-Agent yang jelas; isi variabel WIKI_UA dengan nama alatmu + kontakmu sendiri kalau mau.
(Pembacaan templat ini baru diuji dengan jawaban API tiruan, belum dengan Commons langsung; kalau baris "jenis" kosong,
buka halaman berkasnya dan baca kotak lisensinya sendiri.)
"""
import html, json, os, pathlib, re, sys, urllib.parse, urllib.request

a = [x for x in sys.argv[1:] if not x.startswith("--")]
if not a:
    sys.exit(__doc__)
judul = a[0] if a[0].startswith("File:") else "File:" + a[0]
folder = pathlib.Path(a[1] if len(a) > 1 else "foto-arsip"); folder.mkdir(parents=True, exist_ok=True)
UA = os.environ.get("WIKI_UA", "SejarahAI-resep/1.1 (pemakaian pribadi; python-urllib)")
API = os.environ.get("COMMONS_API", "https://commons.wikimedia.org/w/api.php")   # diganti hanya untuk uji


def ambil(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()


q = urllib.parse.urlencode({"action": "query", "titles": judul, "prop": "imageinfo|templates", "iiprop": "url|extmetadata",
                            "iiurlwidth": 2000, "tlnamespace": 10, "tllimit": "max", "format": "json"})
d = json.loads(ambil(API + "?" + q))
hal = next(iter(d["query"]["pages"].values()))
if "imageinfo" not in hal:
    sys.exit(f"GAGAL: {judul} tidak ada di Commons (salin judul persis dari halaman berkasnya, diawali File:)")
ii = hal["imageinfo"][0]; meta = ii.get("extmetadata", {})
teks = lambda k: re.sub(r"<[^>]+>", "", html.unescape(meta.get(k, {}).get("value", ""))).strip()
lis = teks("LicenseShortName"); pembuat = teks("Artist") or teks("Credit") or "-"
pd = re.search(r"public domain|^pd|cc0", lis, re.I)
cc = re.search(r"^cc[ -]by", lis, re.I)
# jenis lisensi dari templat halaman berkas (Template:PD-..., Template:Cc-zero, Template:Cc-by-...)
tpl = [x["title"].split(":", 1)[-1] for x in hal.get("templates", [])]
jenis = [x for x in tpl if re.match(r"(PD-|Cc-zero|CC0|Cc-by|CC-BY)", x, re.I) and not re.search(r"/|^PD-?notice|-layout$", x, re.I)]
pd_id = [x for x in jenis if re.match(r"PD-(IDGov|Indonesia|ID\b|RI\b)", x, re.I)]
# hanya templat yang DIKENAL berlaku di luar Indonesia yang meredam peringatan (templat PD- lain yang tidak dikenal tidak)
pd_lain = [x for x in jenis if re.match(r"(PD-US|PD-USGov|PD-old|PD-1996|PD-expired|PD-anon-70|PD-anon-expired|PD-author|PD-self|PD-ineligible|PD-text|PD-shape|Cc-zero|CC0)", x, re.I)]
if pd_id and not pd_lain:
    lis_catat = f"{lis} ({', '.join(pd_id)}: domain publik di Indonesia; status di luar Indonesia tidak dinyatakan)"
elif jenis:
    lis_catat = f"{lis} ({', '.join(jenis[:4])})"
else:
    lis_catat = f"{lis} (jenis tidak terbaca: cek halaman berkas)"
if not pd and not (cc and "--izinkan-cc" in sys.argv):
    sys.exit(f"DITOLAK: lisensi «{lis}» bukan domain publik/CC0. Cari foto lain, atau --izinkan-cc kalau CC BY/BY-SA "
             f"dan kreditnya ditampilkan. Halaman: {ii.get('descriptionurl')}")
url = ii.get("thumburl") or ii["url"]
nama = re.sub(r"[^A-Za-z0-9._-]+", "-", pathlib.Path(judul[5:]).stem).strip("-") or "foto"
ext = pathlib.Path(urllib.parse.urlparse(url).path).suffix.lower() or ".jpg"   # thumbnail PNG tetap .png
keluar = folder / (nama + ext)
keluar.write_bytes(ambil(url))
baris = f"{keluar.name} = {judul}, Wikimedia Commons, {pembuat}, {lis_catat}, {ii.get('descriptionurl')}\n"
with open(folder / "LISENSI.txt", "a", encoding="utf-8") as f:
    f.write(baris)
print("JADI", keluar, "|", baris.strip())
if pd_id and not pd_lain:
    print(f"PERINGATAN: {', '.join(pd_id)} = domain publik DI INDONESIA saja; tidak ada templat domain publik untuk negara lain. "
          "Platform unggah (YouTube, Meta, TikTok) bukan perusahaan Indonesia. Tanyakan pemilik: pakai foto ini, atau cari foto "
          "berlisensi PD global / CC0.")
elif not jenis:
    print("PERINGATAN: jenis lisensi tidak terbaca dari templat; buka halaman berkasnya dan baca kotak lisensinya sebelum dipakai.")
if cc:
    print("INGAT: CC BY/BY-SA mewajibkan kredit (pembuat + lisensi) di video/caption; BY-SA juga mewajibkan lisensi yang sama untuk turunannya.")
<<<AKHIR>>>

<<<BERKAS alat/peta.py>>>
#!/usr/bin/env python3
"""peta.py peta/peta-1.json -> peta/peta-1.html : komposisi HyperFrames PETA ANIMASI dari data provinsi Natural Earth.

Gaya yang dipakai produksi (seri sejarah, Nov 2026): latar biru gelap + kisi tipis, provinsi abu kebiruan bergaris, titik kota
muncul memantul, rute digambar (strokeDashoffset) dari tiap titik ke titik utama, pulsa di titik utama, label, kamera
mendekat pelan, vignette. Dua pola yang terbukti: "kumpul" (banyak daerah -> satu kota) dan "rute" (A -> B, lalu kembali).
Peta menggantikan teks di segmennya: jangan pasang kartu fakta di detik yang sama (bangun-film.py menolak tumpukan itu).

Data TIDAK dikemas. Unduh sendiri sekali (±40 MB, domain publik):
  https://github.com/nvkelso/natural-earth-vector/raw/master/geojson/ne_10m_admin_1_states_provinces.geojson
  (halaman resmi: https://www.naturalearthdata.com/downloads/10m-cultural-vectors/  bagian "Admin 1 - States, Provinces")
simpan sebagai data/ne_10m_admin_1_states_provinces.geojson.

Spek (contoh templat/peta.json):
  id        nama komposisi = nama berkas (peta-1)
  geojson   jalur data
  kotak     [bujur_min, lintang_min, bujur_maks, lintang_maks]: wilayah yang mengisi lebar layar
  durasi    detik (peta tampil sepanjang ini mulai dari "mulai" di film.json)
  titik     [{id, lon, lat, nama?, utama?}]  (satu titik utama: merah + pulsa + label)
  rute      [{dari, ke, mulai, lama, warna?}]  (detik relatif awal peta)
  negara    ["IDN"]  kode adm0_a3 negara yang digambar (kosong = semua negara di kotak; peta yang tayang: Indonesia saja)
  kamera    {skala_awal, skala_akhir}  (mendekat ke titik utama)
  label_muncul  detik label titik utama tampil
Proyeksi equirectangular dengan koreksi cos(lintang tengah). Jalur disederhanakan ke piksel bulat.
Label dijaga di dalam bingkai: lebarnya diperkirakan dari jumlah huruf, dihitung pada skala kamera awal dan akhir, lalu
ditaruh di kanan titik, di kiri, atau di bawahnya; kalau tetap tidak muat, huruf dikecilkan (sampai 30 px) atau dipecah dua
baris di koma. (v1.0 hanya menggeser label 100 px ke kiri, sehingga "KEMUSUK, YOGYAKARTA" terpotong jadi "KEMUSUK, YOGYAKA".)
Terukur di uji Nov 2026 dengan data Natural Earth asli (40,7 MB): 0,8 dtk, 19 wilayah, 59 KB, bentuk Jawa benar.
Tetap periksa hasilnya dengan snapshot (§14).
"""
import html, json, math, pathlib, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
SP = pathlib.Path(sys.argv[1]).resolve()
S = json.loads(SP.read_text(encoding="utf-8"))
DASAR = pathlib.Path.cwd()
GJ = DASAR / S["geojson"]
if not GJ.exists():
    sys.exit(f"GAGAL: data peta belum ada: {S['geojson']}. Unduh dulu (lihat bagian atas skrip ini).")
PID = S["id"]
W, H, YC, PAD = 1080, 1920, 850, 40
lon0, lat0, lon1, lat1 = S["kotak"]
latc = (lat0 + lat1) / 2
kx = (W - 2 * PAD) / (lon1 - lon0)
ky = kx / max(0.2, math.cos(math.radians(latc)))


def xy(lon, lat):
    return (PAD + (lon - lon0) * kx, YC - (lat - latc) * ky)


# wilayah yang dibaca: kotak + 40% di tiap sisi (tetangga di tepi layar ikut tergambar)
mx, my = (lon1 - lon0) * 0.4, (lat1 - lat0) * 0.4
B = (lon0 - mx, lat0 - my * 2, lon1 + mx, lat1 + my * 2)


def kena(coords):
    xs = [p[0] for p in coords]; ys = [p[1] for p in coords]
    return not (max(xs) < B[0] or min(xs) > B[2] or max(ys) < B[1] or min(ys) > B[3])


def cincin(ring):
    out, last = [], None
    for lon, lat in ring:
        x, y = xy(lon, lat)
        p = (round(x), round(y))
        if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) >= 2:
            out.append(p); last = p
    if len(out) < 3:
        return ""
    xs = [p[0] for p in out]; ys = [p[1] for p in out]
    if (max(xs) - min(xs)) * (max(ys) - min(ys)) < 4:
        return ""
    return "M" + "L".join(f"{x},{y}" for x, y in out) + "Z"


gj = json.loads(GJ.read_text(encoding="utf-8"))
NEG = set(S.get("negara") or [])
paths = []
for f in gj["features"]:
    if NEG and (f.get("properties") or {}).get("adm0_a3") not in NEG:
        continue
    g = f.get("geometry") or {}
    polys = [g["coordinates"]] if g.get("type") == "Polygon" else g.get("coordinates", []) if g.get("type") == "MultiPolygon" else []
    d = "".join(cincin(r) for poly in polys for r in poly if kena(r))
    if d:
        paths.append(f'          <path class="prov" d="{d}" />')
if not paths:
    sys.exit("GAGAL: tidak ada provinsi di kotak itu (urutan kotak = [bujur_min, lintang_min, bujur_maks, lintang_maks]?)")

T = {t["id"]: t for t in S["titik"]}
utama = next((t for t in S["titik"] if t.get("utama")), S["titik"][0])
ux, uy = xy(utama["lon"], utama["lat"])
dur = float(S["durasi"])
el, js = [], []
cam = S.get("kamera", {})
SKALA = (float(cam.get("skala_awal", 1.0)), float(cam.get("skala_akhir", 1.25)))
TEPI = 40          # jarak aman label dari tepi layar (px)
EM_HURUF = 0.56    # lebar rata-rata satu huruf kapital Oswald + letter-spacing 0.1em, dalam em (diukur dari snapshot, dibulatkan ke atas)
peringatan, catatan = [], []
TERPASANG = []     # kotak label yang sudah ditaruh (supaya label tidak saling menumpuk)


def muat(x0, x1, y0, y1):
    """Kotak label (koordinat peta) masih di dalam layar pada skala kamera awal DAN akhir (kamera mendekat ke titik utama)."""
    for s in SKALA:
        X0, X1 = ux + (x0 - ux) * s, ux + (x1 - ux) * s
        Y0, Y1 = uy + (y0 - uy) * s, uy + (y1 - uy) * s
        if X0 < TEPI or X1 > W - TEPI or Y0 < TEPI or Y1 > H - TEPI:
            return False
    return True


def letak_label(nama, x, y, ukuran):
    """Pilih letak label supaya tidak terpotong di tepi: kanan titik, kiri titik, atau di bawah titik (tengah).
    Kalau tidak ada yang muat: kecilkan huruf sampai 30 px, lalu pecah dua baris di koma. Label tidak boleh menumpuk
    label yang sudah ditaruh. -> (kiri, atas, ukuran, baris, posisi)"""
    pilihan_baris = [[nama]]
    if ", " in nama:
        a, b = nama.split(", ", 1)
        pilihan_baris.append([a + ",", b])
    for baris in pilihan_baris:
        for px in range(ukuran, 29, -2):
            w = max(len(b) for b in baris) * px * EM_HURUF
            h = len(baris) * px * 1.15
            for posisi, kiri, atas in (("kanan", x + 24, y + 18), ("kiri", x - 24 - w, y + 18), ("bawah", x - w / 2, y + 26)):
                kotak = (kiri - 6, atas - 4, kiri + w + 6, atas + h + 4)
                tumpuk = any(not (kotak[2] < k[0] or kotak[0] > k[2] or kotak[3] < k[1] or kotak[1] > k[3]) for k in TERPASANG)
                if muat(kiri, kiri + w, atas, atas + h) and not tumpuk:
                    TERPASANG.append(kotak)
                    return kiri, atas, px, baris, posisi
    return x + 24, y + 18, ukuran, [nama], "TIDAK MUAT"
for r in S.get("rute", []):
    a, b = T[r["dari"]], T[r["ke"]]
    ax, ay = xy(a["lon"], a["lat"]); bx, by = xy(b["lon"], b["lat"])
    jarak = math.hypot(bx - ax, by - ay)
    cx, cy = (ax + bx) / 2, min(ay, by) - 0.25 * jarak
    rid = f"{PID}-r-{a['id']}-{b['id']}"
    el.append(f'          <path id="{rid}" d="M{ax:.0f},{ay:.0f}Q{cx:.0f},{cy:.0f} {bx:.0f},{by:.0f}" fill="none" stroke="{r.get("warna", "#d7263d")}" '
              f'stroke-width="{r.get("tebal", 5)}" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" />')
    js.append(f'    tl.to("#{rid}", {{ strokeDashoffset: 0, duration: {float(r.get("lama", 1.4)):.2f}, ease: "power2.inOut" }}, {float(r["mulai"]):.2f});')
lab = []
for i, t in enumerate(S["titik"]):
    x, y = xy(t["lon"], t["lat"])
    tid = f"{PID}-d-{t['id']}"
    if t is utama:
        el.append(f'          <circle id="{PID}-pulse" cx="{x:.0f}" cy="{y:.0f}" r="16" fill="none" stroke="#d7263d" stroke-width="5" opacity="0" />')
        el.append(f'          <circle id="{tid}" cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#d7263d" stroke="#f4f1ea" stroke-width="5" />')
    else:
        el.append(f'          <circle id="{tid}" cx="{x:.0f}" cy="{y:.0f}" r="11" fill="#ffd166" stroke="#0d1117" stroke-width="4" opacity="0" />')
        js.insert(0, f'    tl.fromTo("#{tid}", {{ opacity: 0, scale: 0.2, transformOrigin: "center" }}, '
                     f'{{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }}, {0.5 + i * 0.12:.2f});')
    if t.get("nama"):
        warna = "#ff5468" if t is utama else "#f4f1ea"
        kiri, atas, ukuran, baris, posisi = letak_label(t["nama"], x, y, 44 if t is utama else 34)
        if posisi == "TIDAK MUAT":
            if not muat(x - 1, x + 1, y - 1, y + 1):
                peringatan.append(f"titik «{t['nama']}» sendiri keluar bingkai saat kamera mendekat (skala {SKALA[1]}); "
                                  "perkecil kamera.skala_akhir, geser kotak, atau jadikan titik lain titik utama")
            else:
                peringatan.append(f"label «{t['nama']}» tidak muat di bingkai (atau menumpuk label lain) walau dikecilkan/dipecah; "
                                  "pendekkan namanya atau hapus nama titik yang tidak perlu")
        elif posisi != "kanan" or len(baris) > 1:
            catatan.append(f"label «{t['nama']}»: {posisi}, {ukuran}px, {len(baris)} baris")
        isi = "<br>".join(html.escape(b) for b in baris)
        lab.append(f'        <div class="lab" id="{tid}-l" style="left:{kiri:.0f}px;top:{atas:.0f}px;font-size:{ukuran}px;'
                   f'line-height:{ukuran * 1.15:.0f}px;color:{warna}">{isi}</div>')
        mul = float(S.get("label_muncul", 2.7)) if t is utama else 0.6 + i * 0.12
        js.append(f'    tl.fromTo("#{tid}-l", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power4.out" }}, {mul:.2f});')
pul = float(S.get("label_muncul", 2.7)) + 0.2
out = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: linear-gradient(#0f2233, #0b1520); font-family: "Oswald", sans-serif; color: #f4f1ea; }}
    #{PID}-wrap {{ position: absolute; inset: 0; }}
    #{PID}-grid {{ position: absolute; inset: 0; background-image: linear-gradient(rgba(255,255,255,0.05) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.05) 2px, transparent 2px); background-size: 120px 120px; }}
    #{PID}-cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: {ux:.0f}px {uy:.0f}px; }}
    .prov {{ fill: #2b3c47; stroke: #7390a0; stroke-width: 1.5; stroke-linejoin: round; }}
    #{PID}-svg {{ position: absolute; left: 0; top: 0; }}
    .lab {{ position: absolute; letter-spacing: 0.1em; text-shadow: 0 2px 12px rgba(0,0,0,0.95); white-space: nowrap; opacity: 0; }}
    #{PID}-vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 38%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.75) 100%); }}
  </style>
  <div id="root" data-composition-id="{PID}" data-width="1080" data-height="1920">
    <div id="{PID}-wrap" class="clip" data-start="0" data-duration="{dur:.2f}" data-track-index="0">
      <div id="{PID}-grid"></div>
      <div id="{PID}-cam">
        <svg id="{PID}-svg" viewBox="0 0 1080 1920" width="1080" height="1920">
{chr(10).join(paths)}
{chr(10).join(el)}
        </svg>
{chr(10).join(lab)}
      </div>
      <div id="{PID}-vig"></div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{PID}-wrap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power2.out" }}, 0);
    tl.fromTo("#{PID}-cam", {{ scale: {float(cam.get("skala_awal", 1.0))} }}, {{ scale: {float(cam.get("skala_akhir", 1.25))}, duration: {dur:.2f}, ease: "power1.inOut" }}, 0);
{chr(10).join(js)}
    tl.fromTo("#{PID}-pulse", {{ scale: 1, opacity: 0.9, transformOrigin: "{ux:.0f}px {uy:.0f}px" }}, {{ scale: 4, opacity: 0, duration: 0.8, ease: "power2.out", transformOrigin: "{ux:.0f}px {uy:.0f}px" }}, {pul:.2f});
    tl.to("#{PID}-wrap", {{ opacity: 0, duration: 0.25, ease: "power2.in" }}, {dur - 0.25:.2f});
    window.__timelines["{PID}"] = tl;
  </script>
</template>
'''
keluar = SP.with_suffix(".html")
keluar.write_text(out, encoding="utf-8")
kb = keluar.stat().st_size / 1024
print(f"JADI {keluar} · {len(paths)} wilayah · {kb:.0f} KB" + ("  PERINGATAN: >1500 KB, perkecil kotak" if kb > 1500 else ""))
for c in catatan:
    print("letak", c)
for p in peringatan:
    print("PERINGATAN:", p)
if peringatan:
    sys.exit(1)
<<<AKHIR>>>

<<<BERKAS alat/bangun-film.py>>>
#!/usr/bin/env python3
"""bangun-film.py film.json -> folder proyek HyperFrames film/ (index.html + compositions/ + assets/) siap dirender.

Short 9:16 (1080x1920) sejarah/profil tokoh, rakitan yang dipakai produksi Paket Komplit AI (Nov 2026):
  - klip H3 per kalimat narasi, tiap klip SEKALI, push-in pelan 1,05 -> 1, larut 0,4 dtk antar-klip, grade dokumenter;
    klip yang lebih pendek dari jendelanya diperlambat (ffmpeg minterpolate blend), paling banyak "lambat_maks" kali (1,6);
  - foto arsip (domain publik) di hook 0-3 dtk, dengan latar buram, subtitle disembunyikan selama foto tampil;
  - SATU lapisan teks atas pada satu waktu: kartu hook (baris pertama terlihat di frame 0) -> kartu fakta -> pertanyaan
    penutup; peta animasi (alat/peta.py) mengisi segmennya sendiri;
  - subtitle karaoke (League Gothic, top 1480, garis kuning per kata, kata kunci membesar) dari jam Scribe;
  - kartu akhir 5,5 dtk + kredit foto/"dramatisasi AI" (32 px; kredit lengkap di caption); narasi (vo.mp3) ikut sebagai
    trek pratinjau. Skrip menolak kredit yang terlalu panjang untuk dibaca selama kartu akhir tampil (batas baca yang sama
    dengan `hyperframes check`: 0,75 x (0,5 + 0,3 dtk per kata)). Musik dicampur sesudah render
    (alat/mix.sh), bukan di sini.
Contoh lengkap spek: templat/film.json. Waktu "mulai" boleh angka detik atau "kata:<potongan kalimat narasi>" (dicari di
suara/kata.json, sesudah "mulai" butir sebelumnya). Render: bash alat/jadikan.sh <nama-versi>.
Skrip menolak dengan pesan jelas kalau: berkas hilang, klip/plat dipakai dua kali, jendela klip terlalu panjang,
dua lapisan teks atas bertumpuk, atau kredit kartu akhir tidak sempat terbaca.
"""
import html, json, math, pathlib, re, shutil, subprocess, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
SPEK = pathlib.Path(sys.argv[1]).resolve()
DASAR = SPEK.parent
F = json.loads(SPEK.read_text(encoding="utf-8"))
ALAT = pathlib.Path(__file__).resolve().parent
TPL = ALAT.parent / "templat" / "komposisi"
OUT = DASAR / F.get("keluar", "film")
HF = "0.8.221"   # versi HyperFrames yang merender komposisi ini di produksi
W, H = 1080, 1920
salah = []


def gagal(m):
    salah.append(m)


def ada(p, apa):
    q = DASAR / p
    if not q.exists():
        gagal(f"{apa} tidak ada: {p}")
    return q


def durasi(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def bersih(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


# ---------- kata narasi ----------
_kj = ada(F["kata"], "kata Scribe (python3 alat/kata.py)")
KATA = [w for w in json.loads(_kj.read_text(encoding="utf-8"))["words"]
        if w.get("type") == "word" and w["text"].strip()] if _kj.exists() else []
KB = [bersih(w["text"]) for w in KATA]


def waktu(x, setelah=0.0, apa=""):
    """angka -> detik; "kata:Dia lahir di" -> awal kata pertama frasa itu (sesudah detik 'setelah')."""
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str) and x.startswith("kata:"):
        t = [bersih(k) for k in x[5:].split() if bersih(k)]
        for i in range(len(KB) - len(t) + 1):
            if KB[i:i + len(t)] == t and KATA[i]["start"] >= setelah - 0.05:
                return round(KATA[i]["start"], 3)
        gagal(f"{apa}: frasa «{x[5:]}» tidak ketemu di narasi sesudah {setelah:.2f} dtk (cek ejaan Scribe di suara/kata.json)")
        return setelah
    gagal(f"{apa}: waktu {x!r} harus angka atau 'kata:...'")
    return setelah


TOTAL = float(F["total"])
VO_AKHIR = float(F.get("vo_akhir") or (KATA[-1]["end"] + 0.2 if KATA else TOTAL))
DIS = float(F.get("larut", 0.4))
FOTO = F.get("foto_hook") or None
GRADE = json.loads((DASAR / F["grade"]).read_text() if F.get("grade") else (TPL / "grade.json").read_text())
GRADE_ATTR = html.escape(json.dumps(GRADE, separators=(",", ":")), quote=True)

# ---------- klip ----------
klip = F["klip"]
if not klip:
    gagal("film.json: daftar klip kosong")
nama_lihat, berkas_lihat = set(), set()
t_prev = 0.0
for i, k in enumerate(klip):
    k["_a"] = waktu(k["mulai"], t_prev, f"klip {k.get('nama')}") if i else waktu(k["mulai"], 0, "klip pertama")
    t_prev = k["_a"]
    if k["nama"] in nama_lihat or k["berkas"] in berkas_lihat:
        gagal(f"klip {k['nama']} dipakai dua kali (aturan: tiap klip tampil sekali, tidak ada shot yang diulang)")
    nama_lihat.add(k["nama"]); berkas_lihat.add(k["berkas"])
    ada(k["berkas"], f"klip {k['nama']}")
for i, k in enumerate(klip):
    k["_b"] = klip[i + 1]["_a"] if i + 1 < len(klip) else TOTAL
    if k["_b"] - k["_a"] < 0.8:
        gagal(f"klip {k['nama']}: jendela {k['_b'] - k['_a']:.2f} dtk terlalu pendek (cek 'mulai' klip sesudahnya)")
mulai_pertama = 0.0 if not FOTO else float(FOTO.get("sampai", 3.0))
if klip and abs(klip[0]["_a"] - mulai_pertama) > 0.01:
    gagal(f"klip pertama harus mulai di {mulai_pertama} dtk (sesudah foto hook) bukan {klip[0]['_a']}")

# satu plat per klip (dibaca dari klip/shot.tsv kalau ada)
tsv = DASAR / "klip" / "shot.tsv"
if tsv.exists():
    plat = {}
    for b in tsv.read_text(encoding="utf-8").splitlines():
        c = b.split("\t")
        if len(c) >= 4 and not b.startswith("#"):
            if c[1] in plat:
                gagal(f"plat {c[1]} dipakai {plat[c[1]]} dan {c[0]} (aturan: tiap klip plat lokasinya sendiri)")
            plat[c[1]] = c[0]

# ---------- lapisan teks atas: tidak boleh bertumpuk ----------
lapis = []
hook = F.get("hook")
if hook:
    lapis.append(("hook", 0.0, float(hook["sampai"])))
fakta = F.get("fakta", [])
t_prev = 0.0
for j, f in enumerate(fakta):
    f["_a"] = waktu(f["mulai"], t_prev, f"fakta {j + 1}")
    t_prev = f["_a"]
    f["_b"] = waktu(f["sampai"], f["_a"], f"fakta {j + 1}") if isinstance(f["sampai"], str) else float(f["sampai"])
    lapis.append((f"fakta {j + 1} «{f['isi']}»", f["_a"], f["_b"]))
tutup = F.get("penutup")
if tutup:
    tutup["_a"] = waktu(tutup["mulai"], 0, "penutup"); tutup["_b"] = float(tutup["sampai"])
    lapis.append(("penutup", tutup["_a"], tutup["_b"]))
peta = F.get("peta", [])
for j, p in enumerate(peta):
    src = ada(p["berkas"], f"peta {j + 1}")
    p["_id"] = pathlib.Path(p["berkas"]).stem
    p["_a"] = waktu(p["mulai"], 0, f"peta {p['_id']}")
    m = re.search(r'data-duration="([\d.]+)"', src.read_text(encoding="utf-8")) if src.exists() else None
    p["_d"] = float(m.group(1)) if m else 4.8
    lapis.append((f"peta {p['_id']}", p["_a"], p["_a"] + p["_d"]))
lapis.sort(key=lambda x: x[1])
for (n1, a1, b1), (n2, a2, b2) in zip(lapis, lapis[1:]):
    if a2 < b1 - 0.05:
        gagal(f"{n1} ({a1:.2f}-{b1:.2f}) bertumpuk dengan {n2} ({a2:.2f}-{b2:.2f}): satu lapisan teks pada satu waktu")
AKHIR = F["akhir"]
AK = float(AKHIR["mulai"])
if AK >= TOTAL - 1.0:
    gagal("akhir.mulai harus minimal 1 dtk sebelum total")
# kredit kartu akhir harus sempat terbaca (v1.0: 26 px, 30 kata dalam 3,5 dtk -> hyperframes check: text_below_floor + line_unread)
_kata_kredit = len(re.findall(r"[\w%$]+(?:['’]\w+)*", AKHIR.get("kredit", "")))
if _kata_kredit:
    _tampil = TOTAL - AK - 0.2                                  # kredit mulai tampil 0,05 dtk, terbaca penuh ±0,2 dtk
    _lantai = max(2.0, 0.75 * (0.5 + 0.3 * _kata_kredit))       # batas yang sama dengan hyperframes check (baris terakhir film)
    if _tampil < _lantai:
        _maks = int((_tampil / 0.75 - 0.5) / 0.3)
        gagal(f"kredit kartu akhir {_kata_kredit} kata, tampil {_tampil:.1f} dtk: butuh {_lantai:.1f} dtk. Pendekkan jadi <= {_maks} kata "
              f"(sumber lengkap cukup di caption) atau panjangkan kartu akhir (total = akhir.mulai + 5,5 dtk)")
    elif _tampil < 0.5 + 0.3 * _kata_kredit:
        print(f"catatan: kredit {_kata_kredit} kata, tampil {_tampil:.1f} dtk (nyaman dibaca: {0.5 + 0.3 * _kata_kredit:.1f} dtk). Boleh, "
              "tapi lebih enak kalau dipendekkan.")
for nama, a, b in lapis:
    if b > AK + 0.05:
        gagal(f"{nama} masih tampil ({b:.2f}) sesudah kartu akhir mulai ({AK:.2f})")
if FOTO:
    ada(FOTO["berkas"], "foto hook")
ada(F["vo"], "narasi vo")
if salah:
    sys.exit("GAGAL film.json:\n  " + "\n  ".join(salah))

# ---------- folder + aset ----------
for sub in ("compositions", "assets/k"):
    (OUT / sub).mkdir(parents=True, exist_ok=True)
shutil.copy(DASAR / F["vo"], OUT / "assets" / "vo.mp3")
if FOTO:
    shutil.copy(DASAR / FOTO["berkas"], OUT / "assets" / ("foto-hook" + pathlib.Path(FOTO["berkas"]).suffix.lower()))
ENC = ["libx264", "-preset", "medium", "-crf", "16"]
if "h264_nvenc" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout:
    ENC = ["h264_nvenc", "-preset", "p5", "-cq", "18"]

cuts = []
for k in klip:
    d = round(k["_b"] - k["_a"], 3)
    s0, e0 = float(k.get("pakai_dari", 0.0)), float(k.get("pakai_sampai", durasi(DASAR / k["berkas"]) - 0.04))
    U = e0 - s0
    f = max(1.0, d / U)
    batas = float(k.get("lambat_maks", 1.6))
    if f > batas + 1e-6:
        sys.exit(f"GAGAL klip {k['nama']}: jendela {d:.2f} dtk butuh {f:.2f}x lebih lambat (batas {batas}). "
                 f"Majukan 'mulai' klip berikutnya, tambah klip baru, atau naikkan lambat_maks (paling tinggi 2,0 yang pernah dipakai).")
    f = round(f, 3)
    src = DASAR / k["berkas"]
    if f > 1.0:
        tuju = OUT / "assets" / "k" / f"{k['nama']}-lambat.mp4"
        tanda = tuju.with_suffix(".faktor")
        if not (tuju.exists() and tanda.exists() and tanda.read_text() == f"{f}|{src.stat().st_mtime}"):
            fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                                  "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout.strip() or "24"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-an", "-vf",
                            f"setpts={f}*PTS,minterpolate=fps={fps}:mi_mode=blend", "-c:v", *ENC, "-pix_fmt", "yuv420p", str(tuju)],
                           check=True)
            tanda.write_text(f"{f}|{src.stat().st_mtime}")
        nama = tuju.name
    else:
        nama = f"{k['nama']}.mp4"
        shutil.copy(src, OUT / "assets" / "k" / nama)
    cuts.append({"nama": nama, "ms": round(s0 * f, 3), "ln": d, "t": k["_a"], "ujung": round(e0 * f, 3), "larut": False})
for i in range(1, len(cuts)):
    p = cuts[i - 1]
    if p["ms"] + p["ln"] + DIS <= p["ujung"] - 0.05:
        p["ln"] = round(p["ln"] + DIS, 3); cuts[i]["larut"] = True
if FOTO:
    cuts[0]["larut"] = True

vids, tws = [], []
if FOTO:
    fh = "assets/foto-hook" + pathlib.Path(FOTO["berkas"]).suffix.lower()
    atas = int(FOTO.get("atas", 330))
    vids.append(f'      <div id="w-foto" class="w clip" data-start="0" data-duration="{mulai_pertama + DIS:.2f}" data-track-index="0">'
                f'<div class="fotobg" style="background-image:url({fh})"></div><img class="foto" style="top:{atas}px" src="{fh}" alt=""></div>')
    tws.append(f'      tl.fromTo("#w-foto .foto", {{ scale: 1.0 }}, {{ scale: 1.08, duration: {mulai_pertama + DIS:.2f}, ease: "none" }}, 0);')
for i, c in enumerate(cuts, 1):
    vids.append(f'      <div id="w-s{i:02d}" class="w"><video data-color-grading="{GRADE_ATTR}" id="v-s{i:02d}" class="clip fill" '
                f'src="assets/k/{c["nama"]}" muted playsinline data-start="{c["t"]:.3f}" data-duration="{c["ln"]:.3f}" '
                f'data-media-start="{c["ms"]:.3f}" data-track-index="0"></video></div>')
    tws.append(f'      tl.fromTo("#w-s{i:02d}", {{ scale: 1.05 }}, {{ scale: 1, duration: {c["ln"]:.3f}, ease: "sine.out" }}, {c["t"]:.3f});')
    if c["larut"]:
        tws.append(f'      tl.fromTo("#w-s{i:02d}", {{ opacity: 0 }}, {{ opacity: 1, duration: {DIS:.2f}, ease: "sine.inOut" }}, {c["t"]:.3f});')


def sub(cid, mulai, dur, idx, kind="graphics"):
    return (f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{mulai:.2f}" '
            f'data-duration="{dur:.2f}" data-track-index="{idx}" data-track-kind="{kind}" data-width="{W}" data-height="{H}"></div>')


vo_dur = min(durasi(DASAR / F["vo"]), TOTAL)
lapisan = []
for p in peta:
    shutil.copy(DASAR / p["berkas"], OUT / "compositions" / f"{p['_id']}.html")
    lapisan.append(sub(p["_id"], p["_a"], p["_d"], 1))
if fakta:
    lapisan.append(sub("anim", 0, AK, 2))
if hook or tutup:
    lapisan.append(sub("kejadian", 0, AK, 3))
lapisan.append(sub("akhir", AK, TOTAL - AK, 4))
lapisan.append(sub("kapsi-karaoke", 0, VO_AKHIR, 5, "captions"))
lapisan.append(f'      <audio id="vo" src="assets/vo.mp3" data-start="0" data-duration="{vo_dur:.2f}" data-track-index="10" data-volume="1"></audio>')

index = f'''<!DOCTYPE html>
<html lang="id" data-resolution="portrait">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width={W}, height={H}">
    <title>{html.escape(F["judul"])}</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #141414; }}
      .w {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; transform-origin: 50% 50%; }}
      .fill {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      .fotobg {{ position: absolute; inset: 0; background-position: center; background-size: cover; filter: blur(40px) brightness(0.55); transform: scale(1.15); }}
      .foto {{ position: absolute; left: 0; width: {W}px; height: 1414px; object-fit: cover; transform-origin: 50% 40%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{chr(10).join(lapisan)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tws)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
(OUT / "index.html").write_text(index, encoding="utf-8")


def e(s):
    return html.escape(str(s))


# ---------- kartu fakta (anim) ----------
if fakta:
    rows = []
    for j, f in enumerate(fakta, 1):
        kecil = f.get("ukuran", "kecil") == "kecil"
        rows.append(f'    <div id="f{j:02d}" class="clip fk{" two" if kecil else ""}" data-start="{f["_a"]:.2f}" data-duration="{f["_b"] - f["_a"]:.2f}" '
                    f'data-track-index="0"><div class="sh"></div><div class="bar"></div><div class="k">{e(f.get("label", ""))}</div>'
                    f'<div class="v{" yl" if f.get("warna") == "kuning" else ""}{" sm" if kecil else ""}">{e(f["isi"])}</div></div>')
    anim = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; color: #f7f4ee; }}
    .fk {{ position: absolute; inset: 0; }}
    .sh {{ position: absolute; left: 0; top: 0; width: 1080px; height: 760px; background: linear-gradient(to bottom, rgba(5,7,10,0.66) 0%, rgba(5,7,10,0.38) 45%, rgba(5,7,10,0) 100%); }}
    .bar {{ position: absolute; left: 80px; top: 186px; width: 7px; height: 150px; background: #d7263d; transform-origin: 50% 0%; }}
    .k {{ position: absolute; left: 112px; top: 182px; font-family: "Oswald", sans-serif; font-size: 30px; letter-spacing: 0.2em; color: #ffd166; white-space: nowrap; text-shadow: 0 2px 10px rgba(0,0,0,0.85); }}
    .v {{ position: absolute; left: 112px; top: 226px; width: 900px; font-family: "League Gothic", sans-serif; font-size: 92px; line-height: 94px; letter-spacing: 0.01em; white-space: normal; text-shadow: 0 3px 22px rgba(0,0,0,0.8); }}
    .v.yl {{ color: #ffd166; }}
    .v.sm {{ font-size: 76px; line-height: 80px; }}
    .two .bar {{ height: 230px; }}
  </style>
  <div id="root" data-composition-id="anim" data-width="1080" data-height="1920">
{chr(10).join(rows)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const F = function (id, t, e) {{
      tl.fromTo(id + " .sh", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "sine.out" }}, t);
      tl.fromTo(id + " .bar", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.4, ease: "power3.out" }}, t);
      tl.fromTo(id + " .k", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, t + 0.1);
      tl.fromTo(id + " .v", {{ opacity: 0, y: 26, clipPath: "inset(0 0 100% 0)" }}, {{ opacity: 1, y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.5, ease: "expo.out" }}, t + 0.16);
      tl.to([id + " .sh", id + " .bar", id + " .k", id + " .v"], {{ opacity: 0, duration: 0.3, ease: "power1.in" }}, e - 0.3);
    }};
    document.querySelectorAll("#root > .fk").forEach(function (el) {{
      var t = parseFloat(el.getAttribute("data-start")), d = parseFloat(el.getAttribute("data-duration"));
      F("#" + el.id, t, t + d);
    }});
    window.__timelines["anim"] = tl;
  </script>
</template>
'''
    (OUT / "compositions" / "anim.html").write_text(anim, encoding="utf-8")

# ---------- hook + pertanyaan penutup (kejadian) ----------
GAYA = {"kuning": (92, "#ffd166"), "besar": (96, "#f7f4ee"), "sedang": (86, "#f7f4ee"), "kecil": (64, "#d9dde3")}


def baris_tinggi(teks, px):
    per = max(1, int(920 / (px * 0.36)))   # League Gothic sempit: ±0,36 em per huruf kapital (cocok dengan tata letak yang tayang)
    return math.ceil(len(teks) / per) * px * 1.02


if hook or tutup:
    css, body, js = [], [], ["    const tl = gsap.timeline({ paused: true });",
                             '    const up = (id, t) => tl.fromTo(id, { opacity: 0, y: 24, clipPath: "inset(0 0 100% 0)" }, '
                             '{ opacity: 1, y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.45, ease: "expo.out" }, t);',
                             '    const out = (ids, t) => tl.to(ids, { opacity: 0, duration: 0.3, ease: "power1.in" }, t);']
    if hook:
        top, ids = 96, []
        body.append(f'    <div id="kj-e1" class="clip kj-box" data-start="0" data-duration="{float(hook["sampai"]):.2f}" data-track-index="0">')
        body.append('      <div id="sh0" class="sh"></div>')
        for j, b in enumerate(hook["baris"]):
            px, warna = GAYA.get(b.get("gaya", "besar"), GAYA["besar"])
            css.append(f"    #h{j} {{ top: {top:.0f}px; font-size: {px}px; line-height: {px * 1.02:.0f}px; color: {warna}; }}")
            body.append(f'      <div id="h{j}" class="t">{e(b["teks"])}</div>')
            ids.append(f'"#h{j}"')
            if j == 0 or float(b.get("muncul", 0)) <= 0:
                js.append(f'    tl.set("#h{j}", {{ opacity: 1 }}, 0);')
            else:
                js.append(f'    up("#h{j}", {float(b["muncul"]):.2f});')
            top += baris_tinggi(b["teks"], px) + 16
        css.append(f"    #b0 {{ top: {top:.0f}px; }}")
        body.append('      <div id="b0" class="bar"></div>')
        body.append("    </div>")
        t_bar = max(float(b.get("muncul", 0)) for b in hook["baris"]) + 0.2
        js.insert(3, '    tl.set("#sh0", { opacity: 1 }, 0);')
        js.append(f'    tl.fromTo("#b0", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "expo.out" }}, {t_bar:.2f});')
        js.append(f'    out([{", ".join(ids)}, "#b0", "#sh0"], {float(hook["sampai"]) - 0.3:.2f});')
    if tutup:
        a, b = tutup["_a"], tutup["_b"]
        tq = 228 + baris_tinggi(tutup["tanya"], 104) + 30
        css.append("    #q0 { top: 180px; font-size: 30px; line-height: 36px; }")
        css.append("    #q1 { top: 228px; font-size: 104px; line-height: 104px; }")
        css.append(f"    #bq {{ top: {tq:.0f}px; }}")
        body.append(f'    <div id="kj-e2" class="clip kj-box" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="0">')
        body.append('      <div id="sh9" class="sh"></div>')
        body.append(f'      <div id="q0" class="t lbl">{e(tutup.get("label", ""))}</div>')
        body.append(f'      <div id="q1" class="t">{e(tutup["tanya"])}</div>')
        body.append('      <div id="bq" class="bar"></div>')
        body.append("    </div>")
        js.append(f'    tl.fromTo("#sh9", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {a:.2f});')
        js.append(f'    up("#q0", {a + 0.12:.2f});')
        js.append(f'    up("#q1", {a + 1.4:.2f});')
        js.append(f'    tl.fromTo("#bq", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "expo.out" }}, {a + 1.8:.2f});')
        js.append(f'    out(["#q0", "#q1", "#bq", "#sh9"], {b - 0.3:.2f});')
    js.append('    window.__timelines["kejadian"] = tl;')
    kej = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; font-family: "League Gothic", sans-serif; color: #f7f4ee; }}
    .kj-box {{ position: absolute; inset: 0; }}
    .sh {{ position: absolute; left: 0; top: 0; width: 1080px; height: 900px; background: linear-gradient(to bottom, rgba(5,7,10,0.72) 0%, rgba(5,7,10,0.45) 45%, rgba(5,7,10,0) 100%); }}
    .t {{ position: absolute; left: 80px; width: 920px; white-space: normal; letter-spacing: 0.01em; text-shadow: 0 3px 22px rgba(0,0,0,0.85); }}
    .lbl {{ font-family: "Oswald", sans-serif; letter-spacing: 0.22em; color: #ffd166; }}
    .bar {{ position: absolute; left: 80px; width: 180px; height: 9px; background: #d7263d; transform-origin: 0% 50%; }}
{chr(10).join(css)}
  </style>
  <div id="root" data-composition-id="kejadian" data-width="1080" data-height="1920">
{chr(10).join(body)}
  </div>
  <script>
{chr(10).join(js)}
  </script>
</template>
'''
    (OUT / "compositions" / "kejadian.html").write_text(kej, encoding="utf-8")

# ---------- kartu akhir ----------
ad = TOTAL - AK
seri = AKHIR.get("seri", "")
akhir = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; font-family: "League Gothic", sans-serif; color: #f4f1ea; }}
    .box {{ position: absolute; inset: 0; }}
    #ak-scrim {{ position: absolute; left: 0; top: 1180px; width: 1080px; height: 740px; background: linear-gradient(to bottom, rgba(0,0,0,0), rgba(0,0,0,0.3) 35%, rgba(0,0,0,0.72) 100%); }}
    #ak-date {{ position: absolute; left: 108px; top: 1262px; font-family: "Oswald", sans-serif; font-size: 32px; letter-spacing: 0.24em; color: #ffd166; text-shadow: 0 2px 12px rgba(0,0,0,0.9); white-space: nowrap; }}
    #ak-title {{ position: absolute; left: 108px; top: 1340px; width: 900px; font-size: 92px; line-height: 112px; letter-spacing: 0.02em; white-space: nowrap; text-shadow: 0 4px 24px rgba(0,0,0,0.8); }}
    #ak-bar {{ position: absolute; left: 108px; top: 1472px; width: 420px; height: 12px; background: #d7263d; }}
    #ak-series {{ position: absolute; left: 108px; top: 1494px; font-size: 56px; letter-spacing: 0.16em; white-space: nowrap; text-shadow: 0 2px 16px rgba(0,0,0,0.9); }}
    #ak-credit {{ position: absolute; left: 108px; top: 1590px; width: 864px; font-family: "Oswald", sans-serif; font-size: 32px; color: #d4d8de; text-shadow: 0 2px 10px rgba(0,0,0,0.9); line-height: 42px; letter-spacing: 0.03em; }}
  </style>
  <div id="root" data-composition-id="akhir" data-width="1080" data-height="1920">
    <div id="ak-box" class="clip box" data-start="0" data-duration="{ad:.2f}" data-track-index="0">
      <div id="ak-scrim"></div>
      <div id="ak-date">{e(AKHIR.get("tanggal", ""))}</div>
      <div id="ak-title">{e(AKHIR["judul"])}</div>
      <div id="ak-bar"></div>
      <div id="ak-series">{e(seri)}</div>
      <div id="ak-credit">{e(AKHIR.get("kredit", ""))}</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#ak-scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "power2.out" }}, 0);
    tl.fromTo("#ak-date", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.7, ease: "power3.out" }}, 0.1);
    tl.fromTo("#ak-title", {{ opacity: 0, filter: "blur(14px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 1.0, ease: "expo.out" }}, 0.3);
    tl.fromTo("#ak-bar", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.9, ease: "expo.out" }}, 0.7);
    tl.fromTo("#ak-series", {{ opacity: 0, y: 10 }}, {{ opacity: {1 if seri else 0}, y: 0, duration: 0.7, ease: "power2.out" }}, 1.0);
    tl.fromTo("#ak-credit", {{ opacity: 0 }}, {{ opacity: 0.95, duration: 0.3, ease: "power2.out" }}, 0.05);
    window.__timelines["akhir"] = tl;
  </script>
</template>
'''
(OUT / "compositions" / "akhir.html").write_text(akhir, encoding="utf-8")

# ---------- subtitle karaoke ----------
GANTI = {k.upper(): v.upper() for k, v in F.get("ganti_kata", {}).items()}
KUNCI = {bersih(k) for k in F.get("kata_kunci", [])}
mulai_sub = float(F.get("karaoke_mulai", mulai_pertama + 0.3 if FOTO else 0.0))
words = []
for w in KATA:
    if w["start"] < mulai_sub or w["start"] >= VO_AKHIR:
        continue
    t = w["text"].strip().upper()
    m = re.match(r"^(.*?)([,.?!:;\"]*)$", t)
    inti, tanda = m.group(1), m.group(2)
    t = GANTI.get(t) or (GANTI[inti] + tanda if inti in GANTI else t)
    words.append({"t": t, "s": round(w["start"], 2), "e": round(w["end"], 2), **({"k": 1} if bersih(t) in KUNCI else {})})
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    jeda = words[i + 1]["s"] - w["e"] if i + 1 < len(words) else 9
    if len(cur) >= 4 or w["t"][-1] in ',.?!"' or jeda > 0.35:
        groups.append([cur[0], cur[-1]]); cur = []
if cur:
    groups.append([cur[0], cur[-1]])
kk = (TPL / "kapsi-karaoke.html").read_text(encoding="utf-8")
wjs = "[\n" + ",\n".join("        " + json.dumps(w, ensure_ascii=False) for w in words) + "\n      ]"
kk = kk.replace("__WORDS__", wjs).replace("__GROUPS__", json.dumps(groups)).replace("__DUR__", f"{VO_AKHIR:.2f}")
(OUT / "compositions" / "kapsi-karaoke.html").write_text(kk, encoding="utf-8")

(OUT / "package.json").write_text(json.dumps({"name": F["judul"], "private": True, "type": "module", "scripts": {
    "check": f"npx --yes hyperframes@{HF} check", "render": f"npx --yes hyperframes@{HF} render"}}, indent=2) + "\n")
(OUT / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "assets": "assets"},
                                                   "media": {"autoProxy": True}}, indent=2) + "\n")
lambat = [c["nama"] for c in cuts if "-lambat" in c["nama"]]
print(f"JADI {OUT} · {len(cuts)} klip ({len(lambat)} diperlambat) · {len(fakta)} kartu fakta · {len(peta)} peta · "
      f"{len(words)} kata subtitle · {TOTAL:.2f} dtk. Render: bash alat/jadikan.sh <nama-versi>")
<<<AKHIR>>>

<<<BERKAS alat/mix.sh>>>
#!/bin/bash
# mix.sh VIDEO-DIAM.mp4 KELUAR.mp4 [suara/vo.mp3] [musik/musik.mp3] - pasang narasi + musik ke video hasil render HyperFrames.
# Setelan video profil yang tayang (Nov 2026): musik volume 0,1 TANPA peredaman, narasi apa adanya, loudnorm -14 LUFS DUA TAHAP
# (linear, supaya ujung yang memudar tidak dinaikkan lagi), limiter 0,95, fade lembut 2 dtk di ujung. Video disalin, tidak dirender ulang.
#   VOL=0.1      volume musik (0,1 terukur; naikkan sedikit kalau musik hampir tak terdengar di HP)
#   DUCK=1       pakai peredaman (sidechain ratio 8, musik 0,4) seperti video sejarah per tanggal pertama
# JEBAKAN yang sudah terjadi: tanpa apad, musik ikut berhenti saat narasi habis dan kartu akhir jadi sunyi (audio 2,7-3,5 dtk
# lebih pendek dari video). Skrip ini memanjangkan narasi dengan hening sampai panjang video dan mengecek hasilnya.
# Lagu dibuat video + 18 dtk (alat/musik.py) dan dipotong di sini tepat di akhir video, lalu fade 2 dtk: ujung lagu buatan AI
# sering memudar ±10 dtk sebelum lagunya habis, jadi bagian itu sengaja dibuang. Periksa dulu: python3 alat/musik.py --cek ...
# Musik lebih pendek dari video (cadangan): bagian awal lagu disambung crossfade 3 dtk ke lagu utuh.
# Catatan terukur (uji Nov 2026): hasil -14,9 LUFS, peak -0,9 dBFS untuk target -14 / TP -1,5; sebabnya belum diperiksa.
set -e
VID="$1"; OUT="$2"; VO="${3:-suara/vo.mp3}"; M="${4:-musik/musik.mp3}"
VOL=${VOL:-0.1}
[ -s "$VID" ] && [ -s "$VO" ] && [ -s "$M" ] || { echo "pakai: mix.sh VIDEO-DIAM.mp4 KELUAR.mp4 [vo.mp3] [musik.mp3] (berkas ada?)"; exit 1; }
W=kerja/mix; mkdir -p "$W"
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
TOT=$(dur "$VID"); MD=$(dur "$M")
echo "video $TOT dtk, musik $MD dtk"
if python3 -c "import sys; sys.exit(0 if float('$MD') >= float('$TOT') + 0.2 else 1)"; then
  ffmpeg -y -v error -i "$M" -af "atrim=0:$TOT,asetpts=PTS-STARTPTS" -ar 44100 "$W/alas.wav"
else
  AW=$(python3 -c "print(round(float('$TOT') - float('$MD') + 3.2, 2))")
  python3 -c "import sys; sys.exit(0 if float('$AW') < float('$MD') - 1 else 1)" || { echo "GAGAL: musik terlalu pendek ($MD dtk) untuk video $TOT dtk; buat musik lebih panjang"; exit 1; }
  ffmpeg -y -v error -i "$M" -i "$M" -filter_complex "[0:a]atrim=0:$AW,asetpts=PTS-STARTPTS[a];[1:a]asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=3:c1=tri:c2=tri,atrim=0:$TOT[m]" \
    -map "[m]" -ar 44100 "$W/alas.wav"
fi
if [ "${DUCK:-0}" = "1" ]; then
  FC="[1:a]volume=0.4[m];[0:a]apad=whole_dur=$TOT,asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.05:ratio=8[d];[v1][d]amix=inputs=2:duration=longest:normalize=0,atrim=0:$TOT,asetpts=PTS-STARTPTS[a]"
else
  FC="[0:a]apad=whole_dur=$TOT[vo];[1:a]volume=$VOL[d];[vo][d]amix=inputs=2:duration=longest:normalize=0,atrim=0:$TOT,asetpts=PTS-STARTPTS[a]"
fi
ffmpeg -y -v error -i "$VO" -i "$W/alas.wav" -filter_complex "$FC" -map "[a]" -ar 44100 "$W/campur.wav"
ffmpeg -hide_banner -nostats -i "$W/campur.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2> "$W/ukur.txt"
python3 - "$W" <<'E'
import json, re, sys
t = open(sys.argv[1] + "/ukur.txt").read()
j = json.loads(re.findall(r"\{[^{}]*\}", t)[-1])
open(sys.argv[1] + "/ukur.args", "w").write("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
    % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"]))
E
FADE=$(python3 -c "print(round(float('$TOT') - 2.0, 2))")
ffmpeg -y -v error -i "$W/campur.wav" -af "$(cat "$W/ukur.args"),alimiter=limit=0.95,afade=t=out:st=$FADE:d=2.0" -ar 48000 -c:a aac -b:a 192k "$W/audio.m4a"
ffmpeg -y -v error -i "$VID" -i "$W/audio.m4a" -map 0:v -map 1:a -c copy -t "$TOT" -movflags +faststart "$OUT"
AD=$(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 "$OUT")
echo "JADI $OUT · video $TOT dtk · audio $AD dtk"
python3 -c "import sys; sys.exit(0 if abs(float('$AD') - float('$TOT')) < 0.15 else 1)" || echo "PERINGATAN: audio dan video beda panjang; periksa sebelum kirim"
ffmpeg -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo
<<<AKHIR>>>

<<<BERKAS alat/jadikan.sh>>>
#!/bin/bash
# jadikan.sh <nama-versi> [fps] - dari folder proyek: cek HyperFrames -> render film/ -> mix musik -> versi kirim -> lembar kontak.
#   bash alat/jadikan.sh v1            # 24 fps dari klip mentah (cara video profil yang tayang dibuat)
#   bash alat/jadikan.sh v1-60 60      # 60 fps, hanya kalau klip di film/ sudah diganti hasil alat/pasca.py
#   GPU=1 bash alat/jadikan.sh v1      # tambah --gpu kalau laptop punya GPU yang dipakai Chrome (lebih cepat)
# Hasil: hasil/<nama>-diam.mp4 (render, narasi saja), hasil/<nama>.mp4 (narasi + musik, -14 LUFS),
#        hasil/<nama>-kirim.mp4 (< 50 MB, untuk diunggah), hasil/<nama>-kontak.jpg (1 frame per detik).
# Terukur di produksi: video 96 dtk, 24 fps, -w 2 --gpu (GPU kelas GTX 1660) = 1 mnt 54 dtk; uji Nov 2026: video 122 dtk = 3 mnt 44 dtk
# di PC yang sama saat sedang dipakai banyak proses lain. Laptop tanpa GPU: belum terukur.
# Satu render sekali; jangan jalankan dua render HyperFrames bersamaan (memori). Jangan render 4K di laptop.
# Render panjang di latar: setsid nohup bash alat/jadikan.sh v1 > kerja/jadikan-v1.log 2>&1 < /dev/null &
#   lalu tunggu baris SELESAI / GAGAL di log (jangan menebak dari diamnya).
set -e
N="${1:?pakai: jadikan.sh <nama-versi> [fps]}"; FPS="${2:-24}"; HF=0.8.221
[ -f film/index.html ] || { echo "GAGAL: film/index.html belum ada (python3 alat/bangun-film.py film.json)"; exit 1; }
[ -e "hasil/$N.mp4" ] && { echo "GAGAL: hasil/$N.mp4 sudah ada. Versi baru = nama baru (mis. ${N}b), jangan menimpa yang sudah dilihat pemilik"; exit 1; }
mkdir -p hasil kerja
# ruang sementara milik render INI saja (Chrome + ekstrak frame video, bisa 0,3-0,6 GB); dihapus begitu render selesai/gagal
TD="$(pwd)/kerja/tmp-hf-$N-$$"; mkdir -p "$TD"; trap 'rm -rf "$TD"' EXIT
export TMPDIR="$TD"
ROOT="$(pwd)"
cd film
npx --yes hyperframes@$HF check || echo "PERINGATAN check: baca pesannya. Render tetap dicoba (render produksi tidak memakai check sebagai gerbang; perilaku check pada rakitan ini belum diuji)"
echo "mulai render $(date +%T)"
npx --yes hyperframes@$HF render -f "$FPS" -q standard -w 2 --video-frame-format jpg ${GPU:+--gpu} -o "$ROOT/hasil/$N-diam.mp4" \
  || { echo "GAGAL render (kalau ENOENT frame hilang: ulangi sekali dengan nama versi baru)"; exit 1; }
cd "$ROOT"
echo "render selesai $(date +%T)"
rm -rf "$TD"; unset TMPDIR   # cache ekstrak frame render ini (hfcache-v*); cache render/snapshot lain tidak disentuh
bash alat/mix.sh "hasil/$N-diam.mp4" "hasil/$N.mp4"
SZ=$(wc -c < "hasil/$N.mp4"); DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "hasil/$N.mp4")
if [ "$SZ" -lt 49000000 ]; then
  cp "hasil/$N.mp4" "hasil/$N-kirim.mp4"
else
  VB=$(python3 -c "print(int(45e6 * 8 / float('$DUR') / 1000) - 200)")
  ENC="libx264 -preset medium"
  ffmpeg -hide_banner -encoders 2>/dev/null | grep -q h264_nvenc && ENC="h264_nvenc -preset p5"
  ffmpeg -hide_banner -encoders 2>/dev/null | grep -q h264_videotoolbox && [ "$(uname)" = Darwin ] && ENC="h264_videotoolbox"
  ffmpeg -y -v error -i "hasil/$N.mp4" -c:v $ENC -b:v ${VB}k -maxrate $((VB * 3 / 2))k -bufsize $((VB * 2))k -pix_fmt yuv420p \
    -c:a copy -movflags +faststart -map_metadata -1 "hasil/$N-kirim.mp4" || \
  ffmpeg -y -v error -i "hasil/$N.mp4" -c:v libx264 -preset medium -b:v ${VB}k -maxrate $((VB * 3 / 2))k -bufsize $((VB * 2))k \
    -pix_fmt yuv420p -c:a copy -movflags +faststart -map_metadata -1 "hasil/$N-kirim.mp4"
fi
BARIS=$(python3 -c "import math; print(max(1, math.ceil(float('$DUR') / 10)))")
ffmpeg -y -v error -i "hasil/$N-kirim.mp4" -vf "fps=1,scale=180:-2,tile=10x$BARIS" -frames:v 1 "hasil/$N-kontak.jpg"
echo "SELESAI hasil/$N-kirim.mp4 · $(ls -l "hasil/$N-kirim.mp4" | awk '{printf "%.1f MB", $5/1e6}') · $DUR dtk · lembar kontak hasil/$N-kontak.jpg"
<<<AKHIR>>>

<<<BERKAS alat/cek-sumber.py>>>
#!/usr/bin/env python3
"""cek-sumber.py SUMBER.md suara/naskah.txt [--baca] - gerbang fakta SEBELUM suara direkam: tiap kalimat naskah harus
punya baris di tabel "Cek naskah per kalimat" (SUMBER.md), dengan kutipan verbatim dari DUA sumber berbeda.

Bentuk tabel (contoh lengkap di templat/SUMBER.md). Satu kalimat boleh beberapa baris, satu baris per klaim:
  | kalimat naskah | klaim yang dicek | kutipan sumber 1 | sumber 1 | kutipan sumber 2 | sumber 2 | baca | hasil |
  hasil:  LOLOS        klaim fakta, dua kutipan dari dua sumber berbeda, sudah dibaca dan memuat klaimnya
          PENDAPAT     pendapat satu pihak, cukup satu sumber, ASAL kalimatnya menyebut siapa yang berpendapat
                       ("menurut", "kata", "menilai", ...) DAN nama media sumbernya ("..., kata X kepada <media>")
          BUKAN-FAKTA  hook/pertanyaan/ajakan tanpa klaim ("Tulis di komentar.")
          GAGAL        ditulis agen sendiri kalau kutipannya ternyata tidak memuat klaimnya (kalimat diganti atau dibuang)
  baca:   "utuh, utuh" = kutipan dicocokkan dengan teks MENTAH halamannya (dibuka sendiri / curl + cari teks).
          "utuh*" (lewat alat peringkas halaman) dan "potongan" (cuplikan hasil pencarian) tidak dihitung.

Yang diperiksa skrip ini (BENTUK, bukan makna):
  - setiap kalimat naskah.txt ada di tabel (dicocokkan huruf dan angkanya, tanpa tanda baca);
  - baris LOLOS: dua kutipan terisi, dua sumber berbeda (domain/nama media), baca bukan potongan/utuh*;
  - ANGKA: setiap angka di kalimat (1965, 8, "enam", "tiga puluh") muncul di kutipan dari minimal dua sumber berbeda
    (sebagai angka, atau kata Indonesia/Inggris: enam/six). Pengecualian hanya dengan catatan "angka N: <alasan>" di kolom klaim;
  - baris PENDAPAT: kata atribusi + nama media ada di kalimat.
Yang TIDAK bisa diperiksa skrip: apakah kutipan memuat MAKNA klaimnya. Contoh nyata (uji Nov 2026): kalimat
"sesudah enam jenderal diculik dan dibunuh, dia mengambil alih komando Angkatan Darat" ditaruh di bawah dua sumber, padahal
sumber kedua menulis "six military officers" (perwira, bukan jenderal) dan sama sekali tidak memuat pengambilalihan komando.
Itu tugas agen: baca --baca, bandingkan tiap kata penting (angka, jabatan, kata kerja) dengan kedua kutipannya.
Keluar 0 = semua lolos bentuk; 1 = ada yang gagal (jangan rekam suara dulu).
"""
import re, sys
from urllib.parse import urlparse

a = [x for x in sys.argv[1:] if not x.startswith("--")]
if len(a) != 2:
    sys.exit(__doc__)
BACA = "--baca" in sys.argv
sumber_md, naskah_txt = (open(p, encoding="utf-8").read() for p in a)


def bersih(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


# ---------- angka ----------
SATUAN = {"dua": 2, "tiga": 3, "empat": 4, "lima": 5, "enam": 6, "tujuh": 7, "delapan": 8, "sembilan": 9}
EN = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
      "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
EN10 = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def kata_id(n):
    s = {v: k for k, v in SATUAN.items()}; s[1] = "satu"
    if n < 10: return s.get(n, "")
    if n == 10: return "sepuluh"
    if n == 11: return "sebelas"
    if n < 20: return s[n - 10] + " belas"
    if n < 100: return s[n // 10] + " puluh" + (" " + s[n % 10] if n % 10 else "")
    return ""


def kata_en(n):
    if n < 20: return EN[n]
    if n < 100: return EN10[n // 10] + ("-" + EN[n % 10] if n % 10 else "")
    return ""


def angka_di(teks):
    """angka dalam kalimat: digit (1965, 8, 15-35 -> 15 dan 35) dan kata Indonesia (enam, dua belas, tiga puluh).
    "satu" sengaja tidak dihitung ("satu ruangan", "kami satu" bukan klaim angka); "1" yang ditulis sebagai digit tetap dihitung."""
    hasil = [int(x) for x in re.findall(r"(?<![\d.,])\d+(?![\d])", teks.replace(".", "").replace(",", " ")) if len(x) < 7]
    t = re.findall(r"[a-z]+", teks.lower()); i = 0
    while i < len(t):
        w = t[i]
        if w in SATUAN or w in ("sepuluh", "sebelas"):
            n = SATUAN.get(w, 10 if w == "sepuluh" else 11)
            if i + 1 < len(t) and t[i + 1] == "belas":
                n += 10; i += 1
            elif w in SATUAN and i + 1 < len(t) and t[i + 1] == "puluh":
                n *= 10; i += 1
                if i + 1 < len(t) and t[i + 1] in SATUAN:
                    n += SATUAN[t[i + 1]]; i += 1
            hasil.append(n)
        i += 1
    return hasil


def ada_angka(n, kutipan):
    k = kutipan.lower()
    if re.search(rf"(?<!\d){n}(?!\d)", k.replace(".", "")):
        return True
    for w in (kata_id(n), kata_en(n)):
        if w and re.search(rf"\b{re.escape(w)}\b", k.replace("-", " ") if " " in w else k):
            return True
    return False


# ---------- sumber ----------
def identitas(sel):
    m = re.search(r"https?://[^\s)|]+", sel)
    if m:
        host = urlparse(m.group(0)).netloc.lower().split(":")[0]
        bag = [b for b in host.split(".") if b not in ("www", "m", "amp", "com", "co", "id", "org", "net", "go", "ac", "or", "en")]
        return bag[-1] if bag else host
    return bersih(re.split(r"\(|https?://", sel)[0])


def sumber_sama(x, y):
    if not x or not y:
        return False
    return x == y or (min(len(x), len(y)) >= 4 and (x in y or y in x))


def nama_media(sel):
    return re.split(r"\(|https?://", sel)[0].strip().strip('"').strip()


# ---------- tabel ----------
bag = re.search(r"^##\s*Cek naskah per kalimat.*?$(.*?)(?=^##\s|\Z)", sumber_md, flags=re.M | re.S | re.I)
if not bag:
    sys.exit("GAGAL: SUMBER.md belum punya bagian '## Cek naskah per kalimat' (salin dari templat/SUMBER.md)")
baris = []
for b in bag.group(1).splitlines():
    if not b.strip().startswith("|"):
        continue
    sel = [c.strip() for c in b.strip().strip("|").split("|")]
    if len(sel) < 8 or set(sel[0]) <= set("-: ") or sel[0].lower().startswith("kalimat"):
        continue
    baris.append(dict(zip(("kalimat", "klaim", "k1", "s1", "k2", "s2", "baca", "hasil"), sel[:8])))

kalimat = [k.strip() for b in naskah_txt.splitlines() for k in re.split(r"(?<=[.?!])\s+", b.strip()) if bersih(k)]
per = {}
for r in baris:   # satu baris tabel boleh memuat beberapa kalimat naskah sekaligus (mis. "Menurutmu, ...? Tulis di komentar.")
    for kk in re.split(r"(?<=[.?!])\s+", r["kalimat"]):
        if bersih(kk):
            per.setdefault(bersih(kk), []).append(r)

gagal_total, dijelaskan = 0, []
ATRIBUSI = r"\b(menurut|kata|katanya|menilai|menyebut|bilang|menduga|mengatakan|menyatakan|dikutip)\b"
for no, k in enumerate(kalimat, 1):
    rs = per.get(bersih(k), [])
    salah = []
    if not rs:
        salah.append("belum ada di tabel (belum dicek)")
    jenis = {r["hasil"].split()[0].upper().rstrip(".") if r["hasil"] else "" for r in rs}
    if "BUKAN-FAKTA" in jenis and len(jenis) == 1:
        if angka_di(k):
            salah.append("ditandai BUKAN-FAKTA tapi memuat angka: angka adalah klaim, beri kutipan")
    sumber_angka = []   # (identitas sumber, kutipan) yang dihitung untuk angka
    for r in rs:
        h = r["hasil"].split()[0].upper().rstrip(".") if r["hasil"] else ""
        bc = r["baca"].lower()
        if h == "BUKAN-FAKTA":
            continue
        if h == "GAGAL":
            salah.append(f"klaim «{r['klaim']}» ditandai GAGAL: ganti kalimatnya dengan versi yang didukung dua sumber, atau buang")
            continue
        if h not in ("LOLOS", "PENDAPAT"):
            salah.append(f"klaim «{r['klaim'] or '?'}»: kolom hasil kosong/tidak dikenal ({r['hasil'] or '-'}); isi sesudah membaca kedua kutipan")
            continue
        if "potongan" in bc or "*" in bc:
            salah.append(f"klaim «{r['klaim']}»: baca «{r['baca']}»; cocokkan kutipan dengan teks mentah halaman, lalu tulis 'utuh'")
        if not (r["k1"] and r["s1"]):
            salah.append(f"klaim «{r['klaim']}»: kutipan/sumber 1 kosong")
            continue
        sumber_angka.append((identitas(r["s1"]), r["k1"]))
        if h == "PENDAPAT":
            if not re.search(ATRIBUSI, k.lower()):
                salah.append("PENDAPAT tanpa atribusi di kalimat (tulis 'menurut X', 'kata X', 'X menilai')")
            media = nama_media(r["s1"])
            if media and bersih(media) not in bersih(k):
                salah.append(f"PENDAPAT: nama media «{media}» belum disebut di kalimat (mis. '..., kata X kepada {media}')")
            continue
        if not (r["k2"] and r["s2"]):
            salah.append(f"klaim «{r['klaim']}»: kutipan/sumber 2 kosong (fakta butuh dua sumber; pendapat: tandai PENDAPAT)")
            continue
        if sumber_sama(identitas(r["s1"]), identitas(r["s2"])):
            salah.append(f"klaim «{r['klaim']}»: sumber 1 dan 2 sama ({identitas(r['s1'])})")
        sumber_angka.append((identitas(r["s2"]), r["k2"]))
    if rs and not (jenis <= {"BUKAN-FAKTA"}):
        catat = " ".join(r["klaim"] for r in rs).lower()
        perlu = 1 if jenis == {"PENDAPAT"} else 2
        for n in dict.fromkeys(angka_di(k)):
            ids = []
            for s, q in sumber_angka:
                if ada_angka(n, q) and not any(sumber_sama(s, x) for x in ids):
                    ids.append(s)
            if len(ids) < perlu:
                if re.search(rf"angka {n}\s*:", catat):
                    dijelaskan.append(f"kalimat {no}: angka {n} dijelaskan di kolom klaim, pemilik ikut menilai")
                else:
                    salah.append(f"angka {n} hanya ada di kutipan {len(ids)} sumber ({', '.join(ids) or '-'}); butuh {perlu}")
    if salah:
        gagal_total += 1
        print(f"GAGAL  {no:2d}. {k}")
        for s in salah:
            print(f"         - {s}")
    else:
        print(f"lolos  {no:2d}. {k}  [{'/'.join(sorted(jenis))}]")
    if BACA and rs:
        for r in (r for r in rs if r["k1"]):
            print(f"         klaim: {r['klaim']}\n           1: «{r['k1']}» ({nama_media(r['s1'])})\n           2: «{r['k2']}» ({nama_media(r['s2'])})")
ns = {bersih(k) for k in kalimat}
for kk, rs in per.items():
    if kk not in ns:
        print(f"info: tabel memuat kalimat yang tidak ada di naskah (naskah berubah? perbarui tabelnya): «{rs[0]['kalimat'][:70]}»")
for d in dijelaskan:
    print("DIJELASKAN:", d)
print(f"{len(kalimat)} kalimat, {gagal_total} gagal. " + ("VONIS: LOLOS BENTUK. Sekarang baca ulang tiap klaim dengan --baca "
      "(jabatan, kata kerja, angka) sebelum merekam suara." if not gagal_total else
      "VONIS: JANGAN REKAM SUARA. Perbaiki kalimat yang gagal (ubah jadi versi yang didukung dua sumber, atau buang)."))
sys.exit(1 if gagal_total else 0)
<<<AKHIR>>>

<<<BERKAS alat/snapshot.sh>>>
#!/bin/bash
# snapshot.sh <detik,detik,...> [folder-keluar] - foto diam komposisi film/ di detik-detik itu, untuk dicek SEBELUM render.
#   bash alat/snapshot.sh 1.5,6,12.4,28.3          # hasil: cek/snap-<jam>/frame-*.png + contact-sheet.jpg
# Ambil detik di tengah SETIAP lapisan teks, peta, dan kartu akhir (§14.3).
# Ruang sementara: TMPDIR diarahkan ke folder milik snapshot INI (kerja/tmp-snap-<pid>), lalu folder itu dihapus begitu
# snapshot selesai, berhasil atau gagal. Tanpa ini HyperFrames menaruh ekstrak frame video di
# /tmp/hyperframes-extract-cache-*/hfcache-v*-* (0,3-0,6 GB per folder, terukur) dan tidak menghapusnya; di sebagian Linux
# /tmp ada di RAM. Folder cache lain (render yang sedang jalan, program lain) tidak disentuh.
set -u
AT="${1:?pakai: snapshot.sh 1.5,6,12.4 [folder-keluar]}"; HF=0.8.221
[ -f film/index.html ] || { echo "GAGAL: film/index.html belum ada (python3 alat/bangun-film.py film.json)"; exit 1; }
mkdir -p kerja cek
T="$(pwd)/kerja/tmp-snap-$$"; mkdir -p "$T"
trap 'rm -rf "$T"' EXIT
OUT="${2:-cek/snap-$(date +%H%M%S)}"
( cd film && TMPDIR="$T" npx --yes hyperframes@$HF snapshot --at "$AT" ) > kerja/snapshot.log 2>&1
RC=$?
D=$(ls -td film/.hyperframes/artifacts/snapshots/*/ 2>/dev/null | head -1)
if [ $RC -ne 0 ] || [ -z "$D" ]; then echo "GAGAL snapshot (lihat kerja/snapshot.log)"; exit 1; fi
mkdir -p "$OUT" && cp "$D"/*.png "$D"/*.jpg "$OUT"/ 2>/dev/null
echo "JADI $OUT: $(ls "$OUT"/*.png | wc -l) gambar. Lihat tiap PNG (teks terpotong, menutupi wajah, bertumpuk, peta terbaca)."
<<<AKHIR>>>

<<<BERKAS templat/SUMBER.md>>>
# SUMBER - <judul video> (riset <tanggal>)

Aturan: setiap fakta yang masuk naskah punya minimal DUA sumber yang saling cocok. Kutipan disalin verbatim (pendek, maks ±125 huruf),
SATU kutipan per sumber: kutipan sumber 2 harus dari halaman sumber 2 sendiri, bukan kutipan sumber 1 yang dianggap "sama".
Kolom "baca": `utuh` = kutipannya dicocokkan dengan teks MENTAH halaman itu (dibuka sendiri, atau `curl` lalu cari teksnya);
`utuh*` = dibaca lewat alat peringkas halaman (kutipan bisa terparafrase; belum dihitung); `potongan` = cuplikan hasil pencarian
(belum dihitung).
Fakta yang sumbernya bertentangan: tulis keduanya, lalu pilih bentuk paling aman di naskah (mis. "tahun 1952", bukan tanggal yang beda-beda).
Pendapat satu pihak (pendukung/penolak, pengamat) boleh SATU sumber, asal di naskah ditulis sebagai pendapat dan medianya disebut:
"..., kata X kepada <media>" / "menurut X, dikutip <media>". Fakta yang terselip di dalam pendapat itu (angka, tanggal, jabatan) tetap butuh dua sumber.

## Daftar pertanyaan riset (jenis b, profil tokoh; jenis a: ganti dengan siapa/kapan/di mana/apa akibatnya)
1. Pemicu: apa yang terjadi pekan ini, tanggal persisnya, kata siapa (dua media).
2. Tanggapan pihak tokoh (atau "belum ada tanggapan") dan tanggapan pihak lawan.
3. Lahir: tempat, tanggal (sumber yang bertentangan dicatat).
4. Pendidikan / awal karier.
5. Tiap jabatan atau peristiwa penting: tahun + jabatan persis.
6. Satu momen yang mudah diingat (julukan, kejadian).
7. Kontroversi/tuduhan: siapa yang menuduh, kapan, hasilnya (putusan / dihentikan / tidak pernah diadili).
8. Perkara hukum yang masih berjalan: status resmi, kata siapa, tanggal.
9. Posisi sekarang (atau wafat: tanggal, tempat dimakamkan).
10. Kedua kubu: siapa mendukung, siapa menolak, dan berapa sumber untuk masing-masing.
11. Foto arsip di Commons: judul berkas, pembuat, templat lisensinya.
Terukur (uji Nov 2026, profil tokoh, 15 pertanyaan): subagen riset 28 menit, 140 pemanggilan alat, ±309 ribu token.

## Pemicu (kabar terbaru / alasan video ini dibuat hari ini)
| fakta | kutipan verbatim sumber 1 | sumber 1 (URL, tanggal) | kutipan verbatim sumber 2 | sumber 2 (URL, tanggal) | baca |
|---|---|---|---|---|---|
| | | | | | |

## Riwayat / kronologi
| fakta | kutipan verbatim sumber 1 | sumber 1 | kutipan verbatim sumber 2 | sumber 2 | baca |
|---|---|---|---|---|---|
| | | | | | |

## Pendapat (satu pihak; boleh satu sumber, wajib disebut sebagai pendapat + nama medianya)
| siapa berpendapat | isi pendapat (kutipan verbatim) | media (URL, tanggal) | baca |
|---|---|---|---|
| | | | |

## Perkara hukum yang masih berjalan (kalau ada)
| status resmi saat ini (diduga / tersangka / terdakwa / putusan) | kata siapa (penyidik, jaksa, hakim) | tanggal | tanggapan pihak tokoh (kutipan, atau "belum ada") | sumber 1 | sumber 2 |
|---|---|---|---|---|---|
| | | | | | |

## Foto arsip (hook)
| berkas | judul Commons | pembuat | lisensi + jenisnya (dari foto-arsip/LISENSI.txt, mis. "PD-IDGov: domain publik di Indonesia") | tautan |
|---|---|---|---|---|
| | | | | |

## Jangan dimasukkan
- (klaim yang cuma satu sumber, spekulasi media, angka yang tidak cocok, tuduhan yang ditulis sebagai fakta, motif yang belum dijelaskan pihak berwenang)

## CEK ULANG SEBELUM TAYANG
- (fakta yang bisa berubah dalam hitungan hari: status jabatan, jadwal sidang/paripurna, pernyataan terbaru)

## Cek naskah per kalimat
Diisi SESUDAH naskah ditulis, SEBELUM suara direkam. Satu baris per klaim (satu kalimat boleh beberapa baris). Kolom kalimat disalin
persis dari `suara/naskah.txt`. Untuk tiap baris: buka lagi halaman kedua sumbernya, cari kutipannya di teks mentah, lalu periksa
bahwa kutipan itu memuat klaimnya: angka, jabatan, dan kata kerjanya (contoh gagal nyata: naskah "enam jenderal ... mengambil alih
komando", sumber kedua hanya "six military officers" dan tidak menyebut komando sama sekali). Baru isi kolom hasil:
`LOLOS` / `PENDAPAT` / `BUKAN-FAKTA` / `GAGAL`. Lalu jalankan `python3 alat/cek-sumber.py SUMBER.md suara/naskah.txt --baca`.
Angka yang memang tidak tertulis sama persis di kutipan (mis. naskah "lebih dari tiga puluh tahun", sumber "32 tahun"): tulis
alasannya di kolom klaim sebagai `angka 30: <alasan>`; pemilik ikut menilai.
| kalimat naskah | klaim yang dicek | kutipan sumber 1 | sumber 1 | kutipan sumber 2 | sumber 2 | baca | hasil |
|---|---|---|---|---|---|---|---|
| Malam itu, 28 Oktober 1928, di Batavia. | tanggal dan kota kongres | <kutipan verbatim yang memuat 28 Oktober 1928 dan Batavia> | <media 1, URL, tanggal> | <kutipan verbatim> | <media 2, URL, tanggal> | utuh, utuh | LOLOS |
| Kamu mau memakainya untuk apa? | - | | | | | | BUKAN-FAKTA |
<<<AKHIR>>>

<<<BERKAS templat/naskah.md>>>
# Naskah Short sejarah / profil tokoh (isi SESUDAH SUMBER.md lengkap, SEBELUM suara)

Ukuran utama = DETIK NARASI (kata pertama sampai kata terakhir, dicetak alat/kata.py): video yang tayang 92-115 dtk, video 96-120 dtk.
Jumlah kata hanya perkiraan, dan satuannya harus jelas:
- `naskah.txt` ditulis dengan ANGKA seperti Scribe menulisnya ("8 Juni 1921", "1965"); `vo.txt` menulis angka sebagai kata.
- Terukur di uji Nov 2026 (satu sampel): naskah.txt 226 kata = vo.txt 275 kata lisan = narasi 117,6 dtk (1,92 kata naskah/dtk,
  2,34 kata lisan/dtk). Itu sedikit di atas 115 dtk.
- Jadi untuk 92-115 dtk: ±177-221 kata naskah.txt (bentuk angka), dihitung dari tempo uji itu. Angka "190-237 kata" dari video
  yang tayang dulu tidak mencatat bentuk hitungnya.
Satu narator, bahasa tutur (orang bercerita ke teman), bukan siaran pers.

## Aturan kalimat
- **Kalimat pertama = hook pertanyaan kontras** yang menyebut ujung ceritanya (dulu vs sekarang, tinggi vs jatuh, dekat vs berseberangan).
  Contoh bentuk: "Bagaimana <posisi awal> bisa berakhir <posisi sekarang>?" / "Dari <A> sampai <B>. Siapa sebenarnya <nama>?"
- **Kalimat terakhir = pertanyaan ke penonton** yang memancing komentar dua kubu, lalu "Tulis di komentar."
- Kalimat utuh dan pendek. Pakai "dia", "bilang", "kata <lembaga>". Kutipan orang dijadikan kalimat tidak langsung
  ("Katanya, ..."), jangan narator berbicara sebagai tokoh.
- Jabatan ditulis lengkap (Menteri Sekretaris Negara, bukan singkatan yang bisa salah dibaca TTS).
- Di `vo.txt` angka ditulis sebagai kata ("tahun sembilan belas dua puluh delapan"). Di layar (kartu fakta) pakai angka.
- Kronologi bergulir: tiap kalimat membawa satu tahun/jabatan/tempat baru. Satu ide per kalimat, satu kalimat per klip.
- Pakai hanya fakta yang ada di SUMBER.md dengan dua sumber. Yang belum pasti tidak masuk.
- Sesudah naskah selesai dan SEBELUM suara: isi tabel "Cek naskah per kalimat" di SUMBER.md, lalu
  `python3 alat/cek-sumber.py SUMBER.md suara/naskah.txt --baca`. Kalimat yang gagal: ganti dengan versi yang didukung dua
  sumber, atau buang. Contoh nyata: "enam jenderal diculik dan dibunuh, dia mengambil alih komando Angkatan Darat" (sumber kedua
  hanya "six military officers", tanpa komando) diganti "enam perwira Angkatan Darat diculik dan dibunuh, dia memimpin pasukan
  melawan gerakan itu" (kedua bagian punya dua kutipan).

## Aturan tokoh nyata dan perkara hukum (wajib)
- Perkara yang masih berjalan: tulis "diduga", "ditetapkan tersangka", "menurut penyidik", "belum ada putusan".
  Jangan menyatakan bersalah. Jangan menulis motif yang belum dijelaskan pihak berwenang.
- Kalau tanggapan pihak tokoh belum ada, katakan begitu ("Pihak <nama> belum memberi tanggapan").
- Tuduhan lama ditulis sebagai tuduhan, disertai hasilnya ("namanya ikut dituduh terlibat, tapi dia tidak pernah dihukum").
- Kritik ditulis atas nama pengkritiknya ("menurut <lembaga/tokoh>, ..."), bukan suara narator.
- DUA KUBU vs dua sumber: klaim FAKTA tetap butuh dua sumber. PENDAPAT satu pihak boleh dari satu media, asal kalimatnya
  menyebut siapa yang berpendapat DAN medianya ("Sebuah partai pendukung menilai gelar itu layak, kata pengurusnya kepada <media>").
  Kalau satu kubu sama sekali tidak punya sumber yang bisa disebut: tulis umum di pertanyaan penutup ("Ada yang mendukung,
  ada yang menolak. Menurutmu?"), jangan mengarang pernyataannya.
- Dilarang hoaks dan klaim spekulatif ("X ditangkap", "X jadi wapres") yang tidak ada di sumber.

## Kerangka (b) PROFIL TOKOH dari berita ramai (bentuk yang paling banyak ditonton)
1. Pemicu pekan ini (2-4 kalimat): apa yang terjadi, siapa bilang apa, kenapa ramai. Akhiri "Lalu, siapa sebenarnya <nama>?"
   Dua kubu masuk di sini kalau masing-masing punya sumber (pendapat: "menurut X, dikutip <media>").
2. Asal-usul (1-2 kalimat): lahir di mana, tahun berapa, sekolah/awal karier.
3. Naik (3-5 kalimat): jabatan/peristiwa demi peristiwa dengan tahun, satu momen yang mudah diingat (julukan, kejadian).
4. Sisi gelap / kontroversi (1-3 kalimat): ditulis atas nama penuduh/pengkritik, beserta hasilnya.
5. Kini (1-2 kalimat): posisi sekarang, apa yang sedang dikerjakan.
6. Penutup: rangkuman dua ujung ("Dari <A> sampai <B>.") + pertanyaan dua kubu + "Tulis di komentar."

## Kerangka (a) PERISTIWA SEJARAH per tanggal
1. Hook: tanggal + satu taruhan ("Malam itu, 28 Oktober 1928, di Batavia. ..." diikuti pertanyaan yang membuat penasaran).
2. Siapa yang terlibat dan apa taruhannya.
3. Kronologi kejadian, jam/hari bergulir.
4. Momen puncak (kalimat yang jadi kata kunci besar di layar).
5. Akibatnya sampai hari ini.
6. Pertanyaan ke penonton.
Catatan angka (Facebook, Nov 2026): empat video per tanggal (61-70 dtk) mendapat 41-247 view; satu cerita tokoh dari berita
ramai (126 dtk) mendapat 69.840 view sehari sesudah tayang dan 220.828 view enam hari sesudahnya. Yang berubah bersamaan: topik, hook, panjang, animasi. Jadi topik ramai
menang jelas, tetapi bagian mana yang paling berperan belum terpisah.

## Contoh (a): naskah episode Sumpah Pemuda (fakta dicek di SUMBER episode itu; cek ulang sebelum dipakai)
```
Malam itu, 28 Oktober 1928, di Batavia.
Para pemuda dari berbagai daerah duduk dalam satu ruangan.
Bahasa mereka berbeda. Kebiasaan mereka berbeda.
Tapi mereka punya satu mimpi.
Selama dua hari, mereka berunding dalam sebuah kongres.
Di akhir kongres, seorang pemuda bernama Yamin menuliskan rumusan ikrar.
Ketua kongres lalu membacakannya, dan semua utusan menyetujuinya.
Satu tanah air, tanah air Indonesia.
Satu bangsa, bangsa Indonesia.
Satu bahasa persatuan, bahasa Indonesia.
Di ruangan itu, sebuah biola memainkan lagu Indonesia Raya, tanpa syair.
Waktu itu negeri kita masih dijajah. Tapi para pemuda sudah berani berkata: kami satu.
Awalnya rumusan itu hanya disebut Putusan Kongres. Nama Sumpah Pemuda datang belakangan.
Hari ini kamu berbicara dengan bahasa itu. Bahasa yang mereka sepakati.
Kamu mau memakainya untuk apa?
```
Hal yang sengaja dihindari di naskah itu karena sumbernya berbeda-beda: jam rapat, gedung per sesi, kapan persisnya lagu
dimainkan. Nama pemain biola tidak disebut karena TTS sering salah membacanya.

## Simpan sebagai
- `suara/naskah.txt`: naskah polos dengan ANGKA (dipakai `alat/kata.py` dan `alat/cek-sumber.py`).
- `suara/vo.txt`: naskah yang sama + tag ekspresi (lihat `templat/vo.txt`), angka ditulis sebagai kata.
<<<AKHIR>>>

<<<BERKAS templat/vo.txt>>>
[serious, intrigued documentary narrator] Malam itu, dua puluh delapan Oktober sembilan belas dua puluh delapan, di Batavia. [storyteller] Para pemuda dari berbagai daerah duduk dalam satu ruangan.

[measured] Bahasa mereka berbeda. Kebiasaan mereka berbeda. [warm] Tapi mereka punya satu mimpi.

[pause] [storyteller] Selama dua hari, mereka berunding dalam sebuah kongres. Di akhir kongres, seorang pemuda bernama Yamin menuliskan rumusan ikrar. [building] Ketua kongres lalu membacakannya, dan semua utusan menyetujuinya.

[pause] [firm, proud] Satu tanah air, tanah air Indonesia. Satu bangsa, bangsa Indonesia. Satu bahasa persatuan, bahasa Indonesia.

[pause] [softer] Di ruangan itu, sebuah biola memainkan lagu Indonesia Raya, tanpa syair.

[serious] Waktu itu negeri kita masih dijajah. [firm] Tapi para pemuda sudah berani berkata: kami satu.

[pause] [lightly curious] Awalnya rumusan itu hanya disebut Putusan Kongres. Nama Sumpah Pemuda datang belakangan.

[long pause] [slow, reflective] Hari ini kamu berbicara dengan bahasa itu. Bahasa yang mereka sepakati. [direct, inviting the viewer] Kamu mau memakainya untuk apa?
<<<AKHIR>>>

<<<BERKAS templat/shot.tsv>>>
# nama	plat	acuan	seed	isi (satu klip = satu kalimat narasi = 8 dtk; tiap plat dipakai SATU kali; acuan dipisah +, "-" kalau tanpa tokoh; nama = identitas klip: ganti plat/prompt/seed lalu jalankan rantai.sh lagi -> versi baru -v2)
s01-jalan	pl-jalan-batavia-1928	-	9401	jalan Batavia malam, lampu jalan, gerbang rumah besar, tanpa orang
s02-gerbang	pl-gerbang-kongres	pemuda-belakang	9402	seorang pemuda berpeci berjalan masuk gerbang, dari belakang
s03-meja	pl-meja-kertas	-	9403	meja kayu, kertas dan pena, cahaya lampu minyak
<<<AKHIR>>>

<<<BERKAS templat/prompt-klip-tempat.txt>>>
r34l1sm

subject_definitions:
<Subject 1> is a quiet street in Batavia, Dutch East Indies, on a night in October 1928, from <Picture 1>, with a large whitewashed colonial house behind a low brick wall, a deep covered veranda with warmly lit shuttered windows, an open wooden gate, two bicycles leaning on the wall, an unpaved dirt road and one old street lamp on a wooden pole. The street is empty and quiet.
The street and every background come from <Picture 1>.

summary:
[reference generation] The target video is an 8-second, single-shot view of the night street of <Subject 1>. The leaves of a tree stir in a light breeze and moths circle the street lamp while the lit windows glow quietly.

retention_analysis:
<Subject 1> (appears in every shot): fully_preserved - the colonial house, the veranda, the lit windows, the brick wall, the open gate, the two bicycles, the dirt road and the street lamp of <Picture 1>, every object staying in place.

detailed_description:
The target video is real archival-looking documentary footage, calm and expectant, warm lamp light against a deep blue-black sky in a tall vertical 9:16 frame, low contrast, faded vintage colours with gentle film grain, deep focus. The camera holds one locked-off static shot for the whole video, ending at the same distance at which it started. The street is a solid, rigid, completely still set that stays exactly as it is in the first frame. Only the leaves, the moths and the soft flicker of the lamp move. Every wall, gate and surface is plain and unmarked.
[Shot 1] A wide shot at eye level from the middle of the dirt road of <Subject 1>, the street lamp at the left and the lit house at the right. The leaves of a tree beside the wall stir gently in the breeze, a few moths circle the street lamp, and the warm light in the shuttered windows glows steadily. This one shot holds as a single continuous take for the whole 8 seconds.

overall_soundscape:
Crickets, a light night breeze in the leaves, a faint murmur of voices from inside the house.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/prompt-klip-tokoh.txt>>>
r34l1sm

subject_definitions:
<Subject 1> is a long wide marble corridor inside a government building in Jakarta, from <Picture 1>, with tall square columns, a polished floor reflecting soft ceiling light and potted palms along the wall.
<Subject 2> is an Indonesian man of about sixty with brown Southeast Asian skin, short neat black hair going grey at the sides and a broad, upright build, from <Picture 2>, in a dark navy tailored suit, a white shirt, dark trousers and black shoes, seen only from behind, the back of his head toward the camera.
The corridor and every background come from <Picture 1>.

summary:
[reference generation] The target video is an 8-second, single-shot scene in the corridor of <Subject 1>. The man of <Subject 2> walks steadily and upright away from the camera down the middle of the corridor.

retention_analysis:
<Subject 1> (appears in every shot): fully_preserved - the marble corridor, the columns, the polished floor and the potted palms of <Picture 1>.
<Subject 2> (appears in every shot): partially_preserved - an Indonesian man of about sixty with brown skin and short black hair going grey at the sides, in a dark navy suit, from behind only, the back of his head toward the camera.

detailed_description:
The target video is real live-action documentary news footage, composed and quietly serious, soft even ceiling light in a tall vertical 9:16 frame, low contrast, natural colours, deep focus. The camera holds one locked-off static shot from behind him for the whole video, ending at the same distance at which it started. The corridor is a solid, rigid, still set; this one man is the only person in it and the only thing that moves. Every wall, door and surface is plain and unmarked.
[Shot 1] A medium wide shot at eye level from behind <Subject 2> in <Subject 1>. He walks steadily away from the camera with an upright posture and measured steps, his arms swinging slightly, his head facing straight forward the whole time, his reflection moving on the polished floor. This one shot holds as a single continuous take for the whole 8 seconds.

overall_soundscape:
Firm leather footsteps echoing on marble, a quiet building hum, distant indistinct voices.

non_diegetic_music:
N/A
<<<AKHIR>>>

<<<BERKAS templat/gambar-plat.txt>>>
Make one real, unedited documentary photograph, vertical 9:16 portrait frame, saved in this folder as pl-jalan-batavia-1928.png: a quiet street in Batavia, Dutch East Indies, on a night in October 1928, a large whitewashed colonial house behind a low brick wall with a deep covered veranda and warmly lit shuttered windows, an open wooden gate, two old bicycles leaning on the wall, an unpaved dirt road, one old street lamp on a wooden pole as the only light, a deep blue-black sky, no people. Slightly soft and grainy like a film photograph in muted natural colour. No readable text anywhere, no signs, no logos, no party symbols, no flags with emblems, no insignia, no portraits, no screens showing faces, no watermark.
<<<AKHIR>>>

<<<BERKAS templat/gambar-tokoh-belakang.txt>>>
Make one real, unedited documentary photograph, vertical 9:16 portrait frame, saved in this folder as tokoh-belakang.png: an Indonesian man of about sixty with brown Southeast Asian skin and short neat black hair going grey at the sides, a broad upright build, seen strictly from behind at full length, standing in a plain bright neutral grey studio, wearing a dark navy tailored suit, a white shirt collar showing at the neck, dark trousers and black shoes. His face is not visible at all. Slightly soft and grainy like a film photograph in muted natural colour. No readable text anywhere, no signs, no logos, no party symbols, no flags with emblems, no insignia, no portraits, no screens showing faces, no watermark.
<<<AKHIR>>>

<<<BERKAS templat/musik-gaya.txt>>>
Cinematic Indonesian documentary underscore for a vertical history short, fully instrumental, serious and curious with quiet tension. Low pulsing strings, a soft ticking clock, a plucked kecapi motif, deep muted taiko-like hits, sparse piano, about 92 BPM. Opens suspenseful, builds slowly with layered arpeggios, a steady reflective middle, and a calm unresolved ending. No vocals, no choir, no singing, no electric guitar, no EDM drops. It plays continuously at the same steady volume from the first second to the last, no fade out, no silence.
<<<AKHIR>>>

<<<BERKAS templat/peta.json>>>
{
 "_catatan": "Pola 'kumpul': titik dari beberapa daerah, rute ke satu kota. Titik di sini hanya ilustrasi 'berbagai daerah'; kalau daerah disebut di narasi atau label, harus cocok dengan SUMBER.md. Koordinat = lokasi kota (lintang, bujur desimal).",
 "id": "peta-1",
 "geojson": "data/ne_10m_admin_1_states_provinces.geojson",
 "kotak": [94.5, -11.5, 141.5, 6.5],
 "negara": ["IDN"],
 "durasi": 4.8,
 "titik": [
  {"id": "bt", "nama": "BATAVIA", "lon": 106.85, "lat": -6.20, "utama": true},
  {"id": "md", "lon": 98.67, "lat": 3.59},
  {"id": "pd", "lon": 100.35, "lat": -0.95},
  {"id": "yk", "lon": 110.37, "lat": -7.80},
  {"id": "bj", "lon": 114.59, "lat": -3.32},
  {"id": "mk", "lon": 119.43, "lat": -5.15},
  {"id": "mn", "lon": 124.84, "lat": 1.47},
  {"id": "am", "lon": 128.17, "lat": -3.70}
 ],
 "rute": [
  {"dari": "md", "ke": "bt", "mulai": 1.2, "lama": 1.4},
  {"dari": "pd", "ke": "bt", "mulai": 1.3, "lama": 1.4},
  {"dari": "yk", "ke": "bt", "mulai": 1.4, "lama": 1.4},
  {"dari": "bj", "ke": "bt", "mulai": 1.5, "lama": 1.4},
  {"dari": "mk", "ke": "bt", "mulai": 1.6, "lama": 1.4},
  {"dari": "mn", "ke": "bt", "mulai": 1.7, "lama": 1.4},
  {"dari": "am", "ke": "bt", "mulai": 1.8, "lama": 1.4}
 ],
 "kamera": {"skala_awal": 1.0, "skala_akhir": 1.25},
 "label_muncul": 2.7
}
<<<AKHIR>>>

<<<BERKAS templat/film.json>>>
{
 "_catatan": "Contoh bentuk untuk naskah Sumpah Pemuda. Semua detik di sini CONTOH: ganti dengan angka dari alat/kata.py. mulai = angka detik atau 'kata:<frasa narasi>'. total = akhir.mulai + 5,5 (kartu akhir). berkas klip = nama yang dicetak rantai.sh (versi ulang: ...-v2.mp4). Kredit <= ±20 kata (bangun-film.py menolak yang tidak sempat terbaca); sumber lengkap di caption.",
 "judul": "sumpah-pemuda",
 "vo": "suara/vo.mp3",
 "kata": "suara/kata.json",
 "vo_akhir": 68.7,
 "total": 74.4,
 "foto_hook": {"berkas": "foto-arsip/contoh-foto-kongres.jpg", "sampai": 3.0, "atas": 330},
 "karaoke_mulai": 3.3,
 "klip": [
  {"nama": "s01-jalan", "berkas": "klip/render/s01-jalan-s9401.mp4", "mulai": 3.0},
  {"nama": "s02-gerbang", "berkas": "klip/render/s02-gerbang-s9402.mp4", "mulai": "kata:Bahasa mereka berbeda"},
  {"nama": "s03-meja", "berkas": "klip/render/s03-meja-s9403.mp4", "mulai": "kata:Selama dua hari", "pakai_dari": 0.5, "lambat_maks": 1.6}
 ],
 "hook": {"sampai": 4.4, "baris": [
  {"teks": "28 OKTOBER 1928", "gaya": "kuning", "muncul": 0},
  {"teks": "BEDA BAHASA, BEDA DAERAH", "gaya": "besar", "muncul": 1.6},
  {"teks": "APA YANG MEMBUAT MEREKA SATU?", "gaya": "sedang", "muncul": 2.8}
 ]},
 "fakta": [
  {"mulai": "kata:Selama dua hari", "sampai": 16.5, "label": "KONGRES PEMUDA II", "isi": "BATAVIA, 27-28 OKTOBER 1928", "ukuran": "kecil"},
  {"mulai": "kata:Satu tanah air", "sampai": 30.2, "label": "IKRAR", "isi": "SATU TANAH AIR, SATU BANGSA, SATU BAHASA", "warna": "kuning", "ukuran": "kecil"}
 ],
 "peta": [
  {"berkas": "peta/peta-1.html", "mulai": "kata:Para pemuda dari berbagai daerah"}
 ],
 "penutup": {"mulai": "kata:Hari ini kamu", "sampai": 68.6, "label": "SUMPAH PEMUDA, 1928", "tanya": "KAMU MAU MEMAKAINYA UNTUK APA?"},
 "akhir": {"mulai": 68.9, "tanggal": "28 OKTOBER 1928", "judul": "SUMPAH PEMUDA", "seri": "",
           "kredit": "FOTO: <JUDUL COMMONS>, DOMAIN PUBLIK (WIKIMEDIA COMMONS). ADEGAN LAIN DRAMATISASI AI, BUKAN REKAMAN ASLI. SUMBER DI CAPTION."},
 "ganti_kata": {"JAMIN": "YAMIN"},
 "kata_kunci": ["BATAVIA", "SATU", "INDONESIA", "KAMI", "SUMPAH", "PEMUDA", "APA?"],
 "larut": 0.4
}
<<<AKHIR>>>

<<<BERKAS templat/caption.md>>>
# Caption - <judul video> (9:16, ±1:3x)

Berkas: `hasil/<nama>-kirim.mp4` (1080x1920). Fakta: `SUMBER.md`.
**CEK ULANG SEBELUM TAYANG:** <fakta yang bisa berubah: status jabatan, jadwal sidang, pernyataan terbaru>.

## Judul (YouTube <= 100 huruf)
<kata emosi/momen di depan>: <pertanyaan di akhir>?

## Deskripsi / caption
<2-3 kalimat pemicu: apa yang terjadi, kapan, kata siapa (kutipan pendek persis dari SUMBER.md)>

- <tahun>: <fakta 1>
- <tahun>: <fakta 2>
- <perkara hukum, kalau ada: "ditetapkan tersangka oleh <lembaga> pada <tanggal>; belum ada putusan; pihak <nama> <tanggapan / belum memberi tanggapan>">

<pertanyaan penutup yang sama dengan di video> Tulis di komentar.

Foto pembuka: <judul berkas>, <pembuat>, <lisensi> (Wikimedia Commons). Adegan lain dramatisasi AI, tokoh dari belakang, bukan rekaman asli.
Video dibuat dengan AI (MiniMax H3).
Sumber: <media 1>, <media 2>, ...

#<Tokoh> #<Topik> #<Peristiwa>

## Catatan unggah
- Label konten AI: YA (YouTube "Altered or synthetic content", Facebook/Instagram label AI, TikTok "AI-generated").
- Bukan konten anak.
<<<AKHIR>>>

<<<BERKAS templat/komposisi/kapsi-karaoke.html>>>
<template>
  <style>
    #root { position: absolute; inset: 0; font-family: "League Gothic", sans-serif; color: #f4f1ea; }
    #kk-clip { position: absolute; inset: 0; }
    #kk-c { position: absolute; inset: 0; }
    .kk-group { position: absolute; left: 0; top: 1480px; width: 1080px; padding: 0 108px; display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; opacity: 0; visibility: hidden; }
    .kk-word { position: relative; display: inline-block; padding: 6px 14px 0 14px; line-height: 1.02; letter-spacing: 0.02em; color: #ffffff; text-shadow: 0 4px 16px rgba(0, 0, 0, 0.7); transform-origin: 50% 60%; }
    .kk-bg { position: absolute; left: 14px; right: 14px; bottom: -2px; height: 6px; background: #ffd166; border-radius: 3px; opacity: 0; transform: scaleX(0); transform-origin: 0% 50%; z-index: -1; }
    .kk-t { position: relative; z-index: 1; }
  </style>
  <div id="root" data-composition-id="kapsi-karaoke" data-width="1080" data-height="1920">
    <div id="kk-clip" class="clip" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="kk-c"></div>
    </div>
  </div>
  <script>
    (function () {
      // jam kata dari ElevenLabs Scribe (suara/kata.json), diisi alat/bangun-film.py. k = kata kunci (membesar 1,16x)
      var WORDS = __WORDS__;
      var GROUPS = __GROUPS__;
      var tl = gsap.timeline({ paused: true });
      var c = document.getElementById("kk-c");
      GROUPS.forEach(function (g, gi) {
        var ws = WORDS.slice(g[0], g[1] + 1);
        var chars = ws.reduce(function (a, w) { return a + w.t.length + 1; }, 0);
        var size = chars <= 15 ? 112 : chars <= 21 ? 98 : 86;
        var next = gi + 1 < GROUPS.length ? WORDS[GROUPS[gi + 1][0]].s : 1e9;
        var start = Math.max(0, ws[0].s - 0.04);
        var end = Math.min(ws[ws.length - 1].e + 0.45, next - 0.04);
        var grp = document.createElement("div");
        grp.className = "kk-group";
        grp.id = "kk-g" + gi;
        ws.forEach(function (w, i) {
          var wi = g[0] + i;
          var el = document.createElement("span");
          el.className = "kk-word";
          el.id = "kk-w" + wi;
          el.style.fontSize = size + "px";
          var bg = document.createElement("span");
          bg.className = "kk-bg";
          bg.id = "kk-b" + wi;
          var tx = document.createElement("span");
          tx.className = "kk-t";
          tx.textContent = w.t;
          el.appendChild(bg);
          el.appendChild(tx);
          grp.appendChild(el);
        });
        c.appendChild(grp);
        tl.set(grp, { visibility: "visible" }, start);
        tl.fromTo(grp, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.12, ease: "power3.out" }, start);
        ws.forEach(function (w, i) {
          var wi = g[0] + i;
          var big = !!w.k;
          tl.to("#kk-b" + wi, { opacity: 1, scaleX: 1, duration: 0.12, ease: "power2.out" }, w.s);
          tl.fromTo("#kk-w" + wi, { scale: 1 }, { scale: big ? 1.16 : 1.05, duration: 0.1, ease: "power3.out", yoyo: true, repeat: 1 }, w.s);
          tl.to("#kk-b" + wi, { opacity: 0, duration: 0.1, ease: "power2.in" }, Math.max(w.e, w.s + 0.18));
        });
        tl.to(grp, { opacity: 0, duration: 0.08, ease: "power2.in" }, end - 0.08);
        tl.set(grp, { opacity: 0, visibility: "hidden" }, end);
      });
      window.__timelines["kapsi-karaoke"] = tl;
    })();
  </script>
</template>
<<<AKHIR>>>

<<<BERKAS templat/komposisi/grade.json>>>
{
 "preset": null,
 "intensity": 1,
 "adjust": {
  "exposure": 0,
  "contrast": 0.12,
  "highlights": -0.25,
  "shadows": 0.05,
  "whites": 0,
  "blacks": -0.05,
  "temperature": 0.04,
  "tint": 0,
  "vibrance": 0,
  "saturation": -0.08
 },
 "details": {
  "vignette": 0.15,
  "vignetteMidpoint": 0.5,
  "vignetteRoundness": 0,
  "vignetteFeather": 0.65,
  "grain": 0.08,
  "grainSize": 0.25,
  "grainRoughness": 0.5
 },
 "effects": {
  "blur": 0,
  "pixelate": 0,
  "chromaBleed": 0,
  "tapeDamage": 0,
  "tapeTracking": 0,
  "tapeNoise": 1,
  "tapeSpeed": 0.5,
  "filmArtifacts": 0,
  "halftone": 0,
  "halftoneSize": 0,
  "twoInkPrint": 0,
  "twoInkPrintSize": 0,
  "ascii": 0,
  "asciiSize": 0.06578947368421052,
  "asciiInvert": 0,
  "asciiStyle": 0,
  "asciiColor": 1,
  "asciiRotation": 0,
  "dither": 0,
  "ditherSize": 0,
  "bloom": 0,
  "bloomRadius": 8,
  "monoScreen": 0,
  "monoScreenSize": 0,
  "monoScreenAngle": 0,
  "monoScreenSpread": 0,
  "monoScreenShape": 0,
  "monoScreenInvert": 0,
  "scanlines": 0,
  "scanlineCount": 0,
  "scanlineSoftness": 0,
  "chromaticAberration": 0,
  "chromaticAngle": 0,
  "crtCurvature": 0,
  "digitalGlitch": 0,
  "digitalGlitchColorSplit": 0,
  "digitalGlitchLineTear": 0,
  "digitalGlitchPixelate": 0,
  "digitalGlitchBlockAmount": 0,
  "digitalGlitchBlockDisplacement": 0,
  "digitalGlitchBlockOpacity": 0,
  "digitalGlitchSpeed": 0,
  "engraving": 0,
  "engravingSpacing": 0.4117647058823529,
  "engravingMinThickness": 0.2,
  "engravingMaxThickness": 0.4571428571428572,
  "engravingAngle": 0.25,
  "engravingContrast": 0.4666666666666667,
  "engravingSharpness": 0.59,
  "engravingWave": 0.2,
  "engravingWaveFrequency": 0.2222222222222222,
  "crosshatch": 0,
  "crosshatchSpacing": 0.28,
  "crosshatchThickness": 0.25,
  "crosshatchAngle": 0.25,
  "crosshatchContrast": 0.3333333333333333,
  "crosshatchEdges": 0.5,
  "crosshatchLineWeight": 0,
  "crosshatchWave": 0.33,
  "crosshatchWaveFrequency": 0.2222222222222222,
  "kuwahara": 0,
  "kuwaharaRadius": 0.14285714285714285,
  "kuwaharaSharpness": 0.3125,
  "kuwaharaSaturation": 0.5
 },
 "lut": null,
 "colorSpace": "rec709",
 "wheels": {
  "shadows": {
   "hue": 195,
   "amount": 0.1,
   "level": 0
  },
  "midtones": {
   "hue": 0,
   "amount": 0,
   "level": 0
  },
  "highlights": {
   "hue": 38,
   "amount": 0.07,
   "level": 0
  }
 }
}
<<<AKHIR>>>

