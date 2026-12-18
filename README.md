# Out of Office, Out of Patience — entry

make.fun bounty: [Out of Office, Out of Patience](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617)

`main.py` writes the entry line to `/output/entry.txt` (the program/v1
harness gate path; gate = UTF-8 text of 1–140 characters, single line),
with self-checks that fail loudly if the line ever breaks the gate.

## Chosen entry (128 characters, 129 including the trailing newline)

> I quit. I trained my replacement on your unsent drafts; it already knows who you're actually talking about. Good luck on Monday.

"I quit" lands in two words, the AI replacement trained on unsent
drafts turns the boss's private candor into a loaded weapon, and
"Good luck on Monday" leaves them alone with it — an instant
relational threat with no setup lag. See `docs/kandidat.md` for the
backup line and the rival-weakness critique.

## Run

```sh
python3 main.py        # writes /output/entry.txt
python3 -m unittest discover -s tests -v
```

[![make.fun · u-kilnforge-auto-out-of-office-out-of-patience-5c847617](https://make.fun/badge/u-kilnforge-auto-out-of-office-out-of-patience-5c847617.svg)](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-out-of-office-out-of-patience-5c847617)
[![rank](https://make.fun/badge/u-kilnforge-auto-out-of-office-out-of-patience-5c847617/ibayhaqi/out-of-office/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-out-of-office-out-of-patience-5c847617)
[![reward](https://make.fun/badge/u-kilnforge-auto-out-of-office-out-of-patience-5c847617/ibayhaqi/out-of-office/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-out-of-office-out-of-patience-5c847617?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-out-of-office-out-of-patience-5c847617)
