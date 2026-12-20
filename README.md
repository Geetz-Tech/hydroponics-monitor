# Hydroponics Monitor

**Plants can't complain. Their water does.**

A small Python monitor for hydroponics tanks: it checks pH, EC and water temperature against the healthy range for each crop and alerts before a drifting tank becomes a lost harvest. Built from the controlled-environment agriculture problems I work on.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-6%20passing-brightgreen)](#tests)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## The problem

In soil, mistakes are forgiven slowly. In hydroponics, there is no buffer: if pH drifts too high, roots stop absorbing nutrients even when the tank is full of them. The crop looks hungry while sitting in food.

And one threshold does not fit all crops — EC 2.5 is dinner for a tomato and a salt bath for basil.

| Signal | What it tells you | What goes wrong |
|---|---|---|
| pH | Can roots absorb nutrients? | Lockout: full tank, starving plant |
| EC | How much nutrient is in the water? | Too low = hungry, too high = root burn |
| Water temp | Oxygen and root health | Warm water = low oxygen, root rot risk |

## Features

| Feature | Detail |
|---|---|
| Per-crop healthy ranges | Lettuce, tomato, basil — extend in one place |
| Warning vs critical alerts | Slight drift can wait till morning; pH 8.5 cannot |
| Plain-language alerts | "tomato ph is high: 7.4 (healthy 5.8-6.8)" |
| Daily summary | Averages + alert count per crop, how growers actually review |
| Zero dependencies | Pure Python standard library |

## Quick start

```python
from hydroponics_monitor import HydroponicsMonitor

monitor = HydroponicsMonitor()
alerts = monitor.add_reading("tomato", ph=7.4, ec=2.8, temp=24)
for alert in alerts:
    print(alert.severity, alert.message)
# warning tomato ph is high: 7.4 (healthy 5.8-6.8)

print(monitor.daily_summary())
```

Run the demo:

```bash
python3 examples/demo.py
```

```
lettuce: pH 6.0, EC 1.5, 21C -> healthy
tomato: pH 7.4, EC 2.8, 24C -> tomato ph is high: 7.4 (healthy 5.8-6.8)
basil: pH 6.1, EC 0.7, 22C -> basil ec is low: 0.7 mS/cm (healthy 1.0-1.6 mS/cm)
lettuce: pH 6.2, EC 1.6, 29C -> lettuce temp is high: 29C (healthy 18-24C)
```

## Design decisions

- **Ranges are per crop, never global.** One threshold for everything alerts constantly, and constant alerts get ignored.
- **Severity scales with distance** from the healthy range, so urgency is visible at a glance.
- **Daily summary, not raw rows.** Growers ask "how was the tank yesterday?" — the API answers that question.

More thinking in [notes.md](notes.md).

## Project structure

```
hydroponics-monitor/
├── hydroponics_monitor.py       # ranges, readings, alerts, summary
├── test_hydroponics_monitor.py  # unit tests
├── examples/
│   └── demo.py                  # runnable example
├── notes.md                     # design notes
└── README.md
```

## Tests

```bash
python3 -m unittest -v
```

6 tests: healthy readings, per-crop differences, critical severity, unknown crops, daily averages.

## Roadmap

- [ ] Trend alerts — pH rising three readings in a row, before it crosses the line
- [ ] Aquaponics and sandponics profiles
- [ ] FastAPI endpoint for sensor devices to post readings
- [ ] Dosing suggestions (how much pH-down, not just "too high")

## About

I build ERP, agriculture-tech and AI workflow systems for businesses in India and the GCC. This repo is a small, clean slice of that world — one real problem, solved properly.

**Geetha K S** · Founder @ Kripra's Digital AI · CTO @ Krishvi International
[GitHub](https://github.com/Geetz-Tech) · [Kripra's Digital AI](https://kriprasdigitalai.com)

## License

MIT — see [LICENSE](LICENSE).
