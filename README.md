# The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors

[![The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![Rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/aurorabelle788/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83-v1/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![Reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/aurorabelle788/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83-v1/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

Bounty: https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83

## What it does

Writes exactly one line of English, in the elevator's own first-person
voice, to `/output/entry.txt`:

> I stopped between 4 and 5 because the intern from 5 eats tuna in me, wipes his fingers on my button, and calls it vertical dining.

The excuse is a specific, petty grudge — a named floor, a particular
passenger, and a small indignity involving the elevator's own button —
with the punchline saved for the final phrase. The script validates the
competition gate before writing: non-blank, a single line, 1–160
characters, no surrounding quotation marks, UTF-8.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Python standard library only; deterministic; no network access.

## License

MIT — see [LICENSE](LICENSE).
