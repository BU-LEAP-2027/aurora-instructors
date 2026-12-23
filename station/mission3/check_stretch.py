# Run this file (right-click, Run) when worst_by_module works.
# The link at the bottom is scrambled with base64, so nobody sees it by accident.
import base64
import csv

from rules import worst_by_module

FORM = "aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZm9ybXMvZC9lLzFGQUlwUUxTYzlVazlDX2dLNkdGTkRoN2EyTUw2V1ItLUZlcTBOTUhWRG1TcTg4NXJrQmlOZXNnL3ZpZXdmb3Jt"

with open("readings.csv") as file:
    readings = list(csv.DictReader(file))

expected = {"Kitchen": 810, "Gym": 940, "Greenhouse": 5200}
worst = worst_by_module(readings)

if worst == expected:
    print("Right. Vote on the candy here:")
    print(base64.b64decode(FORM).decode())
else:
    print("Not yet. worst_by_module gave:", worst)
    print("It should give the same as:  ", expected)
