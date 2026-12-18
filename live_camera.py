import cv2
from src.detection.detector import VehicleDetector

detector = VehicleDetector()

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Camera not found. Check webcam permission.")

print("Live camera started. Press Q to exit.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    detections = detector.detect(frame)
    frame = detector.draw_detections(frame, detections)

    cv2.imshow("SmartCity Vision AI - Live Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
