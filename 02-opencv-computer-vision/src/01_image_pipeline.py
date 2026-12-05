#!/usr/bin/env python3
"""
範例 01：OpenCV 影像前處理管線（無需外部圖片即可執行）
流程：建立模擬產線瑕疵測試圖 -> 灰階 -> 高斯模糊 -> Canny 邊緣偵測 -> 尋找輪廓與外框
"""

from pathlib import Path
import cv2
import numpy as np


def run_pipeline(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. 建立 640x480 模擬背景與三個目標物體（矩形、圓形、三角形）
    canvas = np.full((480, 640, 3), 30, dtype=np.uint8)
    cv2.rectangle(canvas, (60, 80), (220, 240), (200, 200, 200), -1)
    cv2.circle(canvas, (430, 180), 75, (180, 220, 180), -1)
    pts = np.array([[260, 320], [380, 320], [320, 440]], np.int32)
    cv2.fillPoly(canvas, [pts], (180, 180, 230))

    # 2. 影像前處理
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, threshold1=50, threshold2=150)

    # 3. 尋找輪廓並繪製外接矩形（Bounding Box）
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    annotated = canvas.copy()

    detected = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 500:
            continue
        detected += 1
        x, y, w, h = cv2.boundingRect(cnt)
        cv2.rectangle(annotated, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(
            annotated,
            f"Obj #{detected} ({int(area)}px)",
            (x, max(20, y - 8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 0),
            2,
        )

    out_edges = output_dir / "edges.png"
    out_result = output_dir / "contours_result.png"
    cv2.imwrite(str(out_edges), edges)
    cv2.imwrite(str(out_result), annotated)
    print(f"偵測到 {detected} 個目標輪廓，結果已儲存至：\n  - {out_edges}\n  - {out_result}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "output"
    run_pipeline(out)
