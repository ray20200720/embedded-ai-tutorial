#!/usr/bin/env python3
"""
專題元件 A：告警接收伺服器（Alert Server）
接收來自邊緣裝置（Edge Detector）的 TCP JSON 事件，記錄至 logs/alerts.jsonl 並觸發告警動作。
"""

import argparse
import json
import socket
from datetime import datetime, timezone
from pathlib import Path


def trigger_hardware_alert(event: dict) -> None:
    """模擬觸發硬體告警（實務上可替換為 GPIO / LED / 蜂鳴器 / MQTT 控制）。"""
    print(
        f"  >>> [HW ALERT] 裝置={event.get('device_id')} | "
        f"類別={event.get('label')} | 信心度={event.get('confidence', 0):.2f}"
    )


def serve(host: str, port: int, log_path: Path, max_events: int = 0) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    handled = 0

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((host, port))
        srv.listen(8)
        print(f"[Alert Server] 監聽中 {host}:{port}（日誌：{log_path}）")

        try:
            while True:
                conn, addr = srv.accept()
                with conn:
                    raw = conn.recv(4096).decode("utf-8", errors="replace").strip()
                    if not raw:
                        continue

                    try:
                        event = json.loads(raw)
                    except json.JSONDecodeError:
                        conn.sendall(b'{"status":"ERROR","reason":"invalid_json"}\n')
                        continue

                    event["received_at"] = datetime.now(timezone.utc).isoformat()
                    event["client_ip"] = addr[0]

                    with log_path.open("a", encoding="utf-8") as f:
                        f.write(json.dumps(event, ensure_ascii=False) + "\n")

                    trigger_hardware_alert(event)
                    conn.sendall(b'{"status":"ACK"}\n')

                    handled += 1
                    if max_events > 0 and handled >= max_events:
                        print(f"[Alert Server] 已處理 {handled} 筆事件，正常結束。")
                        break
        except KeyboardInterrupt:
            print("\n[Alert Server] 收到中斷訊號，關閉伺服器。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Edge AI 告警接收伺服器")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=9000)
    parser.add_argument("--max-events", type=int, default=0, help="處理 N 筆事件後自動結束（0=持續運行）")
    args = parser.parse_args()

    log_file = Path(__file__).resolve().parent.parent / "logs" / "alerts.jsonl"
    serve(args.host, args.port, log_file, max_events=args.max_events)
