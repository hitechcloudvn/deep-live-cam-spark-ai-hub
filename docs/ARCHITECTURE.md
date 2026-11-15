# Architecture / Kiến trúc

**[English](#english)** | **[Tiếng Việt](#tiếng-việt)**

---

<a id="english"></a>
## English

### Components / Thành phần

```
deep-live-cam-spark-ai-hub/
├── app.py                  # Gradio web UI (image / video / webcam)
├── entrypoint.sh           # container entrypoint (library path + launch)
├── Dockerfile              # image build (CUDA 13 + Deep-Live-Cam + models)
├── .github/workflows/      # GitHub Actions: build image, auto tag + release
└── .gitlab-ci.yml          # GitLab CI: release on tag
```

At image build time the Dockerfile clones the upstream
[hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) and installs:

| Component / Thành phần | Role / Vai trò |
|---|---|
| `modules/face_analyser` | Face detection & landmarks (InsightFace) / Phát hiện khuôn mặt & mốc (InsightFace) |
| `modules/processors/frame/face_swapper` | Face swap model `inswapper_128_fp16.onnx` / Model tráo khuôn mặt |
| `modules/processors/frame/face_enhancer` | Face enhancement `GFPGANv1.4.onnx` / Tăng cường chất lượng khuôn mặt |
| `onnxruntime-gpu` (aarch64) | CUDA inference backend / Backend suy luận CUDA |

### Data flow / Luồng dữ liệu

```
Browser (Gradio)
   │  source face + target (image/video/webcam frame)
   ▼
app.py ──► face_analyser.get_one_face()      (detect source face / phát hiện mặt nguồn)
   │
   ├─► face_swapper.process_frame()          (swap per frame / tráo theo khung)
   ├─► face_enhancer.process_frame()         (optional GFPGAN / tuỳ chọn GFPGAN)
   ▼
Result → Gradio image / video (H.264 re-encode via ffmpeg for video)
```

### Headless design / Thiết kế headless

Deep-Live-Cam's desktop UI depends on Tkinter. This project runs fully headless:

- `customtkinter`, `tkinter_fix`, `pygrabber`, `cv2_enumerate_cameras` are stubbed before import.
- `modules.ui` is replaced with a stub so `modules.core` imports cleanly.
- `MPLBACKEND=Agg` prevents matplotlib from probing Tkinter.

### Build & release pipeline / Quy trình build & phát hành

```
git push main ──► GitHub Actions (ubuntu-24.04-arm)
                    ├─► docker build (linux/arm64) ─► ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub
                    ├─► auto-tag: vX.Y.Z (patch bump)
                    └─► GitHub Release (auto notes)

git push tag vX.Y.Z ──► build :vX.Y.Z ─► GitHub Release vX.Y.Z
git push tag (GitLab) ──► GitLab CI ─► GitLab Release
```

No local build is required — CI/CD builds and publishes tags/releases.

---

<a id="tiếng-việt"></a>
## Tiếng Việt

### Thành phần

```
deep-live-cam-spark-ai-hub/
├── app.py                  # Giao diện web Gradio (ảnh / video / webcam)
├── entrypoint.sh           # điểm khởi chạy container (đường dẫn thư viện + chạy app)
├── Dockerfile              # build ảnh (CUDA 13 + Deep-Live-Cam + model)
├── .github/workflows/      # GitHub Actions: build ảnh, tự động tag + release
└── .gitlab-ci.yml          # GitLab CI: phát hành release khi có tag
```

Khi build ảnh, Dockerfile clone dự án gốc
[hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) và cài:

| Thành phần | Vai trò |
|---|---|
| `modules/face_analyser` | Phát hiện khuôn mặt & mốc (InsightFace) |
| `modules/processors/frame/face_swapper` | Model tráo khuôn mặt `inswapper_128_fp16.onnx` |
| `modules/processors/frame/face_enhancer` | Tăng cường khuôn mặt `GFPGANv1.4.onnx` |
| `onnxruntime-gpu` (aarch64) | Backend suy luận CUDA |

### Luồng dữ liệu

```
Trình duyệt (Gradio)
   │  khuôn mặt nguồn + mục tiêu (ảnh/video/khung webcam)
   ▼
app.py ──► face_analyser.get_one_face()      (phát hiện mặt nguồn)
   │
   ├─► face_swapper.process_frame()          (tráo theo từng khung)
   ├─► face_enhancer.process_frame()         (tuỳ chọn GFPGAN)
   ▼
Kết quả → ảnh/video Gradio (mã hoá lại H.264 qua ffmpeg cho video)
```

### Thiết kế headless

Giao diện máy tính của Deep-Live-Cam phụ thuộc Tkinter. Dự án này chạy headless hoàn toàn:

- `customtkinter`, `tkinter_fix`, `pygrabber`, `cv2_enumerate_cameras` được stub trước khi import.
- `modules.ui` được thay bằng stub để `modules.core` import sạch.
- `MPLBACKEND=Agg` ngăn matplotlib dò tìm Tkinter.

### Quy trình build & phát hành

```
git push main ──► GitHub Actions (ubuntu-24.04-arm)
                    ├─► docker build (linux/arm64) ─► ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub
                    ├─► tự tạo tag: vX.Y.Z (tăng patch)
                    └─► GitHub Release (ghi chú tự động)

git push tag vX.Y.Z ──► build :vX.Y.Z ─► GitHub Release vX.Y.Z
git push tag (GitLab) ──► GitLab CI ─► GitLab Release
```

Không cần build local — CI/CD tự build và phát hành tag/release.
