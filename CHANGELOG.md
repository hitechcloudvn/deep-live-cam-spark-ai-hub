# Changelog / Nhật ký thay đổi

All notable changes to this project / Tất cả thay đổi đáng chú ý của dự án.

Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1/),
versioning follows [Semantic Versioning](https://semver.org/).
Định dạng theo [Keep a Changelog](https://keepachangelog.com/en/1.1.),
quản lý phiên bản theo [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-11-16

### Added / Thêm mới

- Gradio web UI for face swap on images, videos, and live webcam.
  / Giao diện web Gradio tráo khuôn mặt trên ảnh, video và webcam trực tiếp.
- CUDA-accelerated pipeline (inswapper_128_fp16 + GFPGANv1.4) for NVIDIA DGX Spark (arm64).
  / Pipeline tăng tốc CUDA cho NVIDIA DGX Spark (arm64).
- GPU container image published to GHCR: `ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub`.
  / Ảnh container GPU đăng lên GHCR.
- GitHub Actions CI/CD: build image, auto-create tags and GitHub Releases (no local build).
  / GitHub Actions CI/CD: build ảnh, tự tạo tag và GitHub Release (không build local).
- GitLab CI: publish GitLab Releases on tags.
  / GitLab CI: phát hành GitLab Release khi có tag.
- Bilingual documentation (Vietnamese / English): README, deployment guide, architecture.
  / Tài liệu song ngữ (Việt / Anh): README, hướng dẫn triển khai, kiến trúc.

### Fixed / Sửa lỗi

- `Swap All Faces` mode no longer re-swaps faces repeatedly in a single image.
  / Chế độ `Tráo tất cả khuôn mặt` không còn tráo chồng lặp lại trong cùng một ảnh.
- Dockerfile: quote `gradio>=5.0.0` so the shell no longer treats `>` as a redirect.
  / Dockerfile: đặt nháy cho `gradio>=5.0.0` để shell không hiểu `>` là toán tử redirect.
- CI image reference corrected to the `hitechcloudvn` organization.
  / Đường dẫn ảnh trong CI sửa về đúng tổ chức `hitechcloudvn`.
