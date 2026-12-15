# Perbandingan GPU vast.ai: biaya per video (bukan $/jam)

> Snapshot pasar 15 Des 2026 + perkiraan; harga berubah tiap menit. Kecepatan selain RTX 5090 = PERKIRAAN, belum diukur.

Data: query read-only ke API vast.ai, 15 Des 2026 ~17:10 WIB (harga pasar bergerak tiap menit). Filter: 1 GPU, verified, RAM >= 40 GB, disk >= 120 GB,
keandalan >= 0.97, internet >= 500 Mbps, CUDA >= 12.8, bukan Tiongkok. RTX 4090 dan di bawahnya dikeluarkan (keputusan pemilik).

## Yang terukur vs perkiraan
- TERUKUR (resep, RTX 5090 32 GB): 30,3 dtk GPU per shot UGC (158 frame, 608x1056, 4 acuan); RIFE 60 fps ~1 mnt per video; joget 243 dtk per warna.
- PERKIRAAN (saya, dari spek): kecepatan relatif GPU lain. Dasarnya: model int8 (UNET 21 GB), render terikat komputasi. RTX PRO 6000 Blackwell = chip GB202 yang sama dengan 5090
  (SM sekitar 10% lebih banyak): ~1,1x. H100/H200 (Hopper, int8 dense lebih tinggi + bandwidth 3,35-4,8 TB/s): ~1,5-1,9x. B200/B300: ~3,5-3,8x. Belum ada yang diukur; kernel "int8_convrot"
  dan SageAttention bisa berperilaku lain di Hopper/Blackwell-datacenter. Ukur dulu sebelum dipercaya (1 shot yang sama, ~$0,05 per GPU).
- Model per video di 5090: 4 shot x 30 dtk + RIFE 60 dtk + overhead = ~240 dtk GPU. Sesi: setup 20 mnt (perkiraan) + ekor penjaga 15 mnt + lote video; unduh 36 GB (terukur dari HuggingFace; resep bilang 56).

## Tabel (penawaran termurah-per-video tiap GPU; $/video untuk lote 1 / 10 / 50 video per sesi)
| GPU | jenis | $/jam | VRAM | keandalan | lokasi | $/GB unduh | N=1 | N=10 | N=50 |
|---|---|---|---|---|---|---|---|---|---|
| RTX 5090 | interruptible | 0,147 | 32 | 0,984 | Alberta CA | 0,0039 | 0,23 | 0,032 | 0,014 |
| RTX 5090 | on-demand | 0,377 | 32 | 0,977 | Jepang | 0,0026 | 0,34 | 0,056 | 0,031 |
| RTX PRO 6000 WS | interruptible | 0,401 | 96 | 0,995 | British Columbia | 0,0052 | 0,44 | 0,066 | 0,033 |
| RTX PRO 6000 S | interruptible | 0,469 | 96 | 0,996 | Jepang | 0,0013 | 0,35 | 0,060 | 0,035 |
| RTX PRO 6000 Max-Q | interruptible | 0,220 | 96 | 0,996 | New York | 0,0260 | 1,06 | 0,119 | 0,036 |
| H200 NVL | interruptible | 1,112 | 140 | 0,983 | Nebraska | 0,0026 | 0,78 | 0,115 | 0,056 |
| H100 SXM | interruptible | 1,736 | 80 | 0,997 | Jerman | 0,0026 | 1,17 | 0,175 | 0,086 |
| H100 SXM | on-demand | 2,369 | 80 | 0,997 | Jerman | 0,0026 | 1,56 | 0,235 | 0,117 |
| RTX PRO 6000 S | on-demand | 1,469 | 96 | 0,995 | Jepang | 0,0013 | 0,99 | 0,179 | 0,107 |
| H200 | on-demand | 4,963 | 141 | 0,980 | Rumania | 0,0026 | 3,16 | 0,473 | 0,234 |
| B200 | interruptible | 5,940 | 179 | 0,996 | Oregon | 0,0024 | 3,66 | 0,468 | 0,184 |
| B200 | on-demand | 7,502 | 179 | 0,996 | Oregon | 0,0024 | 4,60 | 0,589 | 0,232 |
| B300 | on-demand | 9,753 | 269 | 0,994 | Washington | 0,0044 | 6,01 | 0,755 | 0,288 |
(urut kasar dari termurah per video di N=50; tabel penuh dibuat lewat python3 ugc/alat/vast.py cari --gpu auto [--bid].)

