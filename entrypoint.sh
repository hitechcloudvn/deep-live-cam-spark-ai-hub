#!/bin/bash
# Entrypoint for Deep-Live-Cam Spark AI Hub container
# Điểm khởi chạy (entrypoint) cho container Deep-Live-Cam Spark AI Hub
set -e

# Add cuDNN and cuBLAS pip packages to library path
# Thêm các gói pip cuDNN và cuBLAS vào đường dẫn thư viện
SITE_PACKAGES="/app/venv/lib/python3.12/site-packages"
export LD_LIBRARY_PATH="${SITE_PACKAGES}/nvidia/cudnn/lib:${SITE_PACKAGES}/nvidia/cublas/lib:${LD_LIBRARY_PATH:-}"

echo "[deep-live-cam] Starting Deep-Live-Cam Web UI... / Đang khởi chạy giao diện Web..."
exec python app.py "$@"
