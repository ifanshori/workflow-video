# P0: pod cepat (DRAF / planning notes, Bahasa Indonesia)

> Planning note. docker/provision-nodes.sh and Dockerfile.draft mentioned below were drafts and are not shipped; docker/Dockerfile is the current version
> (it needs the private .pack/, so build and push it only to a PRIVATE registry).

Masalah: tiap sesi sekarang menyewa pod kosong, memasang ComfyUI + node (pip, git) dan mengunduh ~34,7 GB model (UGC; terukur dari HuggingFace), lalu menghapus pod.
Waktu setup ~20-40 menit (resep; perkiraan) ditagih GPU. Tujuan: setup < 5-8 menit, hasil dapat diulang (pin), biaya penyimpanan sekecil mungkin.

## Fakta yang sudah dicek
- Volume vast.ai = LOKAL: terikat pada satu mesin fisik, hanya bisa dipasang ke instance di mesin yang sama, ukuran tidak bisa diubah (docs.vast.ai/documentation/instances/storage/volumes).
  Artinya pod berikutnya harus kebetulan di mesin itu; ini tidak cocok dengan strategi "cari penawaran termurah / interruptible" dan mengikat kita pada satu host.
- Biaya disk vast.ai: ditagih terus selama instance ADA (walau berhenti), per GB-bulan, beda per host. Dari penawaran 5090 hari ini: 0,10 - 0,53 USD/GB-bln (umumnya 0,13 - 0,20).
- Bandwidth vast.ai ditagih per GB UNDUH di semua kasus (juga kalau sumbernya bukan HuggingFace): host murah 0,0013 - 0,0065 USD/GB, ada yang 0,03 - 0,05. 35 GB = 0,05 - 0,23 (murah) atau 1,0 - 1,8 (mahal).
  Jadi pindah model ke bucket sendiri TIDAK mengurangi biaya bandwidth vast; hanya kecepatan/keandalan.

## Opsi (biaya = perkiraan, hitung ulang sebelum memutuskan)
| opsi | isi | penyimpanan | setup pod | catatan |
|---|---|---|---|---|
| A. Status quo + pin (SUDAH dikerjakan di pasang-pod.sh) | install tiap sesi | 0 | 20-40 mnt | reproducible tapi lambat |
| B. Image Docker "node + deps" (tanpa model), model diunduh dari HF saat boot | image ~6-10 GB di Docker Hub/GHCR (publik gratis; privat: 1 repo gratis di Docker Hub) | 0 USD | ~3-6 mnt unduh model (36 GB di 1-2 Gbps = 2,5-5 mnt) + ~1-2 mnt tarik image | REKOMENDASI. Node/pip di-pin di dalam image; tidak ada bobot model di image (tidak ada soal redistribusi lisensi H3) |
| C. B + bucket model (Cloudflare R2 / Backblaze B2) | model 36 GB di bucket sendiri | R2 ~0,015 USD/GB-bln = ~0,55/bln; B2 ~0,006/GB-bln = ~0,22/bln (tarif publik dari ingatan, cek lagi) | sama seperti B | untung: tidak tergantung HF / revisi hilang / host dengan peering buruk ke HF. Bandwidth vast tetap ditagih |
| D. Model di DALAM image Docker (45-50 GB) | semua | registry privat mungkin berbayar | tarik image 45 GB (sama seperti unduh) | tidak lebih cepat dari B, dan menyebar bobot berlisensi H3: tidak disarankan |
| E. Volume lokal vast (100 GB) | model + node di /data | 0,13-0,53 USD/GB-bln = 13-53 USD/bln | ~1-2 mnt | hanya jika sering memakai SATU host yang sama; terkunci. Impas: hemat ~15 mnt GPU x ~0,4 USD/jam = ~0,10 per sesi, butuh >130-500 sesi/bulan untuk menutup biaya volume |
| F. Instance dibiarkan hidup/berhenti (disk persisten) | semua | disk 150 GB x 0,13-0,2 = ~20-30 USD/bln, plus risiko lupa dihapus | ~0 | TIDAK disarankan: biaya tetap, bertentangan dengan aturan "hapus pod" |

Kesimpulan: pakai B (lalu C kalau HF sering lambat/bermasalah). Volume/instance persisten baru masuk akal bila produksi >100 sesi/bulan di satu host.

## Rencana B (belum dibangun)
1. docker/Dockerfile.draft: FROM vastai/comfy:v0.46.0-cuda-13.2-py312; salin config/pins.json; docker/provision-nodes.sh meng-clone node pada commit pin + pip, lalu pip freeze. Image dibangun di mesin ber-Docker atau CI (GitHub Actions) lalu didorong ke registry. Tanpa model.
2. Skrip boot pod (vast onstart) = pasang-pod.sh versi ringan: hanya aria2c unduhan model ke /workspace/ComfyUI/models + cek ukuran (sudah ada) + restart comfyui. Hasil yang diharapkan <= 6 mnt.
3. vast.py sewa: pakai env POD_IMAGE=<image kita> (sudah didukung); template ComfyUI resmi jadi fallback.
4. Uji sekali: sewa 5090 interruptible, boot, render 1 shot, hapus (~0,2-0,4 USD), bandingkan waktu dengan jalur A. Baru jadikan default.
5. Opsional C: unggah 36 GB model ke R2/B2 (butuh akun dan kunci dari pemilik; belum diminta), pasang-pod unduh dari sana dengan aria2c, fallback HF.

## Butuh keputusan/aksi berbayar nanti
- Membangun/mendorong image: akun Docker Hub/GHCR (gratis untuk publik) dan Docker/CI. Tidak dikerjakan sekarang.
- Bucket (opsi C): ~0,2-0,6 USD/bln. Belum dibuat.
- Uji boot pod: ~0,2-0,5 USD (sewa singkat, perlu izin).
