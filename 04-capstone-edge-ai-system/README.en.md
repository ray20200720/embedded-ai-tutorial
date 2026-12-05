> 🌐 **Language / 語言**：[繁體中文](./README.md) | **English**

# Module 04: Capstone Project — Smart Edge Vision Monitoring & Real-Time Alert System

This capstone ties together modules 01–03 into a demonstrable end-to-end **Edge AIoT system prototype**, simulating smart factory / smart security scenarios:

- **Edge Detector (`edge_detector.py`)**: Deployed on an embedded Linux development board (Raspberry Pi / Arduino VENTUNO Q / NVIDIA Jetson Orin Nano Super). Reads the camera stream, runs YOLO inference, and reports target events (e.g., intrusion, missing hard hat) in real time over a **TCP JSON protocol** (with a cooldown debounce mechanism to prevent alert storms).
- **Alert Server (`alert_server.py`)**: Receives edge events, writes structured logs (JSONL), and can trigger physical hardware or remote notifications (GPIO buzzer / LED indicator / LINE Notify / MQTT).

---

## System Architecture

```mermaid
flowchart LR
    CAM["USB / MIPI Camera"] --> EDGE["Edge Detector<br/>(Edge AI Board + YOLO)"]
    EDGE -- "TCP JSON Alert<br/>(Port 9000)" --> SRV["Alert Server<br/>(Logging + Alert Trigger)"]
    SRV --> LOG["alerts.jsonl<br/>(Event History)"]
    SRV --> HW["GPIO / LED / Buzzer<br/>(or Remote Notify)"]
```

---

## Quick Demo (Test Communication Without a Camera)

Open two terminal windows:

**Terminal 1: Start the alert server**
```bash
uv run python src/alert_server.py --port 9000
```

**Terminal 2: Start the edge detector (Mock mode)**
```bash
uv run python src/edge_detector.py --mode mock --host 127.0.0.1 --port 9000
```

**Switch to live camera + YOLO real-time detection** (requires `uv sync --extra capstone` first):
```bash
uv sync --extra capstone
uv run python src/edge_detector.py --mode live --model yolo11n.pt --source 0 --target person --host 127.0.0.1 --port 9000
```

---

## Portfolio Extension Ideas

1. **Hardware Integration**: Wire a GPIO buzzer and LED on Raspberry Pi / Arduino VENTUNO Q / NVIDIA Jetson Orin Nano Super (or delegate real-time control to the STM32 MCU via RPC on Arduino VENTUNO Q) so a red LED turns on when `alert_server.py` receives a high-confidence alert.
2. **ONNX Runtime / NPU / GPU Acceleration**: Switch `edge_detector.py` to run inference via ONNX Runtime (Raspberry Pi), Qualcomm QNN / ONNX Runtime QNN EP (Arduino VENTUNO Q NPU), or TensorRT (NVIDIA Jetson Orin Nano Super), and benchmark CPU usage and FPS against PyTorch.
3. **Process Supervision (Systemd)**: Write a Linux `systemd` service unit so the edge detector starts automatically on boot and restarts on unexpected crashes.
