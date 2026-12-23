# Mission 4: the cat was here

Yesterday the station cat walked all over the keyboard of the main computer! `rules.py` still runs, but something in it may have changed. How would you find out what?

You can write down what the code should do, and let Python check it. This is called a test.

**Files:** `rules.py` is the code the cat walked on. `test_rules.py` has one test. Run the tests by right-clicking the name `test_rules.py` in the file list on the left. If you right-click inside a test, only that test runs.

## The spec

A spec, short for specification, is a description of exactly what a function must do. This is the spec for `needs_sealing`:

```
needs_sealing(ppm)
    ppm: a CO2 reading, as a number
    returns True if ppm is 4000 or more, otherwise False

    needs_sealing(800)  -> False
    needs_sealing(3999) -> False
    needs_sealing(4000) -> True
    needs_sealing(5200) -> True
```

## Core

1. Run the tests. You should see 1 passed. That test is the first example in the spec.
2. Turn each of the other three examples into a test of its own, and run the tests after each one.
3. If a test fails, read the line that starts with `E`. Then find out why, and fix `rules.py`. Don't change your test to make it pass: the spec is right!

**You're done when** you see 4 passed.

Don't forget to rename a test after you copy it! Otherwise the new one replaces the old one, and the number doesn't go up. The name also has to start with `test_`.

## Stretch: the record

**Fun Fact:** In 1977 NASA launched two spacecraft, Voyager 1 and Voyager 2. Each one carries a golden record: a gold-plated copper disc with greetings in 55 languages, sounds of Earth such as thunder, birds and whales, 90 minutes of music, and 115 pictures. A team led by the astronomer Carl Sagan had about six months to choose what went on it.

<img src="../../img/golden-record.jpg" alt="The golden record's cover: a gold disc engraved with diagrams" width="300">

*The record's cover.*

<sub>NASA/JPL, public domain, [source](https://commons.wikimedia.org/wiki/File:The_Sounds_of_Earth_Record_Cover_-_GPN-2000-001978.jpg).</sub>

No one knows who will play it, or if it will ever be played. But there is a certain beauty in human nature: we reach out to teach others about us, show ourselves, and explain who we are. It took thousands of people, about $865 million and roughly ten thousand years of their combined work to send two spacecraft of about 825 kg each away from home, just to show the most minute details of our lives and share our music. In November 2026 Voyager 1 became the first spacecraft to reach one light-day from Earth: a message from home now takes a whole day to reach it.

Aurora has a record too: `VOYAGER_RECORD.md`, in the main folder. Every class adds to it, and next year's class will open it.

The cat may have changed more than one thing... Here is the spec for the other function. No examples this time!

```
find_alarms(readings)
    readings: a list of rows; each row is a dictionary with "module" and "co2_ppm" (as text)
    returns the module names, in order, of every row that needs sealing
    returns [] if none do
```

Make your own list of readings, call `find_alarms` with it, and write down what the spec says the answer must be. Don't forget to import `find_alarms` at the top of `test_rules.py`! If your test fails, fix `rules.py`.

When your test catches the second bug, write a message for the record. It can be up to 300 characters, about anything. Sign it with your name, a nickname, where you're from, or nothing.

When every test passes again, run `check_stretch.py`.

**Reward:** send your message with the form that `check_stretch.py` prints. Please add it to `VOYAGER_RECORD.md` in your copy too, then commit and push. I read every message, and after the course they go to next year's class!
