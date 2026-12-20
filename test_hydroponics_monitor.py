import unittest
from datetime import datetime

from hydroponics_monitor import HydroponicsMonitor


class TestHydroponicsMonitor(unittest.TestCase):
    def setUp(self):
        self.monitor = HydroponicsMonitor()

    def test_healthy_lettuce_has_no_alerts(self):
        alerts = self.monitor.add_reading("lettuce", 6.0, 1.5, 21)
        self.assertEqual(alerts, [])

    def test_high_ph_alerts(self):
        alerts = self.monitor.add_reading("tomato", 7.4, 2.8, 24)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0].parameter, "ph")
        self.assertIn("high", alerts[0].message)

    def test_same_reading_differs_per_crop(self):
        # EC 2.5 suits tomato but is far too strong for basil.
        self.assertEqual(self.monitor.add_reading("tomato", 6.2, 2.5, 23), [])
        basil_alerts = self.monitor.add_reading("basil", 6.2, 2.5, 23)
        self.assertEqual(basil_alerts[0].parameter, "ec")

    def test_far_out_of_range_is_critical(self):
        alerts = self.monitor.add_reading("lettuce", 8.5, 1.5, 21)
        self.assertEqual(alerts[0].severity, "critical")

    def test_unknown_crop_rejected(self):
        with self.assertRaises(ValueError):
            self.monitor.add_reading("potato", 6.0, 1.5, 21)

    def test_daily_summary_averages(self):
        day = datetime(2026, 12, 20, 9, 0)
        self.monitor.add_reading("lettuce", 6.0, 1.4, 20, day)
        self.monitor.add_reading("lettuce", 6.4, 1.6, 22, day)
        summary = self.monitor.daily_summary()
        self.assertEqual(summary["lettuce"]["readings"], 2)
        self.assertEqual(summary["lettuce"]["avg_ph"], 6.2)
        self.assertEqual(summary["lettuce"]["alerts"], 0)


if __name__ == "__main__":
    unittest.main()
