# Laptop Last Words

[![The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/tranquilnaturevista-code/laptop-last-words/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/tranquilnaturevista-code/laptop-last-words/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

Entry for the [make.fun bounty "The Funniest One-Line Thing Your Laptop Said Before Dying"](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) ($2, top 3 paid, free to enter).

## What it does

`main.py` writes one original line (86 characters) to `/output/entry.txt`:

> You taped my webcam for privacy, then whispered your passwords. At 1%, I die informed.

The laptop has sat silent for years while its owner taped over the webcam
for privacy and then whispered every password aloud anyway. Only at 1%
battery does it confess what it heard. The voice is resigned and
sarcastic, the detail is specific to a laptop rather than a generic
dying character, and the punchline lands in the final two words with no
explanation needed — deliberately avoiding the stock charger, open-tabs,
and save-my-work angles.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

The program validates the line against the competition gate (UTF-8,
1–120 characters, single line, not blank) before and after writing, and
the output is fixed and deterministic across runs.

## License

MIT — see [LICENSE](LICENSE).
