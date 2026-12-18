from collections import Counter


class VehicleCounter:

    def __init__(self, line_position=0.5):
        self.line_position = line_position
        self.counted_ids = set()
        self.vehicle_counts = Counter()

    def update(self, vehicles, frame_height):
        line_y = int(frame_height * self.line_position)
        newly_counted = []

        for vehicle in vehicles:
            vehicle_id = vehicle["id"]
            x1, y1, x2, y2 = vehicle["bbox"]
            center_y = (y1 + y2) // 2

            if center_y >= line_y and vehicle_id not in self.counted_ids:
                self.counted_ids.add(vehicle_id)

                class_id = vehicle["class_id"]
                vehicle_type = {
                    2: "Car",
                    3: "Motorcycle",
                    5: "Bus",
                    7: "Truck"
                }.get(class_id, "Unknown")

                self.vehicle_counts[vehicle_type] += 1
                newly_counted.append(vehicle_type)

        return {
            "total": len(self.counted_ids),
            "counts": dict(self.vehicle_counts),
            "newly_counted": newly_counted
        }
