# Panduan setup di agent lain / Linux box baru (Bahasa Indonesia)

Tujuan: dari box kosong sampai pipeline siap jalan dalam ~10-15 menit (tanpa biaya sampai langkah 9).
Repo ini **PRIVAT** dan sudah berisi paket OpikPun + private overlay di folder `private/`, jadi setup bisa end-to-end.
Repo **tidak** berisi kunci API maupun foto produk. **Jangan pernah** ubah repo ini jadi public atau fork ke publik (lisensi paket = pemakaian pribadi).

## Yang perlu disiapkan dulu
1. Akun vast.ai dengan saldo (mulai ~US$10) + **API key**.
2. Akun ElevenLabs + **API key**.
3. **GitHub token** (classic, scope `repo`, read cukup) sebagai env secret `GITHUB_TOKEN`, karena repo privat.
4. (Sudah ada di repo: paket OpikPun + overlay di `private/`.)
5. Foto produk bersih (produk saja, latar polos) untuk produk yang mau dipromosikan.

## Langkah-langkah
**1. Clone**
~~~bash
# repo privat: token lewat credential helper sekali pakai (token tidak tersimpan di .git/config)
git -c credential.helper='!f(){ echo username=x-access-token; echo "password=$GITHUB_TOKEN"; }; f' clone https://github.com/ifanshori/workflow-video.git
cd workflow-video
~~~
**2. Install dependensi** (idempotent, aman diulang; butuh root/sudo untuk apt)
~~~bash
bash scripts/bootstrap.sh            # ffmpeg+libass, aria2, rsync, patch, venv .venv, vastai CLI
# opsional: bash scripts/bootstrap.sh --with-qa   (torch CPU untuk QA cadangan di box; QA normal jalan di GPU pod)
~~~
**3. Simpan kunci sebagai env secret** (di menu secrets/vault agent-mu). **Jangan** menulisnya ke berkas, repo, atau chat, dan jangan `echo`.
Nama variabel: `VAST_API_KEY` dan `ELEVENLABS_API_KEY` (lihat `.env.example` hanya untuk nama).

**4. SSH key + daftarkan ke vast.ai**
~~~bash
[ -f ~/.ssh/id_ed25519 ] || ssh-keygen -t ed25519 -N '' -f ~/.ssh/id_ed25519
# setelah langkah 5 (butuh .pack/):  python3 .pack/ugc/alat/vast.py kunci-ssh     # sekali saja, gratis
~~~
**5. Pasang paket pribadimu (PACK_DIR) + overlay**
~~~bash
# otomatis pakai private/Paket-Komplit-OpikPun-AI-v2.6.4.zip + private/affiliate-private-overlay.tgz
# (PACK_DIR / PACK_OVERLAY hanya perlu di-set kalau mau pakai salinan lain)
bash scripts/prepare-pack.sh
python3 .pack/ugc/alat/vast.py kunci-ssh
~~~
Hasilnya folder `.pack/` (di-gitignore):
- `.pack/ugc/` dan `.pack/joget/`: dipakai pipeline batch otomatis (`bin/batch.sh`).
- `.pack/cepat-pi-h3/{1-komika,2-drama,3-dracin,4-joget,5-lipsync,6-ugc,7-sejarah}/` dan `.pack/kualitas-prism/{...7 resep yang sama...}/`: semua resep kedua mesin, salinan asli paket + alat/templat tertanamnya, sebagai resep/panduan (tidak tersambung ke batch otomatis).
- `.pack/skills/`, `.pack/BACA-DULU.txt`, `.pack/NOTICE.txt`.

Versi paket yang bisa dibaca langsung ada di `private/pack/`. Tanpa overlay, skrip pack belum ter-patch dan `bin/doctor.sh` akan GAGAL: lihat spesifikasi di `docs/PACK-OVERLAY.md`.
Foto produk: taruh di `products/<slug>/photos/product-clean.png` dan sesuaikan `products/<slug>/product.json` (nama, harga, fitur, deskripsi subjek).

**6. Cek lingkungan (gratis)**
~~~bash
bin/doctor.sh              # offline: pack, env (hanya "set"/"missing"), ssh key, tools
bin/doctor.sh --online     # opsional: saldo vast.ai + kuota ElevenLabs (baca saja, gratis)
~~~
**7. Dry run (gratis, tidak menyewa GPU, tidak memanggil ElevenLabs)**
~~~bash
bin/batch.sh batch/example.yaml --pods 1 --dry
~~~
Menampilkan rencana video, antrean render dan pembagian ke pod. Peringatan "images missing" wajar kalau library belum ada.

