import cv2
from pathlib import Path
from src.detection.detector import VehicleDetector


class VideoProcessor:

    def __init__(self):
        self.detector = VehicleDetector()

    def process(self, video_path, output_path):
        cap = cv2.VideoCapture(str(video_path))

        if not cap.isOpened():
            raise RuntimeError("Could not open video")

        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        writer = cv2.VideoWriter(
            str(output_path),
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps if fps > 0 else 25,
            (width, height)
        )

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            detections = self.detector.detect(frame)
            frame = self.detector.draw_detections(frame, detections)
            writer.write(frame)

        cap.release()
        writer.release()

        print(f"Processed video saved: {output_path}")
