from ultralytics import YOLO
import cv2

# 加载你训练好的模型！
model = YOLO("runs/detect/slam_bed_detector-2/weights/best.pt")

# 测试你的 SLAM 灰度图
img_path = "D:/slam_bad/map/map_4.png"  # 换成你的图片路径
results = model(img_path)

# 显示结果
for r in results:
    r.show()