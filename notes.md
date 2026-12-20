# Notes

Why I wrote it this way:

1. Ranges are per crop, not global. EC 2.5 is dinner for a tomato and
   a salt bath for basil. One threshold for everything would alert
   constantly, and constant alerts get ignored.
2. Warning vs critical matters on a farm. Slightly high pH can wait
   till morning; pH 8.5 cannot.
3. The summary is daily because that is how growers actually review:
   "how was the tank yesterday", not raw sensor rows.

Next: trend alerts (pH rising three readings in a row) before it
crosses the line, and a small FastAPI endpoint for sensor devices.
