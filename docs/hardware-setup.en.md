> 🌐 **Language / 語言**：[繁體中文](./hardware-setup.md) | **English**

# Embedded AI Hardware Platforms & Development Environment Setup Guide

This guide explains how to prepare the Python software and hardware environment for the **Embedded AI Applications** tutorial, enabling a seamless transition from your personal computer to embedded AI edge development boards (**Raspberry Pi**, **Arduino VENTUNO Q**, and **NVIDIA Jetson Orin Nano Super**).

---

## 1. Supported Development Boards Comparison

| Board | SoC / Processor Architecture | CPU Cores | AI Acceleration | Best Use Cases |
| :--- | :--- | :--- | :--- | :--- |
| **Raspberry Pi** *(Raspberry Pi 5 recommended)* | Broadcom BCM2712 | 4x ARM Cortex-A76 @ 2.4GHz | CPU / optional Hailo-8 / 8L AI HAT+ (13–26 TOPS) | Beginner-friendly, largest community ecosystem, convenient GPIO expansion |
| **Arduino VENTUNO Q** | Qualcomm Dragonwing IQ8 (QCS8275) + STM32H5F5 | 8-core ARM CPU + real-time MCU (Dual-Brain) | Integrated 40 TOPS Hexagon NPU (Qualcomm QNN / ONNX Runtime) | Edge AI & robotics control, offline LLM/VLM, low-latency motor & sensor integration |
| **NVIDIA Jetson Orin Nano Super** | NVIDIA Orin (8GB) | 6x ARM Cortex-A78AE | Up to 67 TOPS GPU/Tensor Cores (CUDA / TensorRT) | High-end edge vision, multi-stream inference & generative AI |

> **Can I start without a development board?**
> Yes! All modules (01–04) in this project run and test directly on macOS, Linux, and Windows WSL2.

---

## 2. Local Development Environment Setup

### macOS (Apple Silicon / Intel)
```bash
# Recommended: install uv and git via Homebrew
brew install uv git
```

### Ubuntu 22.04 / 24.04 (including Windows WSL2 & Linux on dev boards)
```bash
sudo apt update
sudo apt install -y git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## 3. Managing Python Environments & Dependencies with `uv`

The repository root provides [`pyproject.toml`](../pyproject.toml), [`uv.lock`](../uv.lock), and [`.python-version`](../.python-version). `uv` automatically installs the matching Python version (3.12) and creates `.venv`:

```bash
# Option A: Install per module on demand (Recommended)
uv sync --extra data       # Module 01: Data Analysis
uv sync --extra vision     # Module 02: OpenCV Computer Vision
uv sync --extra yolo       # Module 03: YOLO & ONNX Edge Deployment
uv sync --extra capstone   # Module 04: Capstone Project

# Option B: Install dependencies for all modules at once
uv sync --all-extras

# Run scripts without manually activating .venv
uv run python 01-python-data-analysis/src/01_sensor_data_generator.py
```

> Each module directory also keeps a `requirements.txt` file if you prefer installing via `uv pip install -r <module>/requirements.txt`.

---

## 4. Board Connection & Deployment Basics

Once you have your development board (Raspberry Pi, Arduino VENTUNO Q, or NVIDIA Jetson Orin Nano Super), complete the following setup:

1. **SSH Remote Development**: Enable `sshd` and configure a static IP or mDNS (e.g., `ssh user@edge-ai.local`).
2. **File Synchronization**: Deploy Python scripts and config files to the board with `scp` or `rsync`:
   ```bash
   rsync -avz --exclude '.venv' ./ user@edge-ai.local:~/embedded-ai-tutorial/
   ```
3. **Sync the `uv` Environment on the Board**: After installing `uv` on the board, run `uv sync --extra <module>` (or `uv sync --all-extras`) in the project root, then execute scripts with `uv run python ...`.
