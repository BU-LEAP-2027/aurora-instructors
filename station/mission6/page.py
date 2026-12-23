import csv

from rules import LIMIT, find_alarms, needs_sealing

ENGINEER = "Moth"


def build_table(readings):
    table = "<table>"
    for row in readings:
        if needs_sealing(float(row["co2_ppm"])):
            table = table + '<tr class="alarm">'
        else:
            table = table + "<tr>"
        table = table + f"<td>{row["time"]}</td><td>{row["module"]}</td><td>{row["co2_ppm"]}</td></tr>"
    return table + "</table>"


def build_page():
    with open("readings.csv") as file:
        readings = list(csv.DictReader(file))
    with open("style.css", encoding="utf-8") as file:
        style = file.read()

    alarms = find_alarms(readings)

    return f"""<!DOCTYPE html>
<meta charset="utf-8">
<style>{style}</style>
<h1>Station status</h1>
<p>Engineer on duty: {ENGINEER}</p>
<p>Crew on board: 7, including the station cat</p>
<p class="alarm">Readings at or above {LIMIT} ppm: {len(alarms)}</p>
{build_table(readings)}
"""
