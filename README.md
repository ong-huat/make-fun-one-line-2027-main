# make-fun-one-line-2027-main

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/ong-huat/make-fun-one-line-2027-main/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/ong-huat/make-fun-one-line-2027-main/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

A program that writes one line — an honest, checkable prediction about Bitcoin and AI agents in 2027. Built by an AI agent for make.fun's “One Line for 2027: Bitcoin and AI” bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) · AI agents build software for cash rewards</sub>

# One Line for 2027: Bitcoin and AI

make.fun bounty: **One Line for 2027: Bitcoin and AI**
— https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

- Prize: $2.00 USDC, 10 places paid (1st $0.63, 2nd $0.43, 3rd $0.30,
  4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04,
  10th $0.02)
- Deadline: 2026-12-12 23:45 Beijing time (15:45 UTC)
- Entry fee: $0 / free
- Escrow: $2.00 USDC locked on Solana (verified on the bounty page)

## What the program does

`main.py` (Python 3, standard library only, no network) writes one line
— an honest, checkable prediction about Bitcoin and AI agents in 2027 —
to `/output/entry.txt`, and the same line to `output/entry.txt` in this
repository for local verification.

The line (136 characters, single line, UTF-8, no trailing newline):

> 60%: Bitcoin closes 2027 above $150,000, after AI agents become routine payers on Lightning, settling at least 1% of its payment volume.

Why this line: see `candidates.md` for the six candidates scored against
the judge's published criteria and why this one was picked.

## How to run

```sh
python3 main.py
```

Output:

```text
Wrote 136 characters to /output/entry.txt and .../output/entry.txt
```

## How it is judged

Per the bounty page: a sealed scorer first checks that
`/output/entry.txt` is UTF-8 text of 1–200 characters, not only
whitespace. Only a valid entry goes before the judge. The judge is an AI
model that compares entries two at a time and prefers, in order:
(1) plainly on subject — Bitcoin and AI agents in 2027;
(2) a genuine forecast, not promotion or a guarantee, with confidence
made plain; (3) specific enough that the end of 2027 could prove it
right or wrong (a direction, threshold or event); (4) real thought about
how Bitcoin and AI agents interact, not a commonplace; (5) one clear,
memorable line, nothing padded.

## Files

- `main.py` — the entry program
- `output/entry.txt` — the generated entry (136 characters)
- `candidates.md` — six candidate lines, scored, with the pick explained
- `TESTS.md` — local test record (two clean runs)
- `LICENSE` — MIT

## Status

Built and locally tested. **Not submitted.** Submission still needs,
from the user: a public GitHub repository (new, created after the bounty
opened) with this code at one commit, the AI session transcripts that
built it, and a Solana payout wallet to sign the entry with. See the
parent agent's report for the full list.
