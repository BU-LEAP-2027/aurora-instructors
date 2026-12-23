# Mission 3: one rule, twelve stations

You are making it big in the Secret Engineering Society! Your code is so good that eleven other stations want to reuse it. Right now they would have to copy your entire program to get it. Can you put the check into functions in `rules.py`, so that any program can use it?

**Files:** `station.py` is the finished air monitor code from the first day. `rules.py` has two empty functions waiting for you.

## Core

1. In `rules.py`, make `needs_sealing` return `True` when `ppm` is at or above `LIMIT`.
2. In `station.py`, add `from rules import needs_sealing` at the top and use it in the `if`, in place of the comparison. It needs a number, so keep the `float(...)`. There should be no `>=` left in `station.py`. Run it, and you should get the same two alarms.
3. Move the whole `for` loop from `station.py` into `find_alarms`. Don't forget to check the indentation after you paste!
4. In `station.py`, import `find_alarms` as well, and write `alarms = find_alarms(readings)` where the loop used to be. Delete the old `LIMIT` line and run it.

**You're done when** `station.py` has no loop and still prints:

```
Alarms: ['Greenhouse', 'Greenhouse']
```

If you get `[]` or `None`, look at what your functions return, and where the `return` is.

## Stretch: the worst reading for each module

**Fun Fact:** In April 1970, Apollo 13 was on its way to the Moon when an oxygen tank exploded. The three astronauts moved into the lunar module, a small lander whose air filters were meant for two people. With three people breathing in it for at least four days, the CO2 would climb to poisonous levels. There were spare filters in the other module, but they were square, and the lander's sockets were round. Engineers on the ground built a fitting from flight-plan covers, plastic bags and duct tape, then read the instructions up to the crew, who built it too. All three came home. Goes to show: if an engineer couldn't fix something with duct tape, you did not give them enough duct tape :)

<img src="../../img/apollo13-mailbox.jpg" alt="A square filter wrapped in tape, joined by a hose to the lander's wall" width="360">

*The fitting the crew built in the lunar lander. They called it "the mailbox".*

<sub>NASA, public domain, [source](https://commons.wikimedia.org/wiki/File:Apollo_13_LM_with_Mailbox-p.jpg).</sub>

Can you find the worst reading for each module?

In `rules.py`, write a function `worst_by_module(readings)` that returns a dictionary: each module's name, and the highest CO2 it reached. Print it in `station.py`:

```
{'Kitchen': 810.0, 'Gym': 940.0, 'Greenhouse': 5200.0}
```

Start with an empty dictionary, `{}`, and go through the readings one by one. If the Greenhouse says 900, Python is comparing text again: as text, "900" comes after "5200", because 9 comes after 5.

When it works, run `check_stretch.py`.

**Reward:** vote on the candy for the whole class for tomorrow! Please vote by the end of class (you may pick up to 2 options).
