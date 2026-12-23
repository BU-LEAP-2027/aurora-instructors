# Mission 1: the alarm that never stops

Welcome to Aurora. The air quality monitor was written by Dzokha, who 'tested' it by reading it and nodding: it CRASHES COMPLETELY before it finishes. 

You will have to fix `station.py` to get it running. After you fix the immediate issue, you will see that it still gives you the wrong result 

Your task is to get correct results when you run `station.py`

**Files:** `station.py` is the monitor. `readings.csv` is what the sensors measured this morning.

## Core

1. Run `station.py`. You will see it fail with an error. What does it say? Fix it.
2. Run it again. There is a second, similar mistake.
3. Run it again. It should run to completion now, but... Open `readings.csv` and count the readings that are at or above 4000. Write your number down, then compare it with the `Alarms:` line.
4. You only want to keep whatever readings are at or above the limit. Consider what you have learned today: what can you use to achieve this? If you get an error, what does the error say?

**You're done when** the number of alarms is the number you counted, and you can say which module it is.

## Stretch: draw a chart

Replace `print(row)` with your own line for each reading: one `#` for every 200 ppm, and the word `SEAL` next to the dangerous ones.

```
09:30 #################### Greenhouse SEAL
10:00 ### Kitchen
10:00 #### Gym
```

`"#" * 5` gives `#####`. Python can't draw half a `#`, so the number has to be whole: `int(...)`.

When your chart is right, run `check_stretch.py`.

**Reward:** Aurora has a cat! It came up in a crate labelled "basil seeds", because the Budget Office cancelled the cargo scan to save $4.10. The form had no box for cats, so it is now Crew Member 7. It is nameless... for now

Draw the chart, and you get to suggest the cat's name. One name is drawn tomorrow morning.

**Fun Fact:** It wouldn't be the first animal in space. In 1960 two Soviet dogs, Belka and Strelka, spent a day in orbit and came back down by parachute. A year later one of Strelka's puppies was given to the Kennedy family as a present. In 1961 a chimpanzee called Ham flew for 16 minutes, and he lived to 26. On 18 October 1963 a French stray called Félicette rode a rocket into space and parachuted back down. She is still the only cat to have flown to space.

<img src="../../img/belka-and-strelka.jpg" alt="Belka and Strelka, two small dogs in knitted jackets" height="220"> <img src="../../img/ham.jpg" alt="Ham the chimpanzee in a helmet, sitting in his flight couch" height="220"> <img src="../../img/felicette.jpg" alt="Félicette's 1963 card, with her photo and paw print" height="220">

*Belka and Strelka after their flight; Ham in his couch, before his flight; Félicette's card from 1963, signed with her paw print.*

<sub>Belka and Strelka: Museum of Cosmonautics / Main Archive of Moscow, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [source](https://commons.wikimedia.org/wiki/File:Belka_and_Strelka.jpg), resized. Ham: NASA, public domain, [source](https://commons.wikimedia.org/wiki/File:Ham_the_chimp_(cropped).jpg). Félicette: CERMA, 1963, public domain in the US.</sub>
