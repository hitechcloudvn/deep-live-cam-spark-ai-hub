<p align="center"><img src="images/banner-en.png" alt="Deep-Live-Cam for DGX Spark"></p>

# Deep-Live-Cam for DGX Spark: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Deep-Live-Cam face swap with a browser interface, packaged for NVIDIA DGX Spark.

Download: [PowerPoint](deep-live-cam-spark-ai-hub-en.pptx) · [PDF](deep-live-cam-spark-ai-hub-en.pdf)

## What changes compared with the desktop app

| Before | With this project |
| --- | --- |
| The original app opens a desktop window | A web page, usable from any machine on your network |
| GPU inference on arm64 needs its own ONNX Runtime build | The image ships an aarch64 build with CUDA support |
| Models must be fetched by hand | About 300 MB of models are downloaded when the image is built |

## Three tabs, one source face

<img src="images/features-en.png" alt="Image; Video; Webcam; Options">

## How a swap is processed

<img src="images/flow-en.png" alt="Upload → Detect → Swap → Return">

## What is in the repository

| Part | What it does |
| --- | --- |
| app.py | Gradio page and processing for the three tabs |
| Dockerfile | CUDA 13 arm64 image, upstream source, models |
| docs/DEPLOYMENT.md | Step by step guide for a DGX Spark |
| docs/ARCHITECTURE.md | Components and data flow |

## First run

1. Run the container with GPU access
2. Open port 7860, the first start takes 30 to 60 seconds
3. Upload a source face, choose a tab, then a target

```bash
docker run --gpus all -p 7860:7860 \
  ghcr.io/hitechcloudvn/deep-live-cam-spark-ai-hub:latest

# then open http://localhost:7860
```

## Use it responsibly

- **Consent is your job.** Only use faces of people who agreed, and label edited media where the law asks for it
- **No login on the page.** Do not expose port 7860 to the internet without an authenticating proxy
- **arm64 only.** The published image is for DGX Spark class machines, about 5 GB of disk

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](deep-live-cam-spark-ai-hub-en.pdf)
