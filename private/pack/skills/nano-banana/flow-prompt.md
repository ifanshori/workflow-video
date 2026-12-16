# flow-prompt.md: prompt siap tempel untuk Google Flow (gambar resep Paket Komplit AI)

BACA SEMUA SAMPAI SELESAI sebelum memakai.

Dipakai bersama `SKILL.md` Jalur 1. Satu set yang harus nyambung (satu tokoh, tempat-tempatnya, frame awal dan akhir) =
**satu proyek Flow, satu obrolan**. Tempel prompt di kotak obrolan kanan ("What do you want to create?"), satu per satu,
tunggu gambarnya jadi (±35 detik), periksa, baru kirim prompt berikutnya.

Prompt 1–3 sudah diuji persis seperti di bawah (27 Nov 2026, Nano Banana Pro di Flow, gambar tidak memotong kredit):
tokoh dan tempatnya tetap sama di gambar gabungan. Prompt 4–5 mengikuti pola yang sama dan belum diuji satu per satu.

Cara mengisi:
- Ganti semua `{{...}}` dengan isi resepmu (lihat bab tokoh dan plat di berkas resep).
- Rasio: `portrait 9:16` untuk video vertikal, `landscape 16:9` untuk lipsync dan video lebar, `square 1:1` untuk kartu.
- Tokoh orang Indonesia: tulis ciri wajahnya lengkap seperti contoh (tanpa itu model sering memberi wajah Eropa atau India).
- **Jangan memberi nama pada lokasi** di prompt. Di uji, "Call this location Warung Pagi" membuat Flow menggambar papan
  bertulisan "WARUNG PAGI". Resep melarang tulisan di plat. Nama tokoh boleh, untuk dirujuk di prompt berikutnya.
- Tulis keadaan yang diinginkan dalam bentuk positif ("the place is empty and quiet", "plain unmarked walls").

Sesudah tiap gambar: buka gambarnya → ikon unduh → **2K (Upscaled)**. Simpan dengan nama yang diminta resep, mis.
`acuan/wajah.png`, `plat/plat-a.png`, `acuan/still-a.png`.

---

## 1. Tokoh (lembar acuan badan penuh)

```
Create one image with Nano Banana Pro, {{RASIO, mis. portrait 9:16}}: a full-body photo of {{TOKOH, mis. a young Indonesian Sundanese woman, about 25 years old, round Southeast Asian face, low flat nose bridge, dark almond eyes, warm light-tan sawo matang skin}}, wearing {{BAJU LENGKAP, mis. a plain dusty-pink hijab, a cream long-sleeve blouse and dark brown loose trousers, white sneakers}}, standing straight facing the camera against a plain light grey studio wall, soft even daylight, real skin with visible pores, ordinary phone photo look. Name this character {{NAMA TOKOH}}.
```

Wajah dekat untuk acuan wajah (kalau resep minta `acuan/wajah.png`), di obrolan yang sama:
```
Now create one image with Nano Banana Pro, square 1:1: a close-up head-and-shoulders photo of the exact same {{NAMA TOKOH}} from the previous image, same face, same {{PENUTUP KEPALA/RAMBUT}}, looking straight at the camera with a relaxed face, plain light grey background, soft even daylight, real skin with visible pores.
```

## 2. Plat lokasi (tempat kosong)

```
Now create one separate image with Nano Banana Pro, {{RASIO}}: an ordinary phone photo of an empty {{TEMPAT, mis. small village warung in West Java in the morning}}, {{ISI TEMPAT SATU PER SATU, mis. a wooden bench in front of a wooden counter, glass jars of crackers and hanging coffee sachets, a corrugated roof edge at the top, plain concrete floor}}, {{CAHAYA, mis. soft morning daylight}}, natural colours, plain unmarked walls. The place is empty and quiet.
```
Untuk resep yang memakai satu plat per shot, buat tiap plat dengan prompt ini, satu per satu, di proyek yang sama.

## 3. Tokoh di dalam plat (still patokan / keyframe)

```
Now create one image with Nano Banana Pro, {{RASIO}}, using the two images you just made as references: the exact same {{NAMA TOKOH}} (same face, same {{BAJU LENGKAP}}) {{POSE DAN AKSI, mis. sitting on the wooden bench, holding a glass of iced tea, looking slightly to the left with a small smile}} in the exact same place. Keep the place exactly as in its image: same {{BENDA-BENDA PATOKAN}}, same camera angle. Ordinary phone photo, real skin with visible pores.
```
Kalau di obrolan sudah ada lebih dari dua gambar, sebut gambar mana yang dipakai: "using the full-body image of {{NAMA
TOKOH}} and the image of the empty {{TEMPAT}} as references".

## 4. Sudut lain dari tempat yang sama (belum diuji satu per satu)

```
Now create one image with Nano Banana Pro, {{RASIO}}, using the image of the empty {{TEMPAT}} as reference: the exact same place seen from {{SUDUT BARU, mis. the left side, closer to the counter}}, with the same {{BENDA-BENDA PATOKAN}}, the same light and colours. The place is empty and quiet, plain unmarked walls.
```

## 5. Sunting satu hal (belum diuji satu per satu)

Buka gambar yang mau disunting (klik), lalu ketik di kotak "What do you want to change?":
```
Change only {{SATU HAL, mis. her blouse to a light blue long-sleeve blouse}}. Keep her face, pose, the place, the light and the camera angle exactly the same.
```
Ingat: model menggambar ulang seluruh gambar tiap suntingan. Untuk frame awal–akhir yang latarnya harus identik piksel,
ikuti jebakan pertama di `SKILL.md`.

---

## Periksa tiap gambar sebelum dipakai render

- Wajah dan baju sama dengan lembar tokoh; jari lima; tidak ada orang atau benda tambahan.
- Tidak ada tulisan, logo, atau papan nama yang muncul sendiri (sering terjadi kalau tempat diberi nama).
- Benda dekat lensa (tiang, kusen) yang memotong jalur gerak tokoh: ganti platnya (lihat bab plat di resep).
