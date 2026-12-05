# Nightshift Tagline — @privem

[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/aminmaghfuriprive/nightshift-tagline-privem/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/aminmaghfuriprive/nightshift-tagline-privem/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for the [Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) on make.fun — a one-line tagline for Nightshift, the public ledger for x402 agent payments.

## The tagline

> Nightshift tracks who paid whom in x402 agent payments on-chain, fixes it in public.

Fourteen words. It says what Nightshift does (tracks who paid whom in x402 agent payments, on-chain) and how it does it (in public — the fix happens where everyone can see it). The second clause turns transparency from a feature into the product's promise.

## How it works

`main.py` is a small standard-library-only script. It holds the tagline as a single constant, reads the output directory from the `MAKEFUN_OUTPUT_DIR` environment variable (defaulting to `/output`), creates that directory if needed, and writes the tagline to `entry.txt` inside it. Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

The resulting `entry.txt` holds the 84-character tagline with no trailing newline, so the file is 84 bytes in total.

- The tagline runs 14 words and 84 characters, and main.py writes it to entry.txt: "Nightshift tracks who paid whom in x402 agent payments on-chain, fixes it in public."
- The contest pays three places — $0.91, $0.64, and $0.45 — and runs from 5 Dec 2026 11:11 WIB to a 6 Dec 2026 17:15 WIB deadline.
