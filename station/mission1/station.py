import csv
import json     # a toolbox for saving data so that other programs can read it

LIMIT = 4000    # station rule: seal a module at or above this

alarms = []

with open("readings.csv") as file:
    for row in csv.DictReader(file):
        print(row)
        # TODO: keep only the dangerous readings
        alarms.append(row["module"])

print("Alarms:", alarm)

# save the alarms to a file. Nothing else uses this file, so you don't need to plug it in anywhere
# normally, json is how programs share data: e.g. a website could read status.json and show the alarms
with open("status.json", "w") as file:
    json.dump(alarms, fil)
