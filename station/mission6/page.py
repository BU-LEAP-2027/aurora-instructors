import csv

from rules import LIMIT, find_alarms

ENGINEER = "CALL SIGN HERE"


def build_page():
    with open("readings.csv") as file:
        readings = list(csv.DictReader(file))
    with open("style.css", encoding="utf-8") as file:
        style = file.read()

    alarms = []    # step 3: ask find_alarms instead

    return f"""<!DOCTYPE html>
<meta charset="utf-8">
<style>{style}</style>
<h1>Station status</h1>
<p>Engineer on duty: {ENGINEER}</p>
<p>Crew on board: 7, including the station cat</p>
<p class="alarm">Readings at or above {LIMIT} ppm: {len(alarms)}</p>
"""
