#!/bin/bash
# jaga.sh: jalankan penjaga pod di LATAR di box ini (tahan sesudah sesi shell ditutup).
#   bash alat/jaga.sh start <id_pod> [opsi jaga-pod.py, mis. --diam 15 --max-horas 3]
#   bash alat/jaga.sh status | stop | log | selftest
# Bawaan: hapus sesudah antrean kosong 15 menit; BATAS KERAS dibaca dari state/pod-<id>.json (vast.py sewa --max-horas).
# Kunci vast.ai dibaca dari variabel VAST_API_KEY (jangan ditulis ke berkas).
cd "$(dirname "$0")/.." || exit 1
mkdir -p state
# multi-pod: POD_SLOT=k -> own pid/log, tunnel port 8188+k, ssh alias POD_HOST
SL=${POD_SLOT:+-$POD_SLOT}; PIDF=state/jaga$SL.pid; LOGF=state/jaga-pod$SL.log
PORT=$((8188 + ${POD_SLOT:-0})); HOSTN=${POD_HOST:-pod}
cmd="$1"; [ -n "$cmd" ] || cmd=status; shift
case "$cmd" in
  start)
    pod=$1; shift
    [ -n "$pod" ] || { echo "pakai: jaga.sh start <id_pod>"; exit 2; }
    if [ -f $PIDF ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then echo "penjaga sudah jalan (pid $(cat $PIDF))"; exit 0; fi
    setsid nohup python3 -u alat/jaga-pod.py "$pod" --diam 15 --url http://127.0.0.1:$PORT --ssh $HOSTN "$@" > $LOGF 2>&1 < /dev/null &
    echo $! > $PIDF; sleep 2
    kill -0 "$(cat $PIDF)" 2>/dev/null && echo "penjaga jalan di latar (pid $(cat $PIDF)), log: $LOGF" || { echo "penjaga langsung mati:"; tail -n 5 $LOGF; exit 1; }
    ;;
  status)
    if [ -f $PIDF ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then echo "penjaga JALAN pid $(cat $PIDF)"; tail -n 3 $LOGF; else echo "penjaga TIDAK jalan"; fi
    python3 alat/vast.py daftar ;;
  stop)  [ -f $PIDF ] && kill "$(cat $PIDF)" 2>/dev/null; rm -f $PIDF; echo "penjaga dihentikan (pod TIDAK dihapus; cek: python3 alat/vast.py daftar)" ;;
  log)   tail -n 30 $LOGF ;;
  selftest) # uji mekanisme latar tanpa pod: proses tidur 6 detik, dicek hidup, lalu mati sendiri
    setsid nohup sleep 6 > /dev/null 2>&1 < /dev/null & echo $! > state/selftest.pid; sleep 1
    kill -0 "$(cat state/selftest.pid)" && echo "OK: proses latar hidup setelah shell lanjut (pid $(cat state/selftest.pid))" || echo "GAGAL" ;;
  *) echo "pakai: jaga.sh start <id_pod> | status | stop | log | selftest" ;;
esac
