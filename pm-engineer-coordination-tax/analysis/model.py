"""Weekly steady-state capacity. One engineer formerly built one change a week."""
import csv
import sys

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["build_capacity", "downstream_capacity", "shipped", "unused_gain_pct"])
for cap in [1, 2, 5, 10]:
    for speed in range(2, 11):
        shipped = min(speed, cap)
        writer.writerow([speed, cap, shipped, round(100*(speed-shipped)/(speed-1), 3)])
