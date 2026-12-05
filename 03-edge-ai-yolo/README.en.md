> 🌐 **Language / 語言**：[繁體中文](./README.md) | **English**

# Module 03: Deep Learning (YOLO) & Edge Deployment

This module focuses on **AI neural network inference (YOLO)** and **edge model lightweighting and deployment**.

When deploying deep learning models on embedded edge devices (Raspberry Pi, Arduino VENTUNO Q, NVIDIA Jetson Orin Nano Super), the main constraints are **compute power, memory bandwidth, and power budget**. Therefore, we typically:
1. Choose lightweight models (such as `yolo11n` / `yolov8n`, Nano tier, ~2.6M–3.2M parameters).
2. Export trained PyTorch (`.pt`) models to **ONNX**, and convert/deploy them for target hardware using **ONNX Runtime / NCNN / Hailo HEF (Raspberry Pi AI HAT+) / Qualcomm QNN (Arduino VENTUNO Q NPU) / TensorRT (NVIDIA Jetson Orin Nano Super)**.
3. Apply **FP16 / INT8 quantization** for a 2x–5x inference speedup.

---

## File List

| File | Description |
| :--- | :--- |
| [`configs/custom_dataset.yaml`](./configs/custom_dataset.yaml) | Template configuration file for a custom YOLO object detection dataset |
| [`src/01_yolo_inference.py`](./src/01_yolo_inference.py) | Runs YOLO inference and measures average inference latency (ms) and FPS |
| [`src/02_export_onnx_edge.py`](./src/02_export_onnx_edge.py) | Exports `.pt` models to edge-friendly `.onnx` (static input shape, simplified graph) |

---

## Install & Run

```bash
uv sync --extra yolo

# 1. Run YOLO inference test (supports an image path or camera index 0)
uv run python src/01_yolo_inference.py --model yolo11n.pt --source 0

# 2. Export ONNX model for accelerated edge inference
uv run python src/02_export_onnx_edge.py --model yolo11n.pt --imgsz 640
```

## Custom Dataset Training Workflow (Reference)

1. Annotate images using **LabelImg**, **CVAT**, or **Roboflow**, and export in YOLO format (one `.txt` per image: `class_id x_center y_center width height`).
2. Update the dataset paths and class names in [`configs/custom_dataset.yaml`](./configs/custom_dataset.yaml).
3. Run transfer learning:
   ```bash
   uv run yolo detect train data=configs/custom_dataset.yaml model=yolo11n.pt epochs=50 imgsz=640
   ```