**8. Run kecil berbayar** (disarankan 1 video, 1 pod, batas biaya kecil). Salin `batch/example.yaml`, kecilkan daftar `ugc:` jadi 1 video, set `cost_cap_usd: 1.5`:
~~~bash
bin/batch.sh batch/kecil.yaml --pods 1        # BERBAYAR: sewa GPU + TTS/STT ElevenLabs
~~~
Pantau `batch/<nama>/batch.log`. Final ada di `batch/<nama>/final/`. Cek manual 10-20 detik per video sebelum upload.

**9. Naik skala:** `ugc_auto: N` / `joget_auto: N` di manifest (contoh `batch/mass.yaml`) dan `--pods 4` (lalu 8, 12). Pantau saldo vast.ai dan kuota ElevenLabs.
Tambahkan label AI dan atribusi di caption/pengaturan platform secara manual: video **tidak** diberi watermark/label.

## Prompt siap tempel untuk agent lain (Grok Bot, dll.)
~~~text
Tolong setup pipeline video affiliate dari repo https://github.com/ifanshori/workflow-video (PRIVAT, clone pakai env secret GITHUB_TOKEN) di box ini. Ikuti docs/SETUP-AGENT.md persis.
Aturan keras:
- JANGAN pernah menampilkan, menulis ke berkas/log/repo, atau menanyakan isi VAST_API_KEY, ELEVENLABS_API_KEY dan GITHUB_TOKEN. Pakai hanya lewat env secret.
- JANGAN sewa GPU vast.ai, JANGAN panggil ElevenLabs, JANGAN buat video sebelum aku bilang "oke jalan" untuk langkah itu (langkah 8 ke atas berbayar).
- JANGAN push apa pun ke GitHub dan jangan menyalin isi private/ ke tempat publik, jangan ubah repo jadi public.
Kerjakan langkah 1-7: clone, bash scripts/bootstrap.sh, buat SSH key kalau belum ada, minta aku menyimpan VAST_API_KEY, ELEVENLABS_API_KEY dan GITHUB_TOKEN sebagai env secret
(kamu cuma cek bin/doctor.sh bahwa ketiganya "set"), bash scripts/prepare-pack.sh, python3 .pack/ugc/alat/vast.py kunci-ssh, bin/doctor.sh, lalu bin/batch.sh batch/example.yaml --pods 1 --dry.
Laporkan hasil doctor + dry run (tanpa nilai secret), dan tanya aku sebelum langkah berbayar.
~~~

## Troubleshooting
| gejala | penyebab / solusi |
|---|---|
| `RECIPE PACK NOT READY` | `.pack/` belum ada atau skrip belum ter-patch: ulangi langkah 5 (butuh `PACK_DIR` + overlay) |
| `PROMPT TEMPLATE MISSING` | template privat belum ada: overlay, atau `lib/prompts/README.md` |
| `GAMBAR BELUM ADA` (run sungguhan) | library karakter/lokasi atau foto produk belum ada: `docs/LIBRARY.md` |
| `doctor: ffmpeg without libass` | `sudo apt install ffmpeg` (build distro punya libass); bukan ffmpeg statis tanpa libass |
| `SSH ke pod gagal 3 menit` | jalankan `vast.py kunci-ssh` lagi; hapus pod lalu sewa ulang (host bermasalah) |
| `KREDIT KURANG` | isi saldo vast.ai, atau turunkan `cost_cap_usd` / `--max-horas` |
| `Tidak ada 5090 ... sekarang` | coba lagi nanti, naikkan `max_price` di manifest, atau `--min-mbps 700` di vast.py `cari` |
| render sangat lambat | host lambat (bisa 4x): hapus shard dan sewa ulang |
| terowongan putus | batch.py membukanya lagi otomatis; manual: `bash .pack/ugc/alat/tunel.sh start` |
| TTS ElevenLabs gagal / kuota | cek `bin/doctor.sh --online`; take yang sudah ada tidak diulang |
| run terputus | jalankan perintah yang sama lagi: state di `batch/<nama>/state*.json` dilanjutkan |

## Keamanan biaya (WAJIB dibaca)
- Semua pod diberi batas keras jam (`cost_cap_usd` / harga per jam) dan watchdog yang menghapus pod idle 15 menit. Tetap cek manual setelah sesi.
- **Hapus semua pod darurat:**
~~~bash
bin/batch.sh batch/<manifest>.yaml --pods <N> --tahap teardown      # hapus pod tiap shard + hentikan watchdog/terowongan
python3 .pack/ugc/alat/vast.py daftar                                # harus kosong
python3 .pack/ugc/alat/vast.py hapus <id_pod> --ya                   # hapus satu pod manual
~~~
- Selalu tutup sesi dengan `vast.py daftar` = kosong. Pod yang "stopped" tetap menagih disk.
- Jangan commit apa pun dari `.pack/`, `batch/`, `state/`, atau file `.env` (sudah di `.gitignore`).
