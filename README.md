# Aurora, with answers

This is the instructor version: the same files students get, but with every mission solved. The slides are in `slides/`.

You have been hired to look after Aurora, a space station with a kitchen, a gym, a greenhouse and one air monitor that measures CO2.

**The station rule:** seal a module when its CO2 is at or above 4,000 ppm (ppm = parts per million).

You need no coding experience.

## What's in here

| Folder | What it's for |
|---|---|
| `demos/` | Small demos we run together |
| `station/missionX/` | Missions for you to complete. Each mission has a `README.md` with a quick fun fact and instructions |

Every mission has a **core** task for everyone and a **stretch** task for when you finish early. Most of the missions have a reward (some do not, because I could not come up with one. Feel free to give me ideas!)

## Your first run

1. Open `station/mission1/station.py`.
2. Right-click anywhere in the code and choose **Run**.

It should print 15 lines and then crash, with exactly this as the last line:

```
NameError: name 'alarm' is not defined. Did you mean: 'alarms'?
```

If you see it, your setup works, and we will repair the crash after lunch. If your last line is different, raise your hand.

3. Open the **Terminal** at the bottom of PyCharm, type `pip install pytest` and press Enter. The last lines should say `Successfully installed` or `already satisfied`.

**To run a file, right-click it and choose Run.**

**If your windows look different from the ones on the big screen:** menu **Window -> Layouts**, then restore the default layout.

## When you are stuck

1. Read the error from the bottom line up. The bottom line says what went wrong, and the lines above it say where.
2. Ask your AI tutor for a hint. Copy all of `aitutor/tutor-prompt.md` and paste it as the first message of a new chat.
3. Raise your hand.
4. Still stuck when the next mission begins? Start it anyway. Mission 2 uses your `station.py` as it is, and from mission 3 on, each folder has everything you need.
