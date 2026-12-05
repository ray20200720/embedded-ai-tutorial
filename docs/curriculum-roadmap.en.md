> 🌐 **Language / 語言**：[繁體中文](./curriculum-roadmap.md) | **English**

# Embedded AI Applications Learning Roadmap (8 Weeks / ~120 Hours)

This roadmap outlines a hands-on, Python-centered embedded AI learning path (approx. 2 months, 120 hours), ideal for self-learners or study groups progressing week by week.

---

## Learning Path

```mermaid
flowchart LR
    M1["01 Python & Data Analysis"] --> M2["02 OpenCV Computer Vision"]
    M2 --> M3["03 YOLO & Edge Deployment"]
    M3 --> M4["04 Edge AI Capstone"]
```

---

## Weekly Schedule & Competency Checklist

### Weeks 1–2 | Module 01: Python Programming & Sensor Data Analysis
- **Key Topics**: Python syntax & modularization, file & JSON/CSV I/O, NumPy vectorized computation, Pandas time-series analysis, anomaly detection (Z-Score / sliding window).
- **Competency Checklist**:
  - [ ] Able to read and clean sensor CSV/JSON logs using Python.
  - [ ] Able to compute moving averages and Z-Scores to detect anomalous readings.
  - [ ] Able to export analysis results as structured reports.

### Weeks 3–4 | Module 02: OpenCV Computer Vision & Image Processing
- **Key Topics**: Image matrices (BGR/RGB/HSV/Gray), Gaussian & median filtering, thresholding, Canny edge detection, contour analysis, Webcam / MIPI Camera live streaming & FPS measurement.
- **Competency Checklist**:
  - [ ] Able to build an image preprocessing pipeline and isolate target contours.
  - [ ] Able to reliably capture camera streams, overlay text/bounding boxes, and measure FPS.
  - [ ] Understands how resolution and color-space conversions impact embedded performance.

### Weeks 5–6 | Module 03: Deep Learning (YOLO) & Edge Deployment
- **Key Topics**: CNN & object detection fundamentals, YOLO architecture, custom dataset annotation (YOLO format), model training & validation, model conversion (ONNX / FP16 / INT8), edge CPU / GPU / NPU inference acceleration.
- **Competency Checklist**:
  - [ ] Able to prepare a properly formatted YOLO dataset and `dataset.yaml`.
  - [ ] Able to run real-time object detection with pretrained weights and record inference latency.
  - [ ] Able to export PyTorch models to ONNX and compare PyTorch vs. ONNX Runtime FPS on edge devices.

### Weeks 7–8 | Module 04: Capstone Project (Edge AI Capstone)
- **Key Topics**: System architecture design, integrating an edge vision detector with a network alert server, performance profiling, stability testing, and project demonstration.
- **Competency Checklist**:
  - [ ] Built a standalone Edge AI application prototype supporting real-time visual detection and network alerts.
  - [ ] Documented system architecture, performance benchmark report, and demo walkthrough.
