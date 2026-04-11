#!/bin/bash
set -e

# Add cuDNN and cuBLAS pip packages to library path
SITE_PACKAGES="/app/venv/lib/python3.12/site-packages"
export LD_LIBRARY_PATH="${SITE_PACKAGES}/nvidia/cudnn/lib:${SITE_PACKAGES}/nvidia/cublas/lib:${LD_LIBRARY_PATH:-}"

echo "[deep-live-cam] Starting Deep-Live-Cam Web UI..."
exec python app.py "$@"
