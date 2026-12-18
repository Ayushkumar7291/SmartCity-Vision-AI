from ultralytics import YOLO
from config import MODEL_NAME, DEVICE, CONFIDENCE_THRESHOLD


class VehicleTracker:

    def __init__(self):
        self.model = YOLO(MODEL_NAME)

    def track(self, frame):
        results = self.model.track(
            source=frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=CONFIDENCE_THRESHOLD,
            device=DEVICE,
            verbose=False
        )

        tracked_vehicles = []

        for result in results:
            if result.boxes is None:
                continue

            for box in result.boxes:
                if box.id is None:
                    continue

                class_id = int(box.cls[0])

                if class_id not in (2, 3, 5, 7):
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

                tracked_vehicles.append({
                    "id": int(box.id[0]),
                    "class_id": class_id,
                    "bbox": (x1, y1, x2, y2),
                    "confidence": float(box.conf[0])
                })

        return tracked_vehicles
