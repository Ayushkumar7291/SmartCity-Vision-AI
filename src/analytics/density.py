class TrafficDensity:

    def __init__(self):
        self.low_limit = 5
        self.medium_limit = 15

    def analyze(self, vehicle_count):
        if vehicle_count <= self.low_limit:
            level = "Low"
        elif vehicle_count <= self.medium_limit:
            level = "Medium"
        else:
            level = "High"

        return {
            "vehicle_count": vehicle_count,
            "density": level
        }
