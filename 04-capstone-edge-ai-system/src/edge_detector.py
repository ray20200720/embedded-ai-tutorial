#!/usr/bin/env python3
"""
專題元件 B：邊緣視覺偵測端（Edge Detector）
支援兩種模式：
  - mock：不需攝影機與模型，模擬邊緣偵測事件並傳送至 Alert Server（適合測試架構）
  - live：使用 OpenCV + Ultralytics YOLO 即時偵測指定類別並附帶冷卻防抖（Cooldown）發送告警
"""

import argparse
import json
import socket
import time


def send_alert(host: str, port: int, payload: dict) -> str:
    data = (json.dumps(payload, ensure_ascii=False) + "\n").encode("utf-8")
    with socket.create_connection((host, port), timeout=3.0) as sock:
        sock.sendall(data)
        return sock.recv(1024).decode("utf-8", errors="replace").strip()


def run_mock(host: str, port: int, device_id: str, count: int) -> None:
    print(f"[Edge Detector - MOCK] 準備發送 {count} 筆模擬告警至 {host}:{port}")
    samples = [
        ("person", 0.93),
        ("no_helmet", 0.87),
        ("person", 0.95),
    ]
    for i in range(count):
        label, conf = samples[i % len(samples)]
        payload = {
            "device_id": device_id,
            "mode": "mock",
            "label": label,
            "confidence": conf,
            "timestamp": time.time(),
        }
        ack = send_alert(host, port, payload)
        print(f"  已發送 #{i + 1}: {label} ({conf:.2f}) -> Server 回應: {ack}")
        time.sleep(0.5)


def run_live(
    host: str,
    port: int,
    device_id: str,
    model_path: str,
    source: str,
    target_label: str,
    conf_thres: float,
    cooldown_sec: float,
) -> None:
    import cv2
    from ultralytics import YOLO

    model = YOLO(model_path)
    src = int(source) if source.isdigit() else source
    cap = cv2.VideoCapture(src)
    if not cap.isOpened():
        raise RuntimeError(f"無法開啟影像來源：{source}")

    last_alert_ts = 0.0
    print(f"[Edge Detector - LIVE] 偵測目標='{target_label}'，按 'q' 離開...")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            results = model.predict(frame, conf=conf_thres, verbose=False)
            res = results[0]
            names = res.names

            now = time.time()
            for box in res.boxes:
                cls_id = int(box.cls[0])
                label = names[cls_id]
                conf = float(box.conf[0])

                if label == target_label and (now - last_alert_ts) >= cooldown_sec:
                    payload = {
                        "device_id": device_id,
                        "mode": "live",
                        "label": label,
                        "confidence": round(conf, 3),
                        "timestamp": now,
                    }
                    try:
                        ack = send_alert(host, port, payload)
                        print(f"[ALERT SENT] {label} ({conf:.2f}) -> {ack}")
                        last_alert_ts = now
                    except OSError as exc:
                        print(f"[WARN] 無法連線至告警伺服器：{exc}")

            cv2.imshow("Capstone - Edge AI Detector", res.plot())
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Edge AI 邊緣視覺偵測端")
    parser.add_argument("--mode", choices=["mock", "live"], default="mock")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=9000)
    parser.add_argument("--device-id", default="arm-cortex-a76-01")
    parser.add_argument("--count", type=int, default=3, help="mock 模式發送筆數")
    parser.add_argument("--model", default="yolo11n.pt", help="live 模式模型路徑")
    parser.add_argument("--source", default="0", help="live 模式攝影機或影片路徑")
    parser.add_argument("--target", default="person", help="觸發告警的目標類別")
    parser.add_argument("--conf", type=float, default=0.5, help="信心度閾值")
    parser.add_argument("--cooldown", type=float, default=3.0, help="告警冷卻秒數")
    args = parser.parse_args()

    if args.mode == "mock":
        run_mock(args.host, args.port, args.device_id, args.count)
    else:
        run_live(
            args.host,
            args.port,
            args.device_id,
            args.model,
            args.source,
            args.target,
            args.conf,
            args.cooldown,
        )
