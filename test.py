from ultralytics import YOLO

# Load a pretrained YOLO11n model
model = YOLO("best (9).pt")

# Run inference on 'bus.jpg' with arguments
model.predict("test.JPG", save=True, imgsz=320, conf=0.1)