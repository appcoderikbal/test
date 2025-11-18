from ultralytics import YOLO

# Load model
model = YOLO("best (9).pt")

# Predict with custom settings and capture result
results = model.predict(source="test.JPG", imgsz=320, conf=0.1)

# Loop through results
for result in results:
    if result.masks is not None:
        print(f"Detected {len(result.boxes)} objects.")
        labels = result.names  # dict of class_id: name
        classes = result.boxes.cls.tolist()  # list of class_ids
        from collections import Counter
        label_counts = Counter([labels[int(c)] for c in classes])
        print(f"Label counts: {label_counts}")
    else:
        print("No objects detected.")