> 🌐 **語言 / Language**：**繁體中文** | [English](./README.en.md)

# 模組 04：整合專題實作 — 智慧邊緣視覺監控與即時告警系統

本專題將前面 01～03 模組的知識串聯為一個可展示的端到端 **Edge AIoT 系統原型**，模擬智慧工廠 / 智慧安防場景：

- **Edge 邊緣端（`edge_detector.py`）**：部署於嵌入式 Linux 開發板（Raspberry Pi / Arduino VENTUNO Q / NVIDIA Jetson Orin Nano Super），負責讀取攝影機串流、執行 YOLO 推論，並在偵測到目標事件（如人員入侵、未戴安全帽）時，透過 **TCP JSON 協定**即時回報事件（含冷卻防抖機制 Cooldown，避免告警風暴）。
- **告警接收與控制端（`alert_server.py`）**：接收邊緣端事件，寫入結構化日誌（JSONL），並可串接實體硬體（GPIO 蜂鳴器 / LED 警示燈 / LINE Notify / MQTT）。

---

## 系統架構

```mermaid
flowchart LR
    CAM["USB / MIPI Camera"] --> EDGE["Edge Detector<br/>(Edge AI Board + YOLO)"]
    EDGE -- "TCP JSON Alert<br/>(Port 9000)" --> SRV["Alert Server<br/>(日誌記錄 + 告警觸發)"]
    SRV --> LOG["alerts.jsonl<br/>(歷史事件庫)"]
    SRV --> HW["GPIO / LED / 蜂鳴器<br/>(或遠端通知)"]
```

---

## 快速體驗（無需攝影機即可先跑通通訊架構）

開啟兩個終端機視窗：

**終端機 1：啟動告警伺服器**
```bash
uv run python src/alert_server.py --port 9000
```

**終端機 2：啟動邊緣偵測端（Mock 模擬模式）**
```bash
uv run python src/edge_detector.py --mode mock --host 127.0.0.1 --port 9000
```

**切換至真實攝影機 + YOLO 即時偵測模式**（需先執行 `uv sync --extra capstone`）：
```bash
uv sync --extra capstone
uv run python src/edge_detector.py --mode live --model yolo11n.pt --source 0 --target person --host 127.0.0.1 --port 9000
```

---

## 專題進階擴充方向（作品集加分項）

1. **硬體整合**：於 Raspberry Pi / Arduino VENTUNO Q / NVIDIA Jetson Orin Nano Super 上接上 GPIO 蜂鳴器與 LED（或在 Arduino VENTUNO Q 上透過 RPC 交由 STM32 MCU 即時控制），當 `alert_server.py` 收到高信心度告警時亮起紅燈。
2. **ONNX Runtime / NPU / GPU 加速**：將 `edge_detector.py` 改為使用 ONNX Runtime（Raspberry Pi）、Qualcomm QNN / ONNX Runtime QNN EP（Arduino VENTUNO Q NPU）或 TensorRT（NVIDIA Jetson Orin Nano Super）執行推論，比較與 PyTorch 版本的 CPU 使用率與 FPS 差異。
3. **跨程序守護（Systemd）**：撰寫 Linux `systemd` service 設定檔，讓邊緣裝置開機自動啟動偵測服務，並在異常崩潰時自動重啟。
