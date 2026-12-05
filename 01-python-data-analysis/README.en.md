> 🌐 **Language / 語言**：[繁體中文](./README.md) | **English**

# Module 01: Python Programming & Sensor Data Analysis

In embedded AI systems, Python is the core language tying together data analytics, machine learning, and deep learning inference. This module walks you through reading and processing embedded sensor time-series data (temperature, vibration, current), performing statistical analysis, and detecting anomalies (foundations of Predictive Maintenance).

---

## Example Scripts

| File | Description |
| :--- | :--- |
| [`src/01_sensor_data_generator.py`](./src/01_sensor_data_generator.py) | Generates simulated industrial motor sensor CSV time-series data (with normal operation plus overheating/abnormal vibration events) |
| [`src/02_sensor_anomaly_analysis.py`](./src/02_sensor_anomaly_analysis.py) | Computes summary statistics and Z-Score anomaly detection, outputting an anomaly report (works with the standard library or NumPy/Pandas) |

---

## Quick Run

```bash
# (Optional) Sync data analysis packages (run from repo root or this directory)
uv sync --extra data

# Step 1: Generate simulated sensor data (saved to data/motor_sensor.csv)
uv run python src/01_sensor_data_generator.py

# Step 2: Run data analysis and anomaly detection
uv run python src/02_sensor_anomaly_analysis.py
```
