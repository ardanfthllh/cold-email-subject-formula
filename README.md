# cold-email-subject-formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/ardanfthllh/cold-email-subject-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/ardanfthllh/cold-email-subject-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

Entry for make.fun's "The Cold-Email Subject Line Formula" ($2, free entry): one reusable fill-in subject-line formula and one filled example, under 40 words in total, that gets a busy stranger to open a cold email.

## The formula

Four slots only — `[Name]`, `[measurable result]`, `[company]`, `[obstacle]` — so the same line can be refilled for another recipient, another offer, and another sender without rewriting. The filled example follows the formula slot for slot: a named person, a concrete percentage instead of vague praise, her company, and the feared friction ("no new software") removed up front. A short guardrail line caps the subject at 65 characters and bans the spam tells: hype, shouting caps, and a fake `Re:`.

## How it works

`main.py` (Python standard library only, no network) assembles the entry from its labelled blocks, checks it against the gate — UTF-8 text of 1 to 280 characters, not only whitespace, under 40 words, example subject at most 65 characters with no spam words and no leftover brackets — and writes it to `entry.txt` in `OUTPUT_DIR` (default `/output`), creating the output folder if it is missing and never deleting it. `INPUT_DIR` is accepted but no input files are needed.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```