## Kesimpulan
1. Biaya per video hanya sen: yang menentukan bukan harga GPU, tapi (a) berapa video per sesi (lote), (b) waktu setup+unduh yang ikut ditagih, (c) ekor menganggur.
   Di semua kelas GPU, N=1 jauh lebih mahal daripada N=50: BATCH adalah penghemat nomor satu.
2. RTX 5090 (interruptible) termurah per video di semua lote: ~$0,014-0,03/video di N=50. GPU lebih besar menang kecepatan tapi harga/jam naik lebih cepat dari kecepatan
   (H100 ~1,8x lebih cepat (perkiraan) tapi ~6-11x lebih mahal per jam; B200 ~3,5x lebih cepat (perkiraan) tapi ~20-40x lebih mahal per jam). Titik impas: GPU harus lebih cepat sebanyak rasio harga.
3. Satu-satunya upgrade yang masuk akal = RTX PRO 6000 Blackwell (96 GB): biaya per video ~2x dari 5090 (masih ~3-4 sen), kecepatan setara, dan VRAM-nya membuka bobot yang
   tidak muat di 32 GB (lihat bawah). Pakai kalau A/B kualitas menunjukkan perbedaan. H100/H200/B200 tidak dibenarkan secara biaya kecuali terukur >3x lebih cepat.
4. Kecepatan bukan masalah: 4 shot ~2 menit GPU per video. "Tidak mengorbankan kecepatan" terpenuhi dengan 5090 (30 dtk/shot); waktu dinding dominan ada di QA/perbaikan, bukan GPU.

## Bisa lebih bagus di VRAM besar? (Comfy-Org/MiniMax-H3, ukuran berkas dari HuggingFace)
Dipakai resep: minimax_h3_ref2va_pruned_int8_convrot (21,0 GB). Tersedia juga:
- ref2va_pruned_bf16 40,2 GB (butuh >= 48 GB VRAM; di 5090 tidak muat)
- ref2va_int8_convrot 34,0 GB (tidak dipangkas, int8; >= 48 GB)
- ref2va_bf16 66,3 GB (tidak dipangkas, penuh; butuh 80-96 GB: PRO 6000 96 GB / H100 80 GB tipis / H200)
- ref2va_pruned_fp8_scaled 21,0 GB, pruned_w6a8 16,0 GB (lebih kecil/lebih rendah). README Comfy-Org: pakai int8_convrot kalau PyTorch cu130; fp8 hanya kalau int8 tidak bisa.
- Text encoder Molmo2-8B (resep) tetap; qwen3vl_32b bf16 (51 GB) ada tapi bukan yang dipakai resep.
PERINGATAN: adapter pi-H3 2-langkah dan LoRA realism diuji resep HANYA dengan UNET pruned int8. Apakah cocok dengan bobot bf16/penuh belum diketahui. Eksperimen kualitas
(~$0,3-0,6): sewa 1 PRO 6000, render 1 shot yang sama dengan pruned_int8 (baseline) vs pruned_bf16 vs ref2va_bf16, bandingkan lembar frame + bibir. Baru adopsi kalau jelas lebih baik.
VRAM besar juga memungkinkan 2 render paralel per GPU, tapi GPU sudah jenuh di satu render, jadi keuntungan throughput kecil (belum diukur).

## Rekomendasi default
vast.py cari --bid (RTX 5090) untuk produksi lote besar; --gpu "RTX 5090,RTX PRO 6000 S,RTX PRO 6000 WS" untuk uji kualitas bf16. Bawaan tidak pernah di bawah 5090.
