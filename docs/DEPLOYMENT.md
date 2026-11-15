# Deployment Guide / Hướng dẫn triển khai

**[English](#english)** | **[Tiếng Việt](#tiếng-việt)**

---

<a id="english"></a>
## English

### Requirements / Yêu cầu

- NVIDIA DGX Spark (or any arm64 machine with NVIDIA GPU + CUDA 13)
- Docker with the NVIDIA Container Toolkit (`--gpus` support)
- ~5 GB free disk space (image + models)

### 1. Pull the image / Kéo ảnh

```bash
docker pull ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

### 2. Run / Chạy

```bash
docker run --gpus all \
  -p 7860:7860 \
  --name deep-live-cam \
  ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

Startup takes ~30–60 s on first boot: the pipeline initializes CUDA and loads the `inswapper_128_fp16` + `GFPGANv1.4` models.

### 3. Use / Sử dụng

Open <http://<host>:7860>:

1. Upload a source face image (frontal, well lit).
2. Pick a tab:
   - **Image / Ảnh** — swap faces in a photo.
   - **Video / Video** — swap faces in a video (audio preserved).
   - **Webcam / Webcam** — live face swap from the browser webcam.
3. Toggle options as needed:
   - **Swap All Faces / Tráo tất cả khuôn mặt**
   - **Face Enhancer (GFPGAN) / Tăng cường khuôn mặt**
   - **Mouth Mask / Che vùng miệng**

### Environment variables / Biến môi trường

| Variable / Biến | Default / Mặc định | Description / Mô tả |
|---|---|---|
| `PORT` | `7860` | HTTP port of the web UI / Cổng HTTP của giao diện web |

Example / Ví dụ:

```bash
docker run --gpus all -p 8080:8080 -e PORT=8080 \
  ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

### Troubleshooting / Xử lý sự cố

| Symptom / Triệu chứng | Cause & fix / Nguyên nhân & cách sửa |
|---|---|
| Container exits immediately / Container thoát ngay | Check GPU visibility: `docker run --rm --gpus all nvidia/cuda:13.0.1-base-ubuntu24.04 nvidia-smi` |
| Slow first inference / Suy luận lần đầu chậm | Normal — CUDA kernel + model warm-up (~30–60 s) / Bình thường — CUDA kernel + nạp model (~30–60 s) |
| `No face detected` / Không phát hiện khuôn mặt | Use a clearer, frontal face photo / Dùng ảnh mặt chính diện, rõ nét |
| Port already in use / Cổng đã bị chiếm | Map another port: `-p 8080:7860` / Đổi cổng khác: `-p 8080:7860` |

### Build from source (CI/CD) / Build từ mã nguồn (CI/CD)

No local build is required. Push to `main` and GitHub Actions builds and publishes the image:

```bash
git push origin main
```

See [../.github/workflows/publish.yml](../.github/workflows/publish.yml).

Không cần build local. Đẩy lên `main` và GitHub Actions sẽ build, phát hành ảnh.

---

<a id="tiếng-việt"></a>
## Tiếng Việt

### Yêu cầu

- NVIDIA DGX Spark (hoặc bất kỳ máy arm64 nào có GPU NVIDIA + CUDA 13)
- Docker với NVIDIA Container Toolkit (hỗ trợ `--gpus`)
- ~5 GB ổ đĩa trống (ảnh + model)

### 1. Kéo ảnh

```bash
docker pull ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

### 2. Chạy

```bash
docker run --gpus all \
  -p 7860:7860 \
  --name deep-live-cam \
  ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

Khởi động mất ~30–60 giây ở lần đầu: pipeline khởi tạo CUDA và nạp model `inswapper_128_fp16` + `GFPGANv1.4`.

### 3. Sử dụng

Mở <http://<máy-chủ>:7860>:

1. Tải lên ảnh khuôn mặt nguồn (chính diện, đủ sáng).
2. Chọn tab:
   - **Image / Ảnh** — tráo khuôn mặt trong ảnh.
   - **Video / Video** — tráo khuôn mặt trong video (giữ âm thanh).
   - **Webcam / Webcam** — tráo khuôn mặt trực tiếp từ webcam trình duyệt.
3. Bật các tuỳ chọn khi cần:
   - **Tráo tất cả khuôn mặt**
   - **Tăng cường khuôn mặt (GFPGAN)**
   - **Che vùng miệng**

### Biến môi trường

| Biến | Mặc định | Mô tả |
|---|---|---|
| `PORT` | `7860` | Cổng HTTP của giao diện web |

Ví dụ:

```bash
docker run --gpus all -p 8080:8080 -e PORT=8080 \
  ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

### Xử lý sự cố

| Triệu chứng | Nguyên nhân & cách sửa |
|---|---|
| Container thoát ngay | Kiểm tra GPU: `docker run --rm --gpus all nvidia/cuda:13.0.1-base-ubuntu24.04 nvidia-smi` |
| Suy luận lần đầu chậm | Bình thường — CUDA kernel + nạp model (~30–60 giây) |
| `No face detected` / Không phát hiện khuôn mặt | Dùng ảnh mặt chính diện, rõ nét hơn |
| Cổng đã bị chiếm | Đổi cổng khác: `-p 8080:7860` |

### Build từ mã nguồn (CI/CD)

Không cần build local. Đẩy lên `main`, GitHub Actions sẽ build và phát hành ảnh:

```bash
git push origin main
```

Xem [../.github/workflows/publish.yml](../.github/workflows/publish.yml).
