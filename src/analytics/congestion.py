class CongestionAnalyzer:

    def analyze(self, vehicle_count, density):
        if density == "High":
            status = "Severe Congestion"
        elif density == "Medium":
            status = "Moderate Traffic"
        else:
            status = "Free Flow"

        return {
            "vehicle_count": vehicle_count,
            "density": density,
            "congestion_status": status
        }
