> 🌐 **Language / 語言**：[繁體中文](./README.md) | **English**

# Module 02: OpenCV Computer Vision & Image Processing

OpenCV (Open Source Computer Vision Library) is the cornerstone of embedded vision applications. Before feeding frames into a deep learning model (such as YOLO), OpenCV is typically used for frame capture, resizing, denoising, color-space conversion (BGR ↔ RGB / HSV), and result visualization.

---

## Example Scripts

| File | Topics |
| :--- | :--- |
| [`src/01_image_pipeline.py`](./src/01_image_pipeline.py) | Synthesizes a test image and runs: Grayscale → Gaussian Blur → Canny Edge Detection → Contour Analysis |
| [`src/02_realtime_camera_stream.py`](./src/02_realtime_camera_stream.py) | Real-time Webcam / MIPI Camera stream capture, live FPS calculation, and on-screen overlay |

---

## Install & Run

```bash
uv sync --extra vision

# 1. Image processing pipeline test (no camera required)
uv run python src/01_image_pipeline.py

# 2. Real-time camera stream test (press 'q' to quit)
uv run python src/02_realtime_camera_stream.py --camera 0
```
