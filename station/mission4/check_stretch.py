# Run this file (right-click, Run) when your test has caught the second bug and you fixed it.
# The link at the bottom is scrambled with base64, so nobody sees it by accident.
import base64

import pytest

from rules import find_alarms

FORM = "aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZm9ybXMvZC9lLzFGQUlwUUxTZTNTT0ZPSE9ZdGh6WGdzQnVoRmNvM1dYRmNGMm81TzFMYXJyVlVITWFWRGVrb2FnL3ZpZXdmb3Jt"

readings = [
    {"module": "Gym", "co2_ppm": "4500"},
    {"module": "Kitchen", "co2_ppm": "800"},
    {"module": "Greenhouse", "co2_ppm": "5000"},
]

with open("test_rules.py") as file:
    tests = file.read()

if "find_alarms" not in tests:
    print("Not yet: none of the tests in test_rules.py uses find_alarms.")
elif find_alarms(readings) != ["Gym", "Greenhouse"]:
    print("Not yet: find_alarms still has a bug. Write a test that catches it.")
elif pytest.main(["-q", "test_rules.py"]) != 0:
    print("Not yet: some of your tests fail.")
else:
    print("You caught it. Send your message for the record here:")
    print(base64.b64decode(FORM).decode())
