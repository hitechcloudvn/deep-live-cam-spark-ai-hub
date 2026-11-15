# Deep-Live-Cam Spark AI Hub — container image for NVIDIA DGX Spark (arm64)
# Ảnh container cho NVIDIA DGX Spark (arm64)
FROM nvcr.io/nvidia/cuda:13.0.1-devel-ubuntu24.04

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# System dependencies (ffmpeg for video processing)
# Phụ thuộc hệ thống (ffmpeg để xử lý video)
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-venv python3-dev \
    git wget curl \
    ffmpeg \
    libgl1 libglib2.0-0 libsm6 libxext6 libxrender1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Create venv / Tạo môi trường ảo
RUN python3 -m venv /app/venv
ENV PATH="/app/venv/bin:$PATH"
RUN pip install --no-cache-dir --upgrade pip

# Clone Deep-Live-Cam / Clone mã nguồn Deep-Live-Cam
ARG DLC_REPO=https://github.com/hacksider/Deep-Live-Cam.git
ARG DLC_REF=main
RUN git clone "$DLC_REPO" /app/deep-live-cam && \
    cd /app/deep-live-cam && git checkout "$DLC_REF"

WORKDIR /app/deep-live-cam

# Install requirements (excluding onnxruntime lines — we install our own build)
# Cài đặt requirements (loại dòng onnxruntime — ta tự cài bản riêng)
RUN sed -i '/onnxruntime/d' requirements.txt && \
    sed -i '/tensorflow/d' requirements.txt && \
    sed -i '/pygrabber/d' requirements.txt && \
    sed -i '/cv2_enumerate_cameras/d' requirements.txt && \
    sed -i '/customtkinter/d' requirements.txt && \
    sed -i '/^tk==/d' requirements.txt && \
    pip install --no-cache-dir -r requirements.txt

# Install pre-built onnxruntime-gpu for aarch64 + CUDA 13
# Cài onnxruntime-gpu dựng sẵn cho aarch64 + CUDA 13
RUN pip install --no-cache-dir \
    "https://github.com/Ligator/onnxruntime-gpu-spark/releases/download/v1.24.1/onnxruntime_gpu-1.24.1-cp312-cp312-linux_aarch64.whl"

# Install cuDNN and cuBLAS pip packages (onnxruntime needs them at runtime)
# Cài gói pip cuDNN và cuBLAS (onnxruntime cần khi chạy)
RUN pip install --no-cache-dir nvidia-cudnn-cu12 nvidia-cublas-cu12

# Install Gradio for the web UI (quote the spec — otherwise the shell treats ">" as a redirect)
# Cài Gradio cho giao diện web (phải đặt trong nháy — nếu không shell hiểu ">" là toán tử redirect)
RUN pip install --no-cache-dir "gradio>=5.0.0"

# Pre-download models (~300MB) / Tải sẵn các model (~300MB)
RUN mkdir -p /app/deep-live-cam/models && \
    wget -q -O /app/deep-live-cam/models/GFPGANv1.4.onnx \
      "https://huggingface.co/hacksider/deep-live-cam/resolve/main/GFPGANv1.4.onnx" && \
    wget -q -O /app/deep-live-cam/models/inswapper_128_fp16.onnx \
      "https://huggingface.co/hacksider/deep-live-cam/resolve/main/inswapper_128_fp16.onnx"

# Copy our Gradio web UI / Sao chép giao diện Web Gradio của dự án
COPY app.py /app/deep-live-cam/app.py
COPY entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

EXPOSE 7860

ENTRYPOINT ["/app/entrypoint.sh"]
