# RESEARCH-1A: outcome

> **RESEARCH-1A: inconclusive.** The finalist was never confirmed or rejected. Its results on the evaluation period were not opened.

Required caveats, quoted from RESEARCH-1A §4 and Amendment 1 §4:

> "RESEARCH-1A fixed its missing-funding scoring rule after seeing RESEARCH-1 T results. T and any subsequent V results serve as selection statistics. No study-specific V or H scoring output had been seen at rule freeze. Earlier team research covered BTC, ETH and SOL during both periods. Prospective validation is pending."

> "The first S4 attempt stopped after H was unsealed, before any H result was computed, because of an engine path-handling defect. One outcome-blind rerun was authorised by protocol amendment, a deviation from the single-access rule."

This page is an English summary. The original reports are in Russian: [S5 report](RESEARCH-1/S5-REPORT-1A.md) and [addendum 1](RESEARCH-1/S5-REPORT-1A-ADDENDUM-1.md).

## What happened

| Stage | Period | Outcome |
|---|---|---|
| Selection, step 1 | T, 2020–2023 | 17 of 501 variants were eligible: 9 in F3 (funding extremes) and 8 in F4 (taker flow) |
| Selection, step 2 | V, 2024 | 4 variants met the criteria, all in F4: 267, 271, 266 and 264. At most one per family may advance, so there was one finalist, **variant 267** |
| Evaluation, attempt 1 | H, 2025-01 – 2026-10 | Stopped by the engine before any trade was computed |
| Evaluation, attempt 2 | H | Ran to the end, but the two implementations disagreed in 15 reported fields, so nothing was released |

Variant 267 is `F4:W=4,theta=0.55,v=1.25,breakout=yes,take_atr=5,side=both`. On V it had 503 scored trades and a lower bound of 0.1076 R. That figure is what it was **selected on**. It is not a test result and does not show that the variant works.

## Why attempt 1 stopped

The engine accepted an empty path prefix in its preflight check and then treated the same empty prefix as a missing field in the real run. No H trade, metric or gate had been computed. The protocol allowed H to be opened only once, so the run was recorded as inconclusive.

This could have been caught beforehand by running the same command form on V, which was not done.

## Why attempt 2 was allowed, and why it also failed

Allowing one rerun was a direct deviation from the protocol. It was written down as [Amendment 1](RESEARCH-1/RESEARCH-1A-AMENDMENT-1.md) (in Russian) before the rerun, and an outside model checked that nobody had seen an H outcome.

In the rerun, the two implementations agreed on every trade in all three scenarios. They also agreed on every decision field. They disagreed on 15 diagnostic fields, five per scenario: the engine's gate report had left two trades with missing mark prices out of its raw counts.

The protocol says that a mismatch in any published field makes the run inconclusive. Two reviewers, asked separately and without seeing the decisions, both judged the mismatch material. The gate decisions on H therefore remain unopened, and nothing is said about what they would have shown.

## What follows

- Variant 267 is a variant that passed selection and has not been confirmed.
- H can no longer be used for confirmation.
- A new test needs new data and a new protocol, which is [RESEARCH-1B](RESEARCH-1B/RESEARCH-1B.md).
