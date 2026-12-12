# Backup lines — One Line for 2027: Bitcoin and AI

Main line (already built, in this directory — do not duplicate it):

> 60%: Bitcoin closes 2027 above $150,000, after AI agents become routine payers on Lightning, settling at least 1% of its payment volume.
> — 136 characters. Scored 24/25 in `candidates.md`.

Main line's known weakness: the second half — AI agents settling "at
least 1% of Lightning payment volume" — is hard to attribute to AI
agents from public data, so the judge may dock it on verifiability.

The two backups below were designed to be clearly different from the
main line, from each other, and from the earlier candidates B–F in
`candidates.md` (fund holdings, on-chain transaction share, exchange
accounts, "largest buyer class", unaudited micropayment totals). Each
has its own program in a separate directory so it can be submitted
independently (up to 5 submissions per person per day).

Judge's criteria, in the order given on the bounty page:
1. On subject: an honest prediction about Bitcoin and AI agents in 2027.
2. Genuine forecast, not promotion or a guarantee, confidence made plain.
3. Specific enough that the end of 2027 could prove it right or wrong.
4. Real thought about how Bitcoin and AI agents interact, not a commonplace.
5. One clear, memorable line, nothing padded.

Scores are 1–5 per criterion (5 = strongest).

## Alt 1 — fully verifiable (137 characters)

> 50%: Bitcoin closes 2027 above $180,000, and Coinbase, Stripe, or Block ships a public AI-agent Bitcoin payments product before year-end.

Directory: `../one-line-2027-alt1/` (`main.py`, `output/entry.txt`,
`README.md`, `TESTS.md`).

Idea: fix the main line's verifiability weakness head-on. Both halves
are binary facts checkable at the end of 2027 from public sources — the
31 Dec 2027 closing price from public market data, and whether one of
three *named* companies shipped a public AI-agent Bitcoin payments
product, from public product announcements. The price bar ($180,000
close) is also deliberately higher than the main line's ($150,000
close), so this is a different price bet, not a rewording.

| Criterion | Score | Note |
|---|---:|---|
| 1. On subject | 5 | Bitcoin + AI agents + 2027, all explicit. |
| 2. Genuine, hedged | 5 | "50%" is plain and honest for a two-part AND claim; no hype words. |
| 3. Specific / checkable | 5 | Strongest of the three lines here: both halves are binary and public — price close, and a named-company product launch. |
| 4. Real thought on interaction | 4 | Agents paying with Bitcoin via a shipped product is a real interaction, but the claim is about a product launch (a company decision) rather than observed agent behaviour. |
| 5. Clear, memorable | 4 | Tight, but the three-company list makes it slightly list-like. |
| **Total** | **23** | |

How it complements the main line: it covers the exact criterion the
main line is weakest on, and its higher price bar diversifies the price
bet. If the judge rewards verifiability, this is the line that wins;
if it rewards mechanism novelty, the main line does.

Biggest risk: the three-company "or" can read as hedging — the judge
may see "Coinbase, Stripe, or Block" as a vagueness trick, the same
flaw that sank candidate D's "three major exchanges" (naming the
companies is much tighter, but the shape is similar). Second risk: the
AND of two uncertain events makes the joint claim less likely to come
true, and 50% may look optimistic for a conjunction — a judge that
notices this may dock honesty.

## Alt 2 — different mechanism (101 characters)

> 30%: Bitcoin trades above $200,000 in 2027, and an AI-agent-authored BIP is merged into Bitcoin Core.

Directory: `../one-line-2027-alt2/` (`main.py`, `output/entry.txt`,
`README.md`, `TESTS.md`).

Idea: change the interaction completely. The main line is about agents
*paying* on Lightning; this one is about agents *building* Bitcoin
itself — an AI-agent-authored BIP merged into Bitcoin Core. The price
leg is also a different bet: an intra-year high above $200,000, not a
year-end close. Deliberately not "first AI-agent-authored BIP", to
avoid an unprovable firstness claim.

| Criterion | Score | Note |
|---|---:|---|
| 1. On subject | 5 | Bitcoin + AI agents + 2027, all explicit. |
| 2. Genuine, hedged | 4 | "30%" is honest for a hard two-part claim, but a low number can read as a weak, lottery-ticket forecast next to 50–70% lines. |
| 3. Specific / checkable | 4 | Price leg is fully checkable from public price history; the BIP merge is binary in a public repo — but "AI-agent-authored" depends on the author disclosing AI authorship, and proving that *no* such BIP merged would mean checking the authorship of every merged BIP. |
| 4. Real thought on interaction | 5 | Most distinctive mechanism of the three lines: agents as protocol contributors, not users or holders. |
| 5. Clear, memorable | 5 | Shortest of the three (101 chars), one clean sentence; a BIP merge plus $200,000 sticks in the memory. |
| **Total** | **23** | |

How it complements the main line: it covers a different corner of the
judge's taste entirely — protocol contribution instead of payments, and
an intra-year high instead of a year-end close. If the judge rewards
novelty of mechanism, this is the strongest of the three; it also
hedges the main line's Lightning-attribution problem by abandoning
Lightning altogether.

Biggest risk: BIP merges are slow and rare — Bitcoin Core merges only
a handful of BIPs a year, and maintainers may not accept an
AI-authored one in 2027 at all, so the event leg may simply not happen;
and authorship attribution is fuzzy (no registry; an AI-authored BIP
merged without disclosure would not count, and a disclosed one could be
dismissed as merely AI-assisted). If the judge sees the event as
implausible or unverifiable, this line loses badly. Second risk: the
30% confidence may be read as the line not really believing itself.

## Summary

| Line | Chars | Total | Best at | Worst at |
|---|---:|---:|---|---|
| Main | 136 | 24 | Mechanism (Lightning payers) | Verifiability of the 1% share |
| Alt 1 | 137 | 23 | Verifiability (both halves binary/public) | "Or" across three companies reads as hedging; product launch is a corporate decision |
| Alt 2 | 101 | 23 | Mechanism novelty (agents build the protocol) | BIP merges are rare; authorship attribution is fuzzy; 30% reads weak |

Neither backup beats the main line on total score — they diversify it.
Submitting all three (within the 5-per-day limit) covers three different
ways the judge might lean: mechanism, verifiability, or novelty.

## Status

Both backups built and locally tested (two clean runs each, byte-identical
output — see each directory's `TESTS.md`). **Not submitted.** Submission
still needs, from the user: a public GitHub repository (new, created
after the bounty opened) with the code at one commit, the AI session
transcripts that built it, and a Solana payout wallet to sign entries
with.
