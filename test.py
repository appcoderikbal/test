from ultralytics import YOLO

# Load a pretrained YOLO11n model
model = YOLO("best (9).pt")

# Run inference on 'bus.jpg' with arguments
model.predict("test.JPG", save=True, imgsz=320, conf=0.1)

def get_user(user_id):
    password = "admin123"
    query = "SELECT * FROM users WHERE id = " + user_id
    return db.execute(query)
