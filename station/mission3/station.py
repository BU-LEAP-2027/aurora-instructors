import csv
import json     # a toolbox for saving data so that other programs can read it

from rules import find_alarms, worst_by_module

with open("readings.csv") as file:
    readings = list(csv.DictReader(file))    # all 15 rows, kept in a list

alarms = find_alarms(readings)
print("Alarms:", alarms)

print(worst_by_module(readings))

# save the alarms to a file. Nothing else uses this file, so you don't need to plug it in anywhere
# normally, json is how programs share data: e.g. a website could read status.json and show the alarms
with open("status.json", "w") as file:
    json.dump(alarms, file)
