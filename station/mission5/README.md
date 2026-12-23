# Mission 5: no need to test

Dzokha is back and wants to help! At 23:58 they announced a change called "tiny improvement, no need to test". You will play Dzokha and push it yourself. GitHub can run your tests every time somebody pushes. Will it catch Dzokha?

**Files:** `rules.py` and `test_rules.py` are correct in this folder. The switch is in `.github/workflows/`, at the top of the project.

## Core

1. We do this one together. [Find your repo here](https://github.com/orgs/BU-LEAP-2027/repositories): it's called `aurora-` plus your GitHub username. Open the **Actions** tab. If you see a button about enabling workflows, click it: GitHub switches them off in forks. (A workflow is a file that tells GitHub what to run.)

   Now right-click `.github/workflows/tests.yml.disabled`, choose **Refactor -> Rename**, and call it `tests.yml`. Commit and push. Go back to the **Actions** tab and wait for the green tick. A yellow dot means it's still waiting or running.
2. Be Dzokha: in `mission5/rules.py`, change `>=` to `>`. Commit with a confident message and push.
3. Wait for the red cross. Click that run, then **tests**, then the step with the red cross. Near the bottom, find the name of the test that failed and the line number after `test_rules.py:`. Write both down.
4. Repair `rules.py`, commit and push.

**You're done when** your Actions list shows green, red, green.

## Stretch: a smaller station

**Fun Fact:** On 23 September 1999, NASA's Mars Climate Orbiter reached Mars and was lost. One piece of software reported the force of its thruster firings in pound-force seconds. The software that steered the spacecraft expected newton-seconds, a unit about 4.45 times smaller. The orbiter came in far too close to Mars, and NASA lost contact with it.

<img src="../../img/mars-climate-orbiter.jpg" alt="Drawing of Mars Climate Orbiter above the orange surface of Mars" width="360">

*Mars Climate Orbiter at Mars, as an artist drew it before launch.*

<sub>NASA/JPL, public domain, [source](https://commons.wikimedia.org/wiki/File:Mars_Climate_Orbiter_-_artist_depiction_-_climate-orbiter-browse.jpg).</sub>

A smaller station wants to borrow your code too! Its limit is 3,000 ppm; Aurora's stays at 4,000. Their readings are in `small_station.csv`, in this folder, and they sent the first page of their sensor manual:

> All readings are given as a percentage of the air.

Make `rules.py` work for both stations. You're done when:

- your tests prove that their readings give exactly two alarms, both in the Lab
- a reading exactly at their limit seals
- all of Aurora's tests still pass, and every test name still says what it checks. You may change how the tests call your functions, but not the answers they expect
- GitHub shows a green tick

When all four are true, run `check_stretch.py`.

**Reward:** you get to build the playlist for Day 3! Send up to 3 songs, and they play while the teams are building. Appropriate songs only, please: clean versions, nothing you wouldn't play in front of your grandma. Send them by 20:00 today.
