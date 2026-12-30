<p align="center"><img src="images/banner-vi.png" alt="Deep-Live-Cam cho DGX Spark"></p>

# Showcase: Deep-Live-Cam cho DGX Spark

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Tráo khuôn mặt bằng Deep-Live-Cam qua trình duyệt, đóng gói cho NVIDIA DGX Spark.

Tải về: [PowerPoint](deep-live-cam-spark-ai-hub-vi.pptx) · [PDF](deep-live-cam-spark-ai-hub-vi.pdf)

## Khác gì so với bản chạy trên máy tính

| Trước đây | Với dự án này |
| --- | --- |
| Ứng dụng gốc mở cửa sổ trên máy tính | Trang web, dùng được từ máy khác trong mạng |
| Suy luận bằng GPU trên arm64 cần bản ONNX Runtime riêng | Ảnh kèm bản aarch64 có hỗ trợ CUDA |
| Phải tự tải các mô hình | Khoảng 300 MB mô hình đã được tải lúc build ảnh |

## Ba tab, một khuôn mặt nguồn

<img src="images/features-vi.png" alt="Ảnh; Video; Webcam; Tuỳ chọn">

## Một lần tráo mặt được xử lý ra sao

<img src="images/flow-vi.png" alt="Tải lên → Nhận diện → Tráo → Trả kết quả">

## Kho gồm những gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| app.py | Trang Gradio và phần xử lý của ba tab |
| Dockerfile | Ảnh CUDA 13 arm64, mã nguồn gốc, mô hình |
| docs/DEPLOYMENT.md | Hướng dẫn từng bước cho DGX Spark |
| docs/ARCHITECTURE.md | Thành phần và luồng dữ liệu |

## Chạy lần đầu

1. Chạy container có quyền dùng GPU
2. Mở cổng 7860, lần đầu khởi động mất 30 đến 60 giây
3. Tải khuôn mặt nguồn, chọn tab rồi tải mục tiêu

```bash
docker run --gpus all -p 7860:7860 \
  ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest

# then open http://localhost:7860
```

## Dùng có trách nhiệm

- **Bạn phải có sự đồng ý.** Chỉ dùng khuôn mặt của người đã đồng ý, và ghi nhãn nội dung chỉnh sửa khi luật yêu cầu
- **Trang không có đăng nhập.** Không mở cổng 7860 ra internet nếu không có proxy xác thực
- **Chỉ có arm64.** Ảnh phát hành dành cho máy lớp DGX Spark, cần khoảng 5 GB ổ đĩa

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](deep-live-cam-spark-ai-hub-vi.pdf)
