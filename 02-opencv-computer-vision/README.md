> 🌐 **語言 / Language**：**繁體中文** | [English](./README.en.md)

# 模組 02：OpenCV 機器視覺與影像處理

OpenCV（Open Source Computer Vision Library）是嵌入式視覺應用的基石。在將影像送入深度學習模型（如 YOLO）之前，通常會透過 OpenCV 進行影像擷取、縮放（Resize）、去雜訊、色彩空間轉換（BGR ↔ RGB / HSV）與結果繪製。

---

## 範例程式清單

| 檔案 | 學習主題 |
| :--- | :--- |
| [`src/01_image_pipeline.py`](./src/01_image_pipeline.py) | 合成測試影像並執行：灰階轉換 → 高斯模糊 → Canny 邊緣偵測 → 輪廓分析 |
| [`src/02_realtime_camera_stream.py`](./src/02_realtime_camera_stream.py) | 即時 Webcam / MIPI Camera 串流擷取、即時 FPS 計算與畫面疊字 |

---

## 安裝與執行

```bash
uv sync --extra vision

# 1. 無需攝影機即可測試的影像處理管線
uv run python src/01_image_pipeline.py

# 2. 即時攝影機串流測試（按 'q' 離開）
uv run python src/02_realtime_camera_stream.py --camera 0
```
