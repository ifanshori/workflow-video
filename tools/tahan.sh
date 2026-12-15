#!/bin/bash
# tahan.sh <menit>|lepas : hold the pod for a limited time (max 30 min). The watchdog ignores and deletes the hold after it expires.
cd "$(dirname "$0")/.."
case "${1:-}" in
  lepas|"") rm -f jaga.tahan; echo "hold dilepas";;
  *) m=$1; [ "$m" -gt 30 ] && m=30; echo $(( $(date +%s) + m*60 )) > jaga.tahan; echo "pod ditahan $m menit (sampai $(date -d @$(cat jaga.tahan) +%T))";;
esac
