---
name: cek-video-agy
description: Menilai klip video AI hasil render (H3 atau model lain) sudah layak dipakai atau belum, lewat Gemini di Antigravity CLI `agy` memakai langganan Google AI milik pemilik. Dua kali tonton per klip: kecepatan asli dengan suara (omongan dan lip-sync, alur cerita, shot dan kamera, kesan AI slop) dan diperlambat 4x tanpa suara (anatomi tangan/badan/wajah, latar yang meleleh, gerak melayang), lalu satu daftar temuan berdetik dengan vonis LOLOS / PERLU DIPERBAIKI. Pakai sesudah tiap render di resep Paket Komplit AI, sebelum pasca dan rakit, atau saat diminta "cek video", "nilai klip", "udah ok belum", "ada slop gak", "/cek-video-agy".
---

# cek-video-agy: nilai klip video AI lewat Gemini (agy)

BACA SEMUA SAMPAI SELESAI sebelum memakai skill ini.

Tujuannya satu: **menjawab "klip ini sudah OK atau harus diulang?"** dengan bukti berdetik, sebelum klip masuk pasca dan rakit.
Skill ini TIDAK menggantikan mata pemilik. Gemini bisa salah ke dua arah (melewatkan cacat, atau mengarang cacat), jadi
temuan berat selalu dicek silang di frame aslinya (§3), dan keputusan akhir tetap di pemilik.

## 1. Syarat

- **Antigravity CLI `agy`** sudah terpasang dan login ke akun Google pemilik. Cek: `agy --version` dan `agy models`
  (harus muncul daftar model, mis. `gemini-4-argon-high`). Pakai langganan Google AI pemilik; tidak ada biaya per video,
  tetapi ada kuota harian. Kalau kuota habis, berhenti dan lanjut nanti; jangan pindah ke API berbayar tanpa izin pemilik.
- `ffmpeg` dan `python3` (sudah dipakai resep).
- **Video dikirim ke Google** untuk dinilai. Jangan menilai video berisi orang nyata tanpa izin orangnya.

Claude Code: salin folder ini ke `~/.claude/skills/` (`cp -r cek-video-agy ~/.claude/skills/`), buka sesi baru.
Agen lain: masukkan SKILL.md ini bersama berkas resep, lalu jalankan `alat/cek-video.sh` dengan jalur lengkapnya.

## 2. Cara pakai (satu klip sekali)

1. Tulis **`maksud.txt`** untuk klip itu: apa yang DIMINTA. Paling mudah: salin bagian `detailed_description` dari prompt
   klip itu (adegan, urutan aksi, dialog persis dengan detiknya, bingkai, kamera). Tambahkan apa yang memang disengaja
   (efek, sihir, gerak cepat, logat). Tanpa maksud.txt, Gemini menebak, dan tebakannya tidak berguna.
2. Jalankan:
   ```
   bash ~/.claude/skills/cek-video-agy/alat/cek-video.sh mentah/shot-a.mp4 maksud-shot-a.txt
   ```
   Pilihan: `MODEL=gemini-4-argon-high` (bawaan), `LAMBAT=4`, `BATAS=900` (detik per tonton), `AGY=/jalur/agy`.
3. Skrip membuat folder `cek-<nama>/` di samping video (hasil lama tidak ditimpa) berisi:
   - `a-cerita.md`: tonton A, kecepatan asli dengan suara: **omongan** (kata yang diucapkan lawan dialog yang diminta,
     bibir pas atau tidak, mulut bergerak saat hening, suara dari tokoh yang salah), **alur cerita** (aksi sesuai urutan dan
     detik, kesinambungan wajah/baju/benda, orang atau benda yang muncul/hilang), **shot** (ukuran bingkai, kamera merayap
     atau bergeser padahal diminta diam, potongan yang tidak diminta, tulisan/logo karangan), **kesan AI slop**.
   - `b-anatomi.md`: tonton B, diperlambat 4x tanpa suara dengan detik asli tercetak di gambar: **anatomi** (jumlah jari,
     tangan menembus benda, sendi mustahil, badan melebur, wajah berubah, gigi/mata aneh), **latar** (benda meleleh, garis
     lurus bergelombang), **gerak** (melayang, kaki meluncur, rambut/kain tanpa angin).
   - `hasil.json` gabungan dan ringkasan di layar: `HASIL: LOLOS` atau `HASIL: PERLU DIPERBAIKI`, lalu daftar temuan
     berdetik, yang paling parah dulu.
   - `lembar.jpg`: 8 frame merata untuk cek silang.

Kenapa dua kali tonton: agy mencuplik gambar ±1 frame per detik, sedangkan suara didengar penuh. Jari yang melebur
sesaat atau benda yang berkedip hilang di antara cuplikan. Salinan yang diperlambat 4x membuat cuplikannya ±4 frame per
detik video asli. Suara tetap dinilai di tonton A, pada kecepatan asli.

## 3. Sesudah hasil keluar (WAJIB)

