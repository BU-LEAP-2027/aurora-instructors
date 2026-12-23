import csv
import json     # a toolbox for saving data so that other programs can read it

LIMIT = 4000    # station rule: seal a module at or above this

alarms = []

with open("readings.csv") as file:
    for row in csv.DictReader(file):
        ppm = float(row["co2_ppm"])
        bar = "#" * int(ppm / 200)
        if ppm >= LIMIT:
            alarms.append(row["module"])
            print(row["time"], bar, row["module"], "SEAL")
        else:
            print(row["time"], bar, row["module"])

print("Alarms:", alarms)

# save the alarms to a file. Nothing else uses this file, so you don't need to plug it in anywhere
# normally, json is how programs share data: e.g. a website could read status.json and show the alarms
with open("status.json", "w") as file:
    json.dump(alarms, file)
