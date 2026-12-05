#!/usr/bin/env python3
"""
範例 02：匯出 YOLO 模型至 ONNX（邊緣運算部署標準格式）
匯出後的 .onnx 可直接用於：
  - Raspberry Pi（CPU + ONNX Runtime，或搭配 AI HAT+ 轉為 Hailo .hef）
  - Arduino VENTUNO Q（透過 Qualcomm QNN / ONNX Runtime QNN Execution Provider 執行於 Hexagon NPU）
  - NVIDIA Jetson Orin Nano Super（透過 trtexec 轉為 TensorRT .engine）
"""

import argparse
from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser(description="匯出 YOLO 模型為 ONNX")
    parser.add_argument("--model", type=str, default="yolo11n.pt", help="來源 PyTorch 模型")
    parser.add_argument("--imgsz", type=int, default=640, help="固定輸入影像尺寸（如 320 或 640）")
    parser.add_argument("--opset", type=int, default=12, help="ONNX Opset 版本（嵌入式 NPU 常用 12）")
    args = parser.parse_args()

    model = YOLO(args.model)
    exported_path = model.export(
        format="onnx",
        imgsz=args.imgsz,
        opset=args.opset,
        simplify=True,
        dynamic=False,  # 邊緣裝置 NPU 通常需要固定靜態輸入尺寸
    )
    print(f"模型匯出成功：{exported_path}")


if __name__ == "__main__":
    main()
