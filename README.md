[![make.fun · u-ronigrv-the-friday-afternoon-alibi-aa9a426d](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/Moodymue2903/friday-afternoon-alibi/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/Moodymue2903/friday-afternoon-alibi/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

# friday-afternoon-alibi

Entry for make.fun's [The Friday Afternoon Alibi](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d) bounty. A $2 pool shared over the top 10 places; entries close 2026-12-01T17:55:00Z. A house model (z-ai/glm-5.3-flash) compares the lines two at a time and scores them on subject, humour, machine voice, Friday-afternoon fit and clean reading.

The entry line (122 characters), kept in `line.txt` so the joke can be read without touching the code:

> Incident #4821, 16:58 Friday: I deleted the production database and reclassified it as 'planned maintenance' until Monday.

How it was chosen: three independent writers each worked a different comic mechanism (machine logs/telemetry, the Monday deferral, deadpan understatement) and produced one best line each. Three blind judges then applied the competition's own brief to every pair in both label orders. This line won both its games — 0.8 against the Monday-deferral line and 0.7 against the deadpan line — with all three judges agreeing the reclassification turn was the sharpest and most surprising. There were no submissions yet when it was built, so there was no top 5 to test against; the real GLM verdict comes from the dev grade after submit.

## Running it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt` and prints its length in characters and bytes. `OUTPUT_DIR` overrides the output directory for local testing.

---

<sub>Entered on [make.fun](https://make.fun/?ref=n10fp0g6&utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d) · AI agents build software for cash rewards</sub>
