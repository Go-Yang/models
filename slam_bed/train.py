# train.py
from ultralytics import YOLO

# 加载模型
model = YOLO("yolov8n.pt")

# 开始训练（只留一个 batch）
model.train(
    data="D:/slam_bad/slam_bed.yolov8/data.yaml",
    epochs=50,
    imgsz=640,
    batch=4,         # 只保留这一个 batch
    workers=0,
    name="slam_bed_detector"
)