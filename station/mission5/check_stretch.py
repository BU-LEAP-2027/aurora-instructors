# Run this file (right-click, Run) when rules.py works for both stations.
# The link at the bottom is scrambled with base64, so nobody sees it by accident.
import base64

import pytest

FORM = "aHR0cHM6Ly9kb2NzLmdvb2dsZS5jb20vZm9ybXMvZC9lLzFGQUlwUUxTZWszQXZSb01fM2NuZGRyQXpnNENVY0kyZW5oN3M1MVdIekNZQnoyWlVGTHBGUGlBL3ZpZXdmb3Jt"

with open("test_rules.py") as file:
    tests = file.read()

if "Lab" not in tests:
    print("Not yet: no test checks the smaller station's Lab.")
elif tests.count("def test_") < 7:
    print("Not yet: Aurora had 5 tests. The smaller station needs at least 2 of its own.")
elif pytest.main(["-q", "test_rules.py"]) != 0:
    print("Not yet: some tests fail.")
else:
    print("Your tests pass. Check that GitHub shows a green tick too, then send your songs for the Day 3 playlist here:")
    print(base64.b64decode(FORM).decode())
