# Mission 2: break it, then get it back

Right now your work is only on your laptop. If the laptop dies, or the station cat walks across the keyboard, it's gone. So first you save it to GitHub. Then you break it on purpose, and see if you can get it back.

Use the same `station.py` from mission 1. It's fine if you haven't finished it!

## Core

1. Choose **Git -> Commit**, or click this button:

   <img src="../../img/commit-button.png" alt="The Commit button: a line with a circle in the middle" width="146">

   Tick `station.py` from the `mission1` folder, write a short message about what you have changed, and press **Commit**. Remember that a commit is a saved snapshot, but it's still only on your laptop.

   <img src="../../img/commit-window.png" alt="The Commit window: files with a tick box, a message, and the Commit button" width="318">

   *An example with another file. You tick `station.py`, and write your own message.*

2. Choose **Git -> Push** to send it to GitHub. [Find your repo here](https://github.com/orgs/BU-LEAP-2027/repositories): it's called `aurora-` plus your GitHub username. Open it and click **Commits**. Do you see yours?

   <img src="../../img/github-commits.png" alt="The Commits link on GitHub, under the Code button" width="490">

3. Now break `station.py`: make it throw an error, add a bug, or just delete all the code! Don't commit this. Run it. Is it really broken?
4. Can you get it back? Right-click the file, then **Git -> Rollback**, and confirm. Run it again. What would you get back if you had skipped step 1?

**You're done when** your change is on GitHub, and `station.py` does what it did before you broke it.

## Stretch: undo something you already pushed

**Fun Fact:** In 1990 the Hubble Space Telescope went into orbit with a mistake built in. Its main mirror had been ground to the wrong shape, off by less than a fiftieth of the width of a human hair, and that was enough to blur every picture. In December 1993 astronauts flew up to it and fitted corrective optics, which work like glasses.

<img src="../../img/hubble-m100.jpg" alt="The galaxy M100 photographed by Hubble: blurry before the repair, sharp after" width="480">

*The same galaxy, M100, before the glasses (left) and after (right).*

<sub>NASA, public domain, [source](https://commons.wikimedia.org/wiki/File:Hubble_Images_of_M100_Before_and_After_Mirror_Repair_-_GPN-2002-000064.jpg).</sub>

Our repo has a mistake in it too. Open `crew.txt` in the `mission2` folder. It should be a list of seven crew members, but... what do you see?

Somebody made a commit called `Oops`. After that, the dinner menu was added in another commit, and the crew wants to keep it. Undo only `Oops`, and keep the menu.

Rollback can't help you here, because it only works before you commit. What else can you use?

- Open the Git log with this button, and find `Oops`. Who made it? What can you do if you right-click it?

  <img src="../../img/git-button.png" alt="The Git button: a small branch" width="125">

- Don't repair `crew.txt` by hand, or Git won't know which version to keep.
- If PyCharm opens a commit window, press **Commit**. Then push.

**You're done when** `crew.txt` lists seven crew members, `menu.txt` is still there, and your commits on GitHub look something like this:

```
Revert "Oops"
Fix the alarm
Add the dinner menu
Oops
Aurora, day 1
```

Does yours look like that? Good job!

Notice that `Oops` is still in the list and anyone can open it still. This shows why you should be careful with what you commit (imagine this was a password, or an API key: a password for programs). What goes on the internet never gets out of the internet!

**Reward:** truthfully, I could not come up with anything. I'm open to suggestions! You will get a high five from me.
