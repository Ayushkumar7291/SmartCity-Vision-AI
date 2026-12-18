import cv2
from src.detection.detector import VehicleDetector

cap = cv2.VideoCapture("outputs/uploaded_video.mp4")
detector = VehicleDetector()

frame_number = 0
total_detections = 0

while frame_number < 10:
    ret, frame = cap.read()
    if not ret:
        break

    detections = detector.detect(frame)
    print(f"Frame {frame_number + 1}: {len(detections)} vehicles")

    total_detections += len(detections)
    frame_number += 1

cap.release()
print("Total detections:", total_detections)
