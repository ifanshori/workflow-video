#!/bin/bash
# onstart.sh: dijalankan vast saat pod (image affiliate-comfy) menyala. Node sudah ada di image, jadi pasang-ugc.sh
# hanya mengunduh model paralel + cek ukuran (klon dilewati karena HEAD sudah sama dengan pin; pip = no-op) lalu restart ComfyUI.
# Tulis PASANG-SELESAI di /root/pasang-ugc.log seperti pasang biasa, jadi bin/batch.py menunggu baris yang sama.
setsid nohup bash /opt/affiliate/pasang-ugc.sh > /root/pasang-ugc.log 2>&1 < /dev/null &
