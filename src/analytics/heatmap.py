import cv2
import numpy as np


class TrafficHeatmap:

    def __init__(self, decay=0.95):
        self.heatmap = None
        self.decay = decay

    def update(self, frame, vehicles):
        height, width = frame.shape[:2]

        if self.heatmap is None:
            self.heatmap = np.zeros((height, width), dtype=np.float32)

        self.heatmap *= self.decay

        for vehicle in vehicles:
            x1, y1, x2, y2 = vehicle["bbox"]
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            cv2.circle(
                self.heatmap,
                (center_x, center_y),
                25,
                1.0,
                -1
            )

        normalized = cv2.normalize(
            self.heatmap,
            None,
            0,
            255,
            cv2.NORM_MINMAX
        ).astype(np.uint8)

        colored = cv2.applyColorMap(
            normalized,
            cv2.COLORMAP_JET
        )

        return cv2.addWeighted(frame, 0.6, colored, 0.4, 0)
