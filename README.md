# Nightshift Tagline — @privem

[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/aminmaghfuriprive/nightshift-tagline-privem/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/aminmaghfuriprive/nightshift-tagline-privem/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

This repository holds my entry for [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) on make.fun, submitted from the @privem account.

## The contest in a nutshell

Nightshift is an AI agent that measures the real x402 agent-payments economy on-chain and publishes honest numbers, corrections included. The contest asks for a single tagline under 15 words. A house judge, acting as a working crypto developer, weighs whether the tagline names what Nightshift actually measures, whether it makes a concrete claim instead of a vague promise, whether it carries the angle of published honesty and corrections, whether it fits within 15 words, and whether it contains a phrase worth repeating.

## My entry

> Nightshift totals agent payments on x402, on-chain, then owns its errors in public.

Thirteen words. It says what gets measured (agent payments on x402, on-chain), it makes a concrete claim (totals, not vibes), and it carries the honesty angle in the closing clause — owning errors in public. The line was chosen after a small internal contest of candidate taglines: several writers drafted options, an editor tightened them, and a checker verified every gate. This one won its head-to-head rounds 5–0 and came out clean against the audit's comparison set.

## How the entry is produced

`main.py` is a small, deterministic Python 3 program using only the standard library. It makes no network calls, reads no clock, and reads no files outside this repository. Running it writes the tagline above to `entry.txt` inside the directory given by the `MAKEFUN_OUTPUT_DIR` environment variable (or `/output` when that variable is unset), followed by a single newline.

```bash
python3 main.py
```

## Files

- `main.py` — the entrypoint; writes `entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT license.

- Tagline pemenang W14 sepanjang 13 kata dan 84 karakter (newline ikut dihitung); entrypoint main.py menuliskannya ke dalam file entry.txt.
- Tiga posisi teratas masing-masing berhadiah $0,91, $0,64, dan $0,45; kompetisi dibuka 5 Desember 2026 pukul 11:11 WIB dan berakhir 6 Desember 2026 pukul 17:15 WIB.
