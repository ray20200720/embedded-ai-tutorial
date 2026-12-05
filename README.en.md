> 🌐 **Language / 語言**：[繁體中文](./README.md) | **English**

# Embedded AI Applications Tutorial

> This tutorial project centers on **Python**, guiding you from **sensor data analysis**, **OpenCV computer vision**, and **YOLO neural network edge deployment** all the way to a **complete Edge AIoT capstone system**.

---

## Course Modules Overview

| Module | Directory | Core Topics |
| :--- | :--- | :--- |
| **01** | [`01-python-data-analysis`](./01-python-data-analysis/README.en.md) | Python programming, sensor time-series processing, NumPy/Pandas statistics & anomaly detection |
| **02** | [`02-opencv-computer-vision`](./02-opencv-computer-vision/README.en.md) | OpenCV computer vision, image filtering, edge & contour detection, real-time camera streaming |
| **03** | [`03-edge-ai-yolo`](./03-edge-ai-yolo/README.en.md) | Deep learning fundamentals, YOLO object detection, custom datasets, ONNX export & edge inference optimization |
| **04** | [`04-capstone-edge-ai-system`](./04-capstone-edge-ai-system/README.en.md) | Capstone project: Smart Edge Vision Monitoring & Real-Time Alert System |

### Supplementary Guides
- [Detailed Learning Roadmap & Competency Checklist](./docs/curriculum-roadmap.en.md)
- [Embedded AI Hardware Platforms & Development Environment Setup Guide](./docs/hardware-setup.en.md)

---

## Quick Start

### 1. Set Up Python Environment (with `uv`)
This project uses [`uv`](https://docs.astral.sh/uv/) to manage the Python version (default `3.12`, see `.python-version`) and dependencies (`pyproject.toml` / `uv.lock`):

```bash
# Install uv (macOS / Linux)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Sync dependencies for a specific module (or install all modules at once)
uv sync --extra data          # Module 01 only
uv sync --all-extras          # All modules (01–04)
```

### 2. Run Python Sensor Data Analysis Examples
```bash
uv run python 01-python-data-analysis/src/01_sensor_data_generator.py
uv run python 01-python-data-analysis/src/02_sensor_anomaly_analysis.py
```

### 3. Try the Smart Edge Vision Monitoring & Alert Capstone (Mock Mode)
```bash
# Terminal 1: Start the alert server
uv run python 04-capstone-edge-ai-system/src/alert_server.py --port 9000

# Terminal 2: Start the edge detector (mock mode)
uv run python 04-capstone-edge-ai-system/src/edge_detector.py --mode mock --host 127.0.0.1 --port 9000
```

---

## Study Tips

1. **Run first, then experiment with parameters**: Every module comes with runnable Python scripts—get them working first, then modify the logic to experiment.
2. **Use the competency checklist**: After finishing each module, check off the corresponding items in [`docs/curriculum-roadmap.en.md`](./docs/curriculum-roadmap.en.md).
3. **Decoupled hardware/software practice**: Even if you do not have an embedded AI development board yet (such as Raspberry Pi, Arduino VENTUNO Q, or NVIDIA Jetson Orin Nano Super), all modules (01–04) can be developed and verified on your PC (macOS/Linux/WSL2) before deploying to hardware.