1. **Cek silang tiap temuan "berat"** sebelum melapor ke pemilik: ambil frame di detik itu dan lihat sendiri.
   ```
   ffmpeg -v error -ss 3.5 -i mentah/shot-a.mp4 -frames:v 1 cek-shot-a/detik-3.5.jpg
   ```
   Untuk gerak/jari: `ffmpeg -v error -ss 3.0 -t 1 -i mentah/shot-a.mp4 -vf "fps=8,scale=320:-2,tile=8x1" cek-shot-a/3s.jpg`.
   Temuan yang tidak terlihat di frame: tulis "tidak terbukti" dan jangan dipakai alasan render ulang.
2. Laporkan ke pemilik: vonis, temuan yang terbukti (detik + apa), dan tunjukkan gambarnya. Pemilik yang memutuskan.
3. Keputusan yang wajar:
   - **LOLOS**, atau hanya temuan ringan: lanjut ke pasca/rakit.
   - **Berat di sebagian detik saja**: kalau resepnya mengizinkan, pakai bagian yang bersih (potong di rakit).
   - **Berat di bagian yang dipakai**: render ulang shot itu dengan **satu perubahan** (seed ATAU satu kalimat prompt ATAU
     plat), sesuai bab "Kalau gagal" di resepnya. Lalu nilai ulang klip barunya dengan skrip ini.
   - Omongan meleset (kata hilang/karangan, bibir tidak pas): periksa dulu trek kunci dan jam dialog di prompt; itu sebab
     paling sering, bukan seed.

## 4. Aturan supaya penilaiannya bisa dipercaya

- **Satu video per panggilan.** Jangan minta Gemini membandingkan dua video dalam satu tonton: yang diputar kedua hampir
  selalu "menang", apa pun isinya. Untuk memilih antara dua take, nilai masing-masing, lalu bandingkan daftar temuannya.
- **Jangan minta skor angka** (1–10). Skor tunggal goyang ±2 antar-panggilan dan cenderung memberi nilai tengah untuk
  semua video. Skill ini sengaja meminta daftar cacat berdetik dan vonis ya/tidak.
- **Selalu beri maksud.txt**, termasuk efek yang disengaja. Tanpa konteks, efek sihir atau gerak cepat dihukum sebagai cacat.
- Video panjang (lebih dari ±2 menit): potong per babak dan nilai satu per satu. Untuk menilai klip sebelum rakit, satu klip
  = satu panggilan.
- Ulang tonton yang sama kalau jawabannya janggal (mis. menyebut tokoh yang tidak ada); jangan langsung percaya.

## 5. Bedah video rujukan (pilihan)

Skill ini juga bisa dipakai membaca video rujukan (tren joget, episode drama) sebelum menulis naskah: panggil `agy`
langsung dengan pertanyaanmu sendiri, mis.
```
agy -p "Tonton video /jalur/lengkap/rujukan.mp4. Buat log shot: detik masuk-keluar, ukuran bingkai, gerak kamera, aksi,
dialog persis per detik." --add-dir /jalur/lengkap --model gemini-4-argon-high --dangerously-skip-permissions
```
Gemini sering salah menghitung detik potongan (cut). Kalau detik potongan penting, ukur dengan ffmpeg
(`ffmpeg -i rujukan.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep pts_time`) dan pakai angka itu.

## 6. Yang sudah terukur

Uji Paket Komplit AI, 27 Nov 2026, `agy` 1.5.18, model `gemini-4-argon-high`, dua klip komika 13 dtk dengan prompt dan suara yang
sama: satu klip yang kameranya diketahui merayap mendekat (kaki terpotong mulai ±detik 2), satu klip yang kameranya diam.
- Klip yang merayap: vonis PERLU DIPERBAIKI, temuan berat "kamera zoom-in, sepatu hilang dari frame mulai 0:02.0". Benar.
- Klip yang diam: soal kamera hanya temuan ringan ("bergeser halus"), tonton A menyatakan layak. Benar.
- Tonton A juga menangkap hal yang bisa dicek dengan telinga dan mata: dialog Melayu lengkap dan urut, bibir bergerak
  saat suara penonton (klip pertama), aksi yang tidak dilakukan (tidak ikut tertawa, menutup mulut dengan telapak).
- Tonton B klip yang diam memberi satu temuan "berat" (tangan kiri seperti berubah jadi tangan kanan di 0:12.7). Dicek di
  frame aslinya: tangan kabur karena gerak cepat lalu menutup mulut dengan wajar; **tidak terbukti**. Inilah sebabnya
  §3 langkah 1 wajib.
- Waktu: ±3–3,5 menit per tonton, ±7,5 menit per klip 13 dtk (dua tonton).

Aturan §4 (satu video per panggilan, tanpa skor angka, beri konteks efek yang disengaja) berasal dari pengalaman Paket Komplit AI
memakai Gemini untuk menilai video sebelumnya (Sep 2026); belum diukur ulang di `agy`.
