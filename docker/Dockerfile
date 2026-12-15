# !!! LICENSE WARNING: this image bakes in the patched pasang-pod.sh files of the paid, non-redistributable recipe pack (.pack/, see
# !!! docs/PACK-OVERLAY.md). Build it only for YOUR OWN use and push it ONLY to a PRIVATE registry. Never publish it or make it public.
# !!! Run  bash scripts/prepare-pack.sh  first, then from the repo root:  docker build -f docker/Dockerfile -t <private-registry>/affiliate-comfy:ugc .
# Image pod cepat: ComfyUI v0.46 (template resmi vast) + SEMUA node UGC pada commit pin + pip, tanpa model.
# Model diunduh saat boot oleh docker/onstart.sh (aria2c paralel, revisi HF pin, cek ukuran/header).
# Node joget TIDAK di dalam image: pin joget (Molmo2 839bf51, VHS 4d907be) menimpa pin UGC, jadi tetap dipasang sebagai
# add-on (+-1 menit) SESUDAH render UGC selesai, sama seperti urutan yang sudah terbukti.
#   docker build -f docker/Dockerfile -t <private-registry>/affiliate-comfy:ugc .
FROM vastai/comfy:v0.46.0-cuda-13.2-py312
USER root
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update -qq && apt-get install -y -qq aria2 git ffmpeg && rm -rf /var/lib/apt/lists/*
COPY .pack/ugc/alat/pasang-pod.sh /opt/affiliate/pasang-ugc.sh
COPY .pack/joget/alat/pasang-pod.sh /opt/affiliate/pasang-joget.sh
COPY docker/onstart.sh /opt/affiliate/onstart.sh
COPY config/pins.json /opt/affiliate/pins.json
# MODELS=0: lewati unduhan model; BUILD=1: jangan restart supervisor (tidak ada di docker build).
RUN MODELS=0 BUILD=1 COMFY=/workspace/ComfyUI PY=/venv/main/bin/python bash /opt/affiliate/pasang-ugc.sh 2>&1 | tee /opt/affiliate/build.log \
 && grep -q "^PASANG-SELESAI$" /opt/affiliate/build.log \
 && /venv/main/bin/python -m pip freeze > /opt/affiliate/pip-freeze.txt
LABEL org.opencontainers.image.description="ComfyUI v0.46 + pinned MiniMax H3 pi-H3 UGC nodes (no models)"
