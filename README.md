<p align="center"><img src="docs/presentation/images/banner-en.png" alt="Deep-Live-Cam for DGX Spark: Deep-Live-Cam face swap with a browser interface, packaged for NVIDIA DGX Spark"></p>

# Deep-Live-Cam for DGX Spark

**English** · [Tiếng Việt](README.vi.md)

This project packages [Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) (InsightFace and ONNX Runtime) into a container with a Gradio web page for images, videos and a webcam. It targets NVIDIA DGX Spark: arm64, CUDA 13. Use it only with faces of people who agreed to it.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/deep-live-cam-spark-ai-hub-en.pptx), [PDF](docs/presentation/deep-live-cam-spark-ai-hub-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="Three tabs, one source face: Image; Video; Webcam; Options"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Upload → Detect → Swap → Return"></p>

## Features

- Face swap on images (single face or all faces) with optional GFPGAN face enhancer
- Face swap on videos (keeps FPS and audio, re-encodes with H.264 for browser playback)
- Real-time webcam face swap (streaming Gradio interface)
- CUDA acceleration via `onnxruntime-gpu` (aarch64 build for DGX Spark)
- Models pre-downloaded at image build time (~300 MB)
- Fully headless - no desktop GUI (Tkinter stubbed out)

## Architecture document

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the component diagram and data flow.

## Container image

| Registry | Image |
|---|---|
| GHCR | `ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub` |

Tags: `latest`, `vX.Y.Z` (release), `sha-<commit>`.

## Quick start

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

## Responsible use

- Get permission from the people whose faces you use, and follow the laws on personal images in your country.
- The page has no authentication. Keep it on a private network.

## Deployment

Step-by-step guide for DGX Spark: [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Build (via CI/CD - no local build)

Images are built by GitHub Actions on `ubuntu-24.04-arm` - just push to `main` or push a `v*` tag:

```bash
git push origin main        # build :latest + :sha-<commit>, auto-tag patch release
git push origin v1.2.0      # build :v1.2.0 and publish release v1.2.0
```

CI/CD automatically creates tags and GitHub Releases. See [.github/workflows/publish.yml](.github/workflows/publish.yml).

## Repositories

| Platform | URL |
|---|---|
| GitHub | <https://github.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |
| GitLab | <https://gitlab.com/hitechcloudvn/deep-live-cam-spark-ai-hub> |

Organization: **hitechcloudvn** on both GitHub and GitLab.

## Documentation

- [Deployment guide / Hướng dẫn triển khai](docs/DEPLOYMENT.md)
- [Architecture / Kiến trúc](docs/ARCHITECTURE.md)
- [Changelog / Nhật ký thay đổi](CHANGELOG.md)

## License

MIT, see [LICENSE](LICENSE).

## Credits

- [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam): upstream face-swap application (cloned at image build time)
- [InsightFace](https://github.com/deepinsight/insightface), [GFPGAN](https://github.com/TencentARC/GFPGAN), [ONNX Runtime](https://github.com/microsoft/onnxruntime)
- Maintained by **Nguyễn Thanh An** (`thanhan92f1`) - [HiTechCloud](https://github.com/hitechcloudvn)

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
