> 🌐 **語言 / Language**：**繁體中文** | [English](./README.en.md)

# 嵌入式 AI 應用學習教程專案 (Embedded AI Applications Tutorial)

> 本教程專案以 **Python** 為核心，從 **感測器數據分析**、**OpenCV 機器視覺**、**YOLO 神經網路邊緣部署**，一路推進到**完整 Edge AIoT 專題實作**。

---

## 課程模組導覽

| 模組 | 目錄 | 核心主題 |
| :--- | :--- | :--- |
| **01** | [`01-python-data-analysis`](./01-python-data-analysis/README.md) | Python 程式設計、感測器時序數據處理、NumPy/Pandas 統計與異常分析 |
| **02** | [`02-opencv-computer-vision`](./02-opencv-computer-vision/README.md) | OpenCV 機器視覺、影像濾波、邊緣與輪廓偵測、即時攝影機串流 |
| **03** | [`03-edge-ai-yolo`](./03-edge-ai-yolo/README.md) | 深度學習基礎、YOLO 物件偵測、自定義資料集、ONNX 匯出與邊緣推論優化 |
| **04** | [`04-capstone-edge-ai-system`](./04-capstone-edge-ai-system/README.md) | 整合專題實作：智慧邊緣視覺監控與即時告警系統 |

### 補充規劃文件
- [詳細學習進度規劃表與能力檢核清單](./docs/curriculum-roadmap.md)
- [嵌入式 AI 硬體平台與開發環境建置指南](./docs/hardware-setup.md)

---

## 快速開始

### 1. 準備 Python 開發環境（使用 `uv`）
本專案使用 [`uv`](https://docs.astral.sh/uv/) 管理 Python 版本（預設 3.12，見 `.python-version`）與相依套件（`pyproject.toml` / `uv.lock`）：

```bash
# 安裝 uv（macOS / Linux）
curl -LsSf https://astral.sh/uv/install.sh | sh

# 依需求同步指定模組套件（或一次安裝全部模組）
uv sync --extra data          # 僅安裝模組 01
uv sync --all-extras          # 安裝所有模組（01～04）
```

### 2. 執行 Python 感測器數據分析範例
```bash
uv run python 01-python-data-analysis/src/01_sensor_data_generator.py
uv run python 01-python-data-analysis/src/02_sensor_anomaly_analysis.py
```

### 3. 體驗智慧邊緣視覺監控與告警專題（Mock 模式）
```bash
# 終端機 1：啟動告警伺服器
uv run python 04-capstone-edge-ai-system/src/alert_server.py --port 9000

# 終端機 2：啟動邊緣偵測端（模擬模式）
uv run python 04-capstone-edge-ai-system/src/edge_detector.py --mode mock --host 127.0.0.1 --port 9000
```

---

## 學習建議

1. **先動手執行，再修改參數實驗**：每個模組都附有可直接執行的 Python 程式碼，建議先跑通再嘗試改寫邏輯。
2. **善用檢核清單**：每完成一個模組，前往 [`docs/curriculum-roadmap.md`](./docs/curriculum-roadmap.md) 勾選對應的能力檢核項目。
3. **軟硬體分離練習**：若暫時手邊沒有嵌入式 AI 開發板（如 Raspberry Pi、Arduino VENTUNO Q 或 NVIDIA Jetson Orin Nano Super），所有模組（01～04）皆可先在個人電腦（macOS/Linux/WSL2）完成開發與驗證，最後再部署到開發板執行。
