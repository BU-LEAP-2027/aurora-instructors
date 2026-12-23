# Run this file (right-click, Run) when your chart works.
# It runs your station.py and compares every line of the chart.
# Spaces at the start or end of a line don't matter.
# The link at the bottom is scrambled with base64, so nobody sees it by accident.
import base64
import csv
import subprocess
import sys

FORM = "aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZm9ybXMvZC9lLzFGQUlwUUxTY1N0ang4d05YbXh6SFdUeVM2bGNadkpISmViUi0xTFhBdnN3UXI1aS15OFJ2c2VBL3ZpZXdmb3Jt"

with open("readings.csv") as file:
    readings = list(csv.DictReader(file))

expected = []
for row in readings:
    ppm = float(row["co2_ppm"])
    line = row["time"] + " " + "#" * int(ppm / 200) + " " + row["module"]
    if ppm >= 4000:
        line = line + " SEAL"
    expected.append(line)

result = subprocess.run([sys.executable, "station.py"], capture_output=True, text=True)
chart = [line.strip() for line in result.stdout.splitlines() if "#" in line]

if chart == expected:
    print("Your chart is right. Suggest the cat's name here:")
    print(base64.b64decode(FORM).decode())
elif len(chart) != len(expected):
    print("Not yet: your chart has", len(chart), "lines with a #, and it should have", len(expected))
else:
    for mine, right in zip(chart, expected):
        if mine != right:
            print("Not yet. This line:  ", mine)
            print("should look like this:", right)
            break
