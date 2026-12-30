<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="Deep-Live-Cam cho DGX Spark: Tráo khuôn mặt bằng Deep-Live-Cam qua trình duyệt, đóng gói cho NVIDIA DGX Spark"></p>

# Deep-Live-Cam cho DGX Spark

[English](README.md) · **Tiếng Việt**

Dự án đóng gói [Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) (InsightFace và ONNX Runtime) thành container có trang web Gradio cho ảnh, video và webcam. Ảnh dành cho NVIDIA DGX Spark: arm64, CUDA 13. Chỉ dùng với khuôn mặt của người đã đồng ý.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/deep-live-cam-spark-ai-hub-vi.pptx), [PDF](docs/presentation/deep-live-cam-spark-ai-hub-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Ba tab, một khuôn mặt nguồn: Ảnh; Video; Webcam; Tuỳ chọn"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Tải lên → Nhận diện → Tráo → Trả kết quả"></p>

## Tính năng

- Tráo khuôn mặt trên ảnh (một khuôn mặt hoặc tất cả khuôn mặt), có tuỳ chọn tăng cường khuôn mặt GFPGAN
- Tráo khuôn mặt trên video (giữ FPS và âm thanh, mã hoá lại H.264 để phát trên trình duyệt)
- Tráo khuôn mặt webcam thời gian thực (giao diện Gradio streaming)
- Tăng tốc CUDA qua `onnxruntime-gpu` (bản aarch64 cho DGX Spark)
- Model được tải sẵn khi build ảnh (~300 MB)
- Chạy headless hoàn toàn - không cần giao diện máy tính (đã stub Tkinter)

## Tài liệu kiến trúc

Xem [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) để biết sơ đồ thành phần và luồng dữ liệu.

## Ảnh container

| Registry | Ảnh |
|---|---|
| GHCR | `ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub` |

Các tag: `latest`, `vX.Y.Z` (release), `sha-<commit>`.

## Cài đặt nhanh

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

## Sử dụng có trách nhiệm

- Hãy xin phép người có khuôn mặt được sử dụng và tuân thủ quy định về hình ảnh cá nhân.
- Trang web không có xác thực. Chỉ dùng trong mạng riêng.

## Triển khai

Hướng dẫn từng bước cho DGX Spark: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Build (qua CI/CD - không build local)

Ảnh được GitHub Actions build trên `ubuntu-24.04-arm` - chỉ cần đẩy lên `main` hoặc đẩy tag `v*`:

```bash
git push origin main        # build :latest + :sha-<commit>, tự động tạo tag release patch
git push origin v1.2.0      # build :v1.2.0 và phát hành release v1.2.0
```

CI/CD tự động tạo tag và GitHub Release. Xem [.github/workflows/publish.yml](.github/workflows/publish.yml).

## Kho mã nguồn

| Nền tảng | URL |
|---|---|
| GitHub | <https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |
| GitLab | <https://gitlab.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |

Tổ chức: **hitechcloudvn** trên cả GitHub và GitLab.

## Tài liệu

- [Hướng dẫn triển khai / Deployment guide](docs/DEPLOYMENT.md)
- [Kiến trúc / Architecture](docs/ARCHITECTURE.md)
- [Nhật ký thay đổi / Changelog](CHANGELOG.md)

## Giấy phép

MIT, xem [LICENSE](LICENSE).

## Lời cảm ơn

- [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam): ứng dụng tráo khuôn mặt gốc (được clone khi build ảnh)
- [InsightFace](https://github.com/deepinsight/insightface), [GFPGAN](https://github.com/TencentARC/GFPGAN), [ONNX Runtime](https://github.com/microsoft/onnxruntime)
- Duy trì bởi **Nguyễn Thanh An** (`thanhan92f1`) - [HiTechCloud](https://github.com/hitechcloudvn)

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
