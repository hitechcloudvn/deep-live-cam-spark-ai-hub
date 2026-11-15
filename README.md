# Deep-Live-Cam Spark AI Hub

[![Build & Release](https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub/actions/workflows/publish.yml/badge.svg)](https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub/actions/workflows/publish.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![GHCR](https://img.shields.io/badge/Container-ghcr.io%2Fhitechcloudvn-2496ed)](https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub/pkgs/container/deep-live-cam-spark-ai-hub)

> Real-time face swap on **NVIDIA DGX Spark** — Gradio Web UI + CUDA
> / Đổi khuôn mặt thời gian thực trên **NVIDIA DGX Spark** — Giao diện Web Gradio + CUDA

**[English](#english)** | **[Tiếng Việt](#tiếng-việt)**

---

<a id="english"></a>
## English

### Overview

**Deep-Live-Cam Spark AI Hub** packages [Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) (face swap by InsightFace + ONNX Runtime) into a GPU-accelerated container with a web UI built on Gradio, optimized for NVIDIA DGX Spark (arm64 + CUDA 13).

The image ships with a Gradio web app (`app.py`) that supports face swap on **images**, **videos**, and **live webcam** streams.

### Features

- Face swap on images (single face or all faces) with optional GFPGAN face enhancer
- Face swap on videos (keeps FPS and audio, re-encodes with H.264 for browser playback)
- Real-time webcam face swap (streaming Gradio interface)
- CUDA acceleration via `onnxruntime-gpu` (aarch64 build for DGX Spark)
- Models pre-downloaded at image build time (~300 MB)
- Fully headless — no desktop GUI (Tkinter stubbed out)

### Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the component diagram and data flow.

### Container image

| Registry | Image |
|---|---|
| GHCR | `ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub` |

Tags: `latest`, `vX.Y.Z` (release), `sha-<commit>`.

### Quick start

```bash
docker run --gpus all -p 7860:7860 ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

Open <http://localhost:7860> and:

1. Upload a **source face** image.
2. Choose a tab: **Image**, **Video**, or **Webcam**.
3. Upload a target (or start the webcam) and click the action button.

Optional flags: `Swap All Faces`, `Face Enhancer (GFPGAN)`, `Mouth Mask`.

Environment variables:

| Variable | Default | Description |
|---|---|---|
| `PORT` | `7860` | HTTP port of the web UI |

### Deployment

Step-by-step guide for DGX Spark: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

### Build (via CI/CD — no local build)

Images are built by GitHub Actions on `ubuntu-24.04-arm` — just push to `main` or push a `v*` tag:

```bash
git push origin main        # build :latest + :sha-<commit>, auto-tag patch release
git push origin v1.2.0      # build :v1.2.0 and publish release v1.2.0
```

CI/CD automatically creates tags and GitHub Releases. See [.github/workflows/publish.yml](.github/workflows/publish.yml).

### Repositories

| Platform | URL |
|---|---|
| GitHub | <https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |
| GitLab | <https://gitlab.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |

Organization: **hitechcloudvn** on both GitHub and GitLab.

### Documentation

- [Deployment guide / Hướng dẫn triển khai](docs/DEPLOYMENT.md)
- [Architecture / Kiến trúc](docs/ARCHITECTURE.md)
- [Changelog / Nhật ký thay đổi](CHANGELOG.md)

### License

MIT — see [LICENSE](LICENSE).

### Credits

- [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) — upstream face-swap application (cloned at image build time)
- [InsightFace](https://github.com/deepinsight/insightface), [GFPGAN](https://github.com/TencentARC/GFPGAN), [ONNX Runtime](https://github.com/microsoft/onnxruntime)
- Maintained by **Nguyễn Thanh An** (`thanhan92f1`) — [HiTechCloud](https://github.com/hitechcloudvn)

---

<a id="tiếng-việt"></a>
## Tiếng Việt

### Giới thiệu

**Deep-Live-Cam Spark AI Hub** đóng gói [Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) (tráo khuôn mặt bằng InsightFace + ONNX Runtime) thành một container tăng tốc GPU với giao diện web Gradio, tối ưu cho NVIDIA DGX Spark (arm64 + CUDA 13).

Ảnh đi kèm ứng dụng web Gradio (`app.py`) hỗ trợ tráo khuôn mặt trên **ảnh**, **video** và **webcam trực tiếp**.

### Tính năng

- Tráo khuôn mặt trên ảnh (một khuôn mặt hoặc tất cả khuôn mặt), có tuỳ chọn tăng cường khuôn mặt GFPGAN
- Tráo khuôn mặt trên video (giữ FPS và âm thanh, mã hoá lại H.264 để phát trên trình duyệt)
- Tráo khuôn mặt webcam thời gian thực (giao diện Gradio streaming)
- Tăng tốc CUDA qua `onnxruntime-gpu` (bản aarch64 cho DGX Spark)
- Model được tải sẵn khi build ảnh (~300 MB)
- Chạy headless hoàn toàn — không cần giao diện máy tính (đã stub Tkinter)

### Kiến trúc

Xem [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) để biết sơ đồ thành phần và luồng dữ liệu.

### Ảnh container

| Registry | Ảnh |
|---|---|
| GHCR | `ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub` |

Các tag: `latest`, `vX.Y.Z` (release), `sha-<commit>`.

### Cài đặt nhanh

```bash
docker run --gpus all -p 7860:7860 ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest
```

Mở <http://localhost:7860> và:

1. Tải lên ảnh **khuôn mặt nguồn**.
2. Chọn tab: **Ảnh**, **Video** hoặc **Webcam**.
3. Tải lên mục tiêu (hoặc bật webcam) rồi nhấn nút thực hiện.

Các tuỳ chọn: **Tráo tất cả khuôn mặt**, **Tăng cường khuôn mặt (GFPGAN)**, **Che vùng miệng**.

Biến môi trường:

| Biến | Mặc định | Mô tả |
|---|---|---|
| `PORT` | `7860` | Cổng HTTP của giao diện web |

### Triển khai

Hướng dẫn từng bước cho DGX Spark: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

### Build (qua CI/CD — không build local)

Ảnh được GitHub Actions build trên `ubuntu-24.04-arm` — chỉ cần đẩy lên `main` hoặc đẩy tag `v*`:

```bash
git push origin main        # build :latest + :sha-<commit>, tự động tạo tag release patch
git push origin v1.2.0      # build :v1.2.0 và phát hành release v1.2.0
```

CI/CD tự động tạo tag và GitHub Release. Xem [.github/workflows/publish.yml](.github/workflows/publish.yml).

### Kho mã nguồn

| Nền tảng | URL |
|---|---|
| GitHub | <https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |
| GitLab | <https://gitlab.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |

Tổ chức: **hitechcloudvn** trên cả GitHub và GitLab.

### Tài liệu

- [Hướng dẫn triển khai / Deployment guide](docs/DEPLOYMENT.md)
- [Kiến trúc / Architecture](docs/ARCHITECTURE.md)
- [Nhật ký thay đổi / Changelog](CHANGELOG.md)

### Giấy phép

MIT — xem [LICENSE](LICENSE).

### Lời cảm ơn

- [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) — ứng dụng tráo khuôn mặt gốc (được clone khi build ảnh)
- [InsightFace](https://github.com/deepinsight/insightface), [GFPGAN](https://github.com/TencentARC/GFPGAN), [ONNX Runtime](https://github.com/microsoft/onnxruntime)
- Duy trì bởi **Nguyễn Thanh An** (`thanhan92f1`) — [HiTechCloud](https://github.com/hitechcloudvn)
