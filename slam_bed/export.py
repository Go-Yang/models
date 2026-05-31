# from ultralytics import YOLO

# # 加载你训练好的模型
# model = YOLO("runs/detect/slam_bed_detector-2/weights/best.pt")

# # 导出 ONNX（C++ 能用的格式）
# model.export(format="onnx", imgsz=640, simplify=True)

from ultralytics import YOLO
model = YOLO("runs/detect/slam_bed_detector-2/weights/best.pt")
model.export(format="torchscript", imgsz=640)