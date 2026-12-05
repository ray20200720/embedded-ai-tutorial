#!/usr/bin/env python3
"""
範例 02：即時攝影機影像擷取與 FPS 監控
在嵌入式 Linux 上，攝影機通常對應 /dev/video0（V4L2）。
"""

import argparse
import time
import cv2


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenCV 即時攝影機串流與 FPS 測試")
    parser.add_argument("--camera", type=int, default=0, help="攝影機索引（預設 0）")
    parser.add_argument("--width", type=int, default=640, help="影像寬度")
    parser.add_argument("--height", type=int, default=480, help="影像高度")
    args = parser.parse_args()

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        raise RuntimeError(f"無法開啟攝影機 #{args.camera}，請確認權限或裝置連線。")

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)

    prev_time = time.perf_counter()
    fps = 0.0

    print("攝影機串流啟動中，按 'q' 鍵離開...")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("影格讀取失敗，結束串流。")
                break

            now = time.perf_counter()
            dt = now - prev_time
            prev_time = now
            if dt > 0:
                fps = 0.9 * fps + 0.1 * (1.0 / dt) if fps > 0 else (1.0 / dt)

            cv2.putText(
                frame,
                f"Edge Camera | FPS: {fps:.1f}",
                (16, 36),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2,
            )
            cv2.imshow("Embedded AI - Camera Stream", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
