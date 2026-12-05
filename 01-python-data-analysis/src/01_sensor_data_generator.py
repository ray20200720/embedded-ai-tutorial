#!/usr/bin/env python3
"""
範例 01：模擬嵌入式感測器時序數據產生器
產生包含溫度（°C）與震動加速度（g）的 CSV 資料集，並注入數筆異常事件以供分析。
"""

import csv
import math
import random
from pathlib import Path


def generate_sensor_csv(output_path: Path, num_samples: int = 120) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rng = random.Random(42)

    # 刻意在特定時間點注入過熱或異常震動
    anomaly_indices = {35, 72, 73, 105}

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp_sec", "temperature_c", "vibration_g"])

        for t in range(num_samples):
            # 正常基準：溫度圍繞 42°C 緩慢波動，震動圍繞 0.25g
            temp = 42.0 + 1.5 * math.sin(t / 15.0) + rng.gauss(0.0, 0.4)
            vib = 0.25 + rng.gauss(0.0, 0.03)

            if t in anomaly_indices:
                temp += rng.uniform(12.0, 18.0)
                vib += rng.uniform(0.6, 1.1)

            writer.writerow([t, f"{temp:.2f}", f"{max(0.0, vib):.3f}"])

    print(f"已產生 {num_samples} 筆模擬感測器資料 -> {output_path}")


if __name__ == "__main__":
    data_file = Path(__file__).resolve().parent.parent / "data" / "motor_sensor.csv"
    generate_sensor_csv(data_file)
