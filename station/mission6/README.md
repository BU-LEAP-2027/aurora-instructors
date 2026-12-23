# Mission 6: a page for the families

The crew's families check Aurora's air on a public web page. The Budget Office made it black and white with one red line, because they only had one red pen. It also says there were 0 dangerous readings... Can you fix the number, put the page online, and make it look good?

**Files:** `page.py` builds the page. `make_page.py` saves it on your laptop so you can look at it. `style.css` decides how it looks. `lambda_function.py` is for the cloud, and you don't need to change it.

## Core

1. Run `make_page.py`, then open `page.html` in your browser. It says 0 readings, which is wrong.
2. In `page.py`, replace `CALL SIGN HERE` with a name for yourself. The page is public, so a nickname is better than your real name.
3. Make `alarms` come from `find_alarms(readings)`. Run `make_page.py` again and refresh the page: it should say 2.
4. Rename `.github/workflows/deploy.yml.disabled` to `deploy.yml`. Commit and push.
5. [Find your repo here](https://github.com/orgs/BU-LEAP-2027/repositories): it's called `aurora-` plus your GitHub username. Open **Actions**, click **Deploy** on the left, then the newest run. Wait for the green tick. Your address is in the summary. Open it on your phone.

**You're done when** the page on your phone says 2 and shows your call sign.

## Then, for everyone: restyle it with AI

Start a new AI chat, without the tutor message, and paste your `style.css` together with one of these:

- "Make it look like a 1970s control room. Keep the .alarm class. Give me only CSS."
- "Make it easy to read on a phone. Keep the .alarm class. Give me only CSS."
- "Explain each line of this CSS to a beginner."

Replace only `style.css`, run `make_page.py` again, and refresh the page before you push. If you ask the AI to change any words, read every one of them. AI likes to make things up!

## Stretch: show every reading

**Fun Fact:** Shortly before Apollo 11 launched in July 1969, NASA put a speaker in the living room of each astronaut's family. It played the radio feed from mission control all day, so they could hear what was happening.

Your page tells the families there were 2 dangerous readings, but not when or where. Can you add a table of all 15 readings, with the dangerous ones in red?

Write a function `build_table(readings)` in `page.py` that builds the table as text. A row looks like this, and the class makes it red:

```html
<tr class="alarm"><td>09:30</td><td>Greenhouse</td><td>4000</td></tr>
```

That text has double quotes inside, so put single quotes around it: `'<tr class="alarm">'`. To show the table, add `{build_table(readings)}` on its own line above the closing `"""`.

Exactly two rows should be red. When they are, run `check_stretch.py`.
