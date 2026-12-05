> 🌐 **語言 / Language**：**繁體中文** | [English](./hardware-setup.en.md)

# 嵌入式 AI 硬體平台與開發環境建置指南

本文件說明如何準備「嵌入式 AI 應用」所需的 Python 軟體與硬體環境，可以從個人電腦無縫銜接到嵌入式 AI 邊緣運算開發板（**Raspberry Pi**、**Arduino VENTUNO Q**、**NVIDIA Jetson Orin Nano Super**）。

---

## 1. 支援開發板比較與推薦

| 開發板 | SoC / 處理器架構 | CPU 核心 | AI 加速能力 | 適用場景 |
| :--- | :--- | :--- | :--- | :--- |
| **Raspberry Pi** *(推薦 Raspberry Pi 5)* | Broadcom BCM2712 | 4x ARM Cortex-A76 @ 2.4GHz | CPU / 可外接 Hailo-8 / 8L AI HAT+ (13–26 TOPS) | 入門友善、社群資源最豐富、GPIO 擴充便利 |
| **Arduino VENTUNO Q** | Qualcomm Dragonwing IQ8 (QCS8275) + STM32H5F5 | 8 核心 ARM CPU + 即時 MCU（雙腦架構） | 內建 40 TOPS Hexagon NPU（支援 Qualcomm QNN / ONNX Runtime） | Edge AI 與機器人控制、離線 LLM/VLM、低延遲馬達與感測器整合 |
| **NVIDIA Jetson Orin Nano Super** | NVIDIA Orin (8GB) | 6x ARM Cortex-A78AE | 最高 67 TOPS GPU/Tensor Cores（支援 CUDA / TensorRT） | 高階邊緣視覺、多路影像推論與生成式 AI |

> **沒有開發板也能開始嗎？**
> 可以！本專案的所有模組（01～04）皆支援在 macOS / Linux / Windows WSL2 上直接執行與測試。

---

## 2. 本機開發環境安裝

### macOS (Apple Silicon / Intel)
```bash
# 建議透過 Homebrew 安裝 uv 與 git
brew install uv git
```

### Ubuntu 22.04 / 24.04 (含 Windows WSL2 與開發板 Linux)
```bash
sudo apt update
sudo apt install -y git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## 3. 使用 `uv` 管理 Python 環境與相依套件

本專案根目錄已提供 [`pyproject.toml`](../pyproject.toml)、[`uv.lock`](../uv.lock) 與 [`.python-version`](../.python-version)，`uv` 會自動下載對應的 Python 版本（3.12）並建立 `.venv`：

```bash
# 方式 A：依模組按需安裝（推薦）
uv sync --extra data       # 模組 01：數據分析
uv sync --extra vision     # 模組 02：OpenCV 機器視覺
uv sync --extra yolo       # 模組 03：YOLO 與 ONNX 邊緣部署
uv sync --extra capstone   # 模組 04：整合專題實作

# 方式 B：一次安裝所有模組相依套件
uv sync --all-extras

# 執行腳本（無需手動 activate .venv）
uv run python 01-python-data-analysis/src/01_sensor_data_generator.py
```

> 各模組目錄下仍保留 `requirements.txt`，若需要也可透過 `uv pip install -r <module>/requirements.txt` 安裝。

---

## 4. 開發板連線與部署基礎

當取得開發板（Raspberry Pi、Arduino VENTUNO Q 或 NVIDIA Jetson Orin Nano Super）後，建議完成以下設定：

1. **SSH 遠端開發**：啟用 `sshd` 並設定靜態 IP 或 mDNS（如 `ssh user@edge-ai.local`）。
2. **檔案同步**：使用 `scp` 或 `rsync` 將 Python 腳本與設定檔部署至開發板：
   ```bash
   rsync -avz --exclude '.venv' ./ user@edge-ai.local:~/embedded-ai-tutorial/
   ```
3. **同步開發板端 `uv` 環境**：在開發板上安裝 `uv` 後，於專案根目錄執行 `uv sync --extra <module>`（或 `uv sync --all-extras`），即可使用 `uv run python ...` 執行範例。
