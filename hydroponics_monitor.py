"""Hydroponics water-quality monitor.

In hydroponics the plant has no soil to forgive mistakes. If pH drifts,
roots stop absorbing nutrients even when the tank is full of them. This
module checks sensor readings (pH, EC, water temperature) against the
healthy range for each crop and raises simple, clear alerts.
"""
from dataclasses import dataclass, field
from datetime import datetime

# Healthy ranges I use as a starting point. Real farms tune these
# per variety and growth stage, so they live in one place.
CROP_RANGES = {
    "lettuce": {"ph": (5.5, 6.5), "ec": (1.2, 1.8), "temp": (18, 24)},
    "tomato":  {"ph": (5.8, 6.8), "ec": (2.0, 3.5), "temp": (20, 26)},
    "basil":   {"ph": (5.5, 6.5), "ec": (1.0, 1.6), "temp": (20, 25)},
}


@dataclass
class Reading:
    crop: str
    ph: float
    ec: float          # electrical conductivity, mS/cm
    temp: float        # water temperature, Celsius
    taken_at: datetime = field(default_factory=datetime.now)


@dataclass
class Alert:
    crop: str
    parameter: str
    value: float
    message: str
    severity: str      # "warning" or "critical"


def _check(crop, parameter, value, low, high, unit=""):
    if low <= value <= high:
        return None
    # Far outside the range is critical, slightly outside is a warning.
    span = high - low
    distance = low - value if value < low else value - high
    severity = "critical" if distance > span / 2 else "warning"
    direction = "low" if value < low else "high"
    return Alert(crop, parameter, value,
                 f"{crop} {parameter} is {direction}: {value}{unit} "
                 f"(healthy {low}-{high}{unit})", severity)


class HydroponicsMonitor:
    def __init__(self):
        self.readings = []

    def add_reading(self, crop, ph, ec, temp, taken_at=None):
        crop = crop.lower()
        if crop not in CROP_RANGES:
            raise ValueError(f"unknown crop: {crop}")
        reading = Reading(crop, ph, ec, temp, taken_at or datetime.now())
        self.readings.append(reading)
        return self.check(reading)

    def check(self, reading):
        ranges = CROP_RANGES[reading.crop]
        alerts = [
            _check(reading.crop, "ph", reading.ph, *ranges["ph"]),
            _check(reading.crop, "ec", reading.ec, *ranges["ec"], " mS/cm"),
            _check(reading.crop, "temp", reading.temp, *ranges["temp"], "C"),
        ]
        return [a for a in alerts if a is not None]

    def is_healthy(self, reading):
        return len(self.check(reading)) == 0

    def daily_summary(self, day=None):
        """Average readings and alert count for one day (default: latest)."""
        if not self.readings:
            return {}
        day = day or max(r.taken_at.date() for r in self.readings)
        todays = [r for r in self.readings if r.taken_at.date() == day]
        summary = {}
        for crop in sorted({r.crop for r in todays}):
            rows = [r for r in todays if r.crop == crop]
            summary[crop] = {
                "readings": len(rows),
                "avg_ph": round(sum(r.ph for r in rows) / len(rows), 2),
                "avg_ec": round(sum(r.ec for r in rows) / len(rows), 2),
                "avg_temp": round(sum(r.temp for r in rows) / len(rows), 1),
                "alerts": sum(len(self.check(r)) for r in rows),
            }
        return summary


if __name__ == "__main__":
    monitor = HydroponicsMonitor()
    for crop, ph, ec, temp in [
        ("lettuce", 6.0, 1.5, 21),
        ("tomato", 7.4, 2.8, 24),    # pH too high
        ("basil", 6.1, 0.7, 22),     # EC too low, plants are hungry
    ]:
        alerts = monitor.add_reading(crop, ph, ec, temp)
        if not alerts:
            print(f"{crop}: healthy")
        for alert in alerts:
            print(f"[{alert.severity}] {alert.message}")
    print("Daily summary:", monitor.daily_summary())
