
from ultralytics import YOLO
from config import MODEL_NAME, DEVICE, CONFIDENCE_THRESHOLD, VEHICLE_CLASSES


class VehicleDetector:

    def __init__(self):
        print("Loading YOLO model...")
        self.model = YOLO(MODEL_NAME)
        print("YOLO model loaded successfully!")

    def detect(self, frame):
        results = self.model.predict(
            source=frame,
            conf=CONFIDENCE_THRESHOLD,
            device=DEVICE,
            verbose=False
        )

        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])

                if class_id in VEHICLE_CLASSES:
                    x1, y1, x2, y2 = map(
                        int, box.xyxy[0].tolist()
                    )

                    detections.append({
                        "vehicle": VEHICLE_CLASSES[class_id],
                        "confidence": float(box.conf[0]),
                        "bbox": (x1, y1, x2, y2)
                    })

        return detections

    def draw_detections(self, frame, detections):
        import cv2

        for item in detections:
            x1, y1, x2, y2 = item["bbox"]

            cv2.rectangle(
                frame, (x1, y1), (x2, y2),
                (0, 255, 0), 2
            )

            label = (
                f'{item["vehicle"]} '
                f'{item["confidence"]:.2f}'
            )

            cv2.putText(
                frame, label, (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (0, 255, 0), 2
            )

        return frame
