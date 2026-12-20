"""Demo: one healthy tank, one pH problem, one hungry crop."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hydroponics_monitor import HydroponicsMonitor

monitor = HydroponicsMonitor()
samples = [
    ("lettuce", 6.0, 1.5, 21),
    ("tomato", 7.4, 2.8, 24),
    ("basil", 6.1, 0.7, 22),
    ("lettuce", 6.2, 1.6, 29),   # water getting warm
]
for crop, ph, ec, temp in samples:
    alerts = monitor.add_reading(crop, ph, ec, temp)
    print(f"{crop}: pH {ph}, EC {ec}, {temp}C ->",
          "healthy" if not alerts else "; ".join(a.message for a in alerts))

print("\nDaily summary")
for crop, stats in monitor.daily_summary().items():
    print(f"  {crop}: {stats}")
