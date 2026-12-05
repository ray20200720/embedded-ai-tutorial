#!/usr/bin/env python3
"""
範例 02：嵌入式感測器數據統計分析與 Z-Score 異常偵測
學習重點：
1. 讀取 CSV 時序資料。
2. 計算平均值（Mean）、標準差（Std）與 Z-Score。
3. 篩選超過閾值（|Z| > 2.5）的設備異常事件。
"""

import csv
import math
from pathlib import Path
from typing import List, Tuple


def load_csv(path: Path) -> List[Tuple[int, float, float]]:
    rows: List[Tuple[int, float, float]] = []
    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(
                (int(r["timestamp_sec"]), float(r["temperature_c"]), float(r["vibration_g"]))
            )
    return rows


def mean_std(values: List[float]) -> Tuple[float, float]:
    n = len(values)
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n
    return mean, math.sqrt(variance)


def analyze(data_file: Path, z_threshold: float = 2.5) -> None:
    if not data_file.exists():
        raise FileNotFoundError(
            f"找不到資料檔 {data_file}，請先執行 src/01_sensor_data_generator.py"
        )

    rows = load_csv(data_file)
    temps = [r[1] for r in rows]
    vibs = [r[2] for r in rows]

    t_mean, t_std = mean_std(temps)
    v_mean, v_std = mean_std(vibs)

    print("=== 感測器統計摘要 ===")
    print(f"總筆數 : {len(rows)}")
    print(f"溫度   : 平均={t_mean:.2f}°C, 標準差={t_std:.2f}°C, 最大={max(temps):.2f}°C")
    print(f"震動   : 平均={v_mean:.3f}g, 標準差={v_std:.3f}g, 最大={max(vibs):.3f}g")

    print(f"\n=== 異常偵測結果 (Z-Score > {z_threshold}) ===")
    anomalies = 0
    for ts, temp, vib in rows:
        z_t = (temp - t_mean) / t_std if t_std > 0 else 0.0
        z_v = (vib - v_mean) / v_std if v_std > 0 else 0.0
        if abs(z_t) > z_threshold or abs(z_v) > z_threshold:
            anomalies += 1
            print(
                f"  [ALERT] t={ts:3d}s | 溫度={temp:5.2f}°C (Z={z_t:+.2f}) | "
                f"震動={vib:5.3f}g (Z={z_v:+.2f})"
            )

    print(f"\n共偵測到 {anomalies} 筆異常事件。")


if __name__ == "__main__":
    csv_path = Path(__file__).resolve().parent.parent / "data" / "motor_sensor.csv"
    analyze(csv_path)
