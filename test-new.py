from ultralytics import YOLO

# Load a model
model = YOLO("best (9).pt")  # load an official model
# model = YOLO("path/to/best.pt")  # load a custom model

# Predict with the model
results = model("test.JPG")  # predict on an image
print(f"here is the result::::{results}")
# Access the results
for result in results:
    xy = result.masks.xy  # mask in polygon format
    xyn = result.masks.xyn  # normalized
    masks = result.masks.data  # mask in matrix format (num_objects x H x W)