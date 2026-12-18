import cv2
import urllib.request
from pathlib import Path

from src.detection.detector import VehicleDetector

image_path = Path("data/sample_videos/bus.jpg")
image_path.parent.mkdir(parents=True, exist_ok=True)

url = "https://ultralytics.com/images/bus.jpg"

if not image_path.exists():
    print("Downloading sample image...")
    urllib.request.urlretrieve(url, image_path)

frame = cv2.imread(str(image_path))

if frame is None:
    raise RuntimeError("Could not read sample image")

detector = VehicleDetector()
detections = detector.detect(frame)

result = detector.draw_detections(frame, detections)

output_path = Path("outputs/vehicle_detection.jpg")
output_path.parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(str(output_path), result)

print("\nDetection Results:")
for item in detections:
    print(item["vehicle"], round(item["confidence"], 2))

print(f"\nTotal vehicles detected: {len(detections)}")
print(f"Output saved: {output_path}")
