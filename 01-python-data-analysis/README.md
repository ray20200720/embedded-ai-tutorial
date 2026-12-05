> 🌐 **語言 / Language**：**繁體中文** | [English](./README.en.md)

# 模組 01：Python 程式設計與感測器數據分析

在嵌入式 AI 系統中，Python 是串接資料分析、機器學習與深度學習推論的核心語言。本模組練習讀取與處理嵌入式感測器時序數據（溫度、震動、電流），並進行統計分析與異常偵測（Predictive Maintenance / 預測性維護基礎）。

---

## 範例程式清單

| 檔案 | 功能說明 |
| :--- | :--- |
| [`src/01_sensor_data_generator.py`](./src/01_sensor_data_generator.py) | 產生模擬工業馬達感測器 CSV 時序資料（含正常運作與過熱/異常震動事件） |
| [`src/02_sensor_anomaly_analysis.py`](./src/02_sensor_anomaly_analysis.py) | 計算統計指標與 Z-Score 異常偵測，輸出異常事件報告（支援純標準庫或 NumPy/Pandas） |

---

## 快速執行

```bash
# （選配）同步數據分析套件（於專案根目錄或本目錄皆可執行）
uv sync --extra data

# 步驟 1：產生模擬感測器資料（輸出至 data/motor_sensor.csv）
uv run python src/01_sensor_data_generator.py

# 步驟 2：執行數據分析與異常偵測
uv run python src/02_sensor_anomaly_analysis.py
```
