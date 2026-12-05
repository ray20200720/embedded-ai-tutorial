#!/usr/bin/env python3
"""
範例 01：YOLO 邊緣物件偵測推論與效能基準測試（Latency & FPS）
"""

import argparse
import time
import cv2
from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser(description="YOLO 邊緣推論與效能測試")
    parser.add_argument("--model", type=str, default="yolo11n.pt", help="模型權重路徑（.pt 或 .onnx）")
    parser.add_argument("--source", type=str, default="0", help="攝影機索引（如 0）或圖片/影片路徑")
    parser.add_argument("--conf", type=float, default=0.45, help="信心度閾值")
    parser.add_argument("--imgsz", type=int, default=640, help="推論輸入解析度")
    args = parser.parse_args()

    model = YOLO(args.model)
    src = int(args.source) if args.source.isdigit() else args.source

    cap = cv2.VideoCapture(src)
    if not cap.isOpened():
        raise RuntimeError(f"無法開啟影像來源：{args.source}")

    print(f"載入模型：{args.model} | 來源：{args.source} | 按 'q' 離開")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            t0 = time.perf_counter()
            results = model.predict(frame, imgsz=args.imgsz, conf=args.conf, verbose=False)
            infer_ms = (time.perf_counter() - t0) * 1000.0

            annotated = results[0].plot()
            fps = 1000.0 / infer_ms if infer_ms > 0 else 0.0
            cv2.putText(
                annotated,
                f"Infer: {infer_ms:.1f} ms ({fps:.1f} FPS)",
                (16, 36),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.85,
                (0, 255, 255),
                2,
            )
            cv2.imshow("Edge AI - YOLO Detection", annotated)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
