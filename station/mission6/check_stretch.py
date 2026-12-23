# Run this file (right-click, Run) when your table works.
import csv

from page import build_page, build_table

with open("readings.csv") as file:
    readings = list(csv.DictReader(file))

table = build_table(readings)
rows = table.count("<tr")
red_rows = table.count('<tr class="alarm">')

if rows < 15:
    print("Not yet: your table has", rows, "rows, and there are 15 readings.")
elif red_rows != 2:
    print("Not yet: your table has", red_rows, "red rows, and it should have 2.")
elif table not in build_page():
    print("Not yet: the table works, but it isn't on the page.")
else:
    print("The families can see the evidence.")
