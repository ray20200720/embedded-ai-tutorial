> 🌐 **語言 / Language**：**繁體中文** | [English](./README.en.md)

# 模組 03：AI 神經網路運算（YOLO）與邊緣運算部署

本模組聚焦於「**AI 神經網路運算（YOLO）**」與「**邊緣運算模型輕量化與部署**」。

在嵌入式邊緣裝置（Raspberry Pi、Arduino VENTUNO Q、NVIDIA Jetson Orin Nano Super）上部署深度學習模型時，最大的挑戰是**算力、記憶體頻寬與功耗限制**。因此我們通常會：
1. 選擇輕量化模型（如 `yolo11n` / `yolov8n`，Nano 等級，參數量約 2.6M–3.2M）。
2. 將訓練好的 PyTorch（`.pt`）模型匯出為 **ONNX**，並視目標硬體轉換為 **ONNX Runtime / NCNN / Hailo HEF (Raspberry Pi AI HAT+) / Qualcomm QNN (Arduino VENTUNO Q NPU) / TensorRT (NVIDIA Jetson Orin Nano Super)**。
3. 進行 **FP16 / INT8 量化（Quantization）**，以換取 2x–5x 推論加速。

---

## 檔案清單

| 檔案 | 說明 |
| :--- | :--- |
| [`configs/custom_dataset.yaml`](./configs/custom_dataset.yaml) | 自定義 YOLO 物件偵測資料集設定檔範本 |
| [`src/01_yolo_inference.py`](./src/01_yolo_inference.py) | 執行 YOLO 推論並量測平均推論延遲（ms）與 FPS |
| [`src/02_export_onnx_edge.py`](./src/02_export_onnx_edge.py) | 將 `.pt` 模型匯出為邊緣端友善的 `.onnx`（固定輸入尺寸、simplify） |

---

## 安裝與執行

```bash
uv sync --extra yolo

# 1. 執行 YOLO 推論測試（支援圖片路徑或攝影機索引 0）
uv run python src/01_yolo_inference.py --model yolo11n.pt --source 0

# 2. 匯出 ONNX 模型供邊緣裝置加速推論
uv run python src/02_export_onnx_edge.py --model yolo11n.pt --imgsz 640
```

## 自定義資料集訓練流程（參考指令）

1. 使用 **LabelImg**、**CVAT** 或 **Roboflow** 標註影像，匯出為 YOLO 格式（每張圖對應一個 `.txt`：`class_id x_center y_center width height`）。
2. 調整 [`configs/custom_dataset.yaml`](./configs/custom_dataset.yaml) 中的路徑與類別名稱。
3. 執行遷移學習（Transfer Learning）：
   ```bash
   uv run yolo detect train data=configs/custom_dataset.yaml model=yolo11n.pt epochs=50 imgsz=640
   ```
