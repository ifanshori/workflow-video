#!/bin/bash
# tunel.sh: terowongan SSH ke ComfyUI di pod (localhost:PORT -> pod:18188), di latar.
#   bash alat/tunel.sh start | stop | status
# multi-pod: POD_SLOT=k -> port 8188+k, ssh alias POD_HOST (bawaan pod)
cd "$(dirname "$0")/.." || exit 1; mkdir -p state
PORT=$((8188 + ${POD_SLOT:-0})); HOSTN=${POD_HOST:-pod}; SIG="ExitOnForwardFailure=yes -L $PORT:localhost:18188 $HOSTN"
case "$1" in
  start) pkill -f "$SIG" 2>/dev/null
         setsid nohup ssh -N -o ServerAliveInterval=30 -o $SIG > state/tunel${POD_SLOT:+-$POD_SLOT}.log 2>&1 < /dev/null &
         sleep 3; curl -s -m 5 localhost:$PORT/queue | head -c 120; echo ;;
  stop)  pkill -f "$SIG"; echo stop ;;
  *)     curl -s -m 5 localhost:$PORT/queue | head -c 120 || echo "terowongan mati"; echo ;;
esac
