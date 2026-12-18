
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
VIDEO_DIR = DATA_DIR / "sample_videos"
OUTPUT_DIR = BASE_DIR / "outputs"

MODEL_NAME = "yolo11n.pt"
DEVICE = "cpu"

VEHICLE_CLASSES = {
    2: "Car",
    3: "Motorcycle",
    5: "Bus",
    7: "Truck"
}

CONFIDENCE_THRESHOLD = 0.35
