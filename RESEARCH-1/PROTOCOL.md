# RESEARCH-1: preregistered hypothesis search with a sealed historical evaluation

**Status: DRAFT rev5.** rev5 differs from the CEO-approved rev4 (`950582a7…`) only in the first sentence of §1.3 (the rebalance timing). It becomes binding only after:
1. the CEO approves this exact digest;
2. its sha256 is frozen in `PROTOCOL.FREEZE.json` and DECISIONS.md;
3. the artefacts listed in §8 are frozen.

After the freeze, only dated addenda without effect on decisions, data, counts or tests are allowed (§3.4).

| Role | Who |
|---|---|
| Protocol author | Opus-1 (Anthropic) |
| Independent draft reviewer | GPT-6.2 Astra (OpenAI). It reviewed draft 1 (sha256 `6cab03af…`) on 21.11.2026 with verdict `FREEZE_AFTER_CHANGES`, 15 blockers. It then re-checked rev2 (`14cf6658…`) the same day with verdict `FREEZE_AFTER_CHANGES`, 6 blockers (R01–R06). It checked rev3 (`c7978e72…`) with verdict `FREEZE_AFTER_CHANGES`: 1 blocker (C01) and 1 P2 (C02), both applied verbatim in rev4. All dispositions are in `DISPOSITION-ASTRA.md`. |
| Primary implementer | Hydrogen (Gemini), in isolated card folders |
| Engine and fixture reviewer | Sol (OpenAI), or Astra if Sol is unavailable |
| S0 attachments reviewer | GPT-6.2 Sol: two rounds on 21.11.2026. Dispositions are in `DISPOSITION-SOL-S0.md`, including the points where the CEO overruled the reviewer. |
| Independent implementer | Opus-1. It does not read the primary source until its own implementation is committed (§4.4). |
| H custodian | Opus-1, through an unattended ingestion script reviewed by the engine reviewer. It prints only hashes and technical status. Every privileged access is logged (§4.4). |
| S0 signatory | CEO |

## 0. Purpose, honest limits and allowed wording

The live V2-C test (`AUDIT-V2C/LIVE-PROTOCOL-V2C.md`) continues unchanged. Confirming a +0.10 R edge there would take on the order of 760 trades.

RESEARCH-1 asks a narrower question:

> Of a fixed, preregistered catalogue of 501 simple rule variants, does any variant selected on 2020–2024 data meet every gate on a sealed 2025–2026 historical evaluation period?

**Exposure (B01).** H is a historical period. It is *locked against new team access after registration*, but it is **not** an unseen sample:
- The team used BTC, ETH and SOL 1h data for 2023-11 → 2026-10 in `replay-v1`. That covers the end of T, all of V and all of H for these three contracts.
- The author of this protocol has read the V2-C audit, including its best months and parameter neighbourhood.
- F4 overlaps the subject of that earlier research.
- All models involved may know market-wide 2025–2026 events from training.

An exposure register (`EXPOSURE.md`) records, by person or model:
- date;
- instrument;
- period;
- prior use.

Unknowns are recorded as unknown.

H2 (§6) is therefore a **model-based historical test**, and H4 a **sensitivity check**. Independent prospective confirmation is reserved for paper trades that happen after a new forward protocol is frozen.

**Power (B15).** These numbers use independent normal R, σ = 1.30 and a true mean of +0.10 R. These are V2-C assumptions, not measured for the new families.

| Filter | n | Chance to pass at +0.10 R | Mean R needed for 80 % |
|---|---|---|---|
| H2, K = 1 | 200 | 28.9 % | +0.229 |
| H2, K = 2 | 200 | 19.2 % | +0.258 |
| H2, K = 3 | 200 | 14.9 % | +0.273 |

With clustering (4 trades per cluster, within-cluster correlation 0.25), 200 trades act like about 114 independent ones. That gives about 9.6 % for K = 3.

At n = 200 the illustrated 80 % H2 thresholds range from +0.229 to +0.273 R under independence. In the K = 3 cluster illustration they reach about +0.361 R. For comparison, at a true +0.25 R and K = 3, H2 power is about 72 % under independence and 47 % in the cluster illustration (R06).

Power for selection and all gates jointly is unknown. A pass at a small true effect is unlikely, and a non-pass is weak evidence against a small effect. The realised n and intervals are published, and no timescale is promised.

**Allowed wording of outcomes** (B15). Nothing else may be claimed:

| Outcome | Wording |
|---|---|
| K = 0 | "No variant met the registered T/V selection criteria. H was not opened." |
| K > 0, no pass | "None of K registered finalists met all historical evaluation criteria." Every gate result is listed, with insufficient activity, statistical uncertainty, cost or concentration failure and data or execution issues shown separately. |
| Pass | "Of 501 registered variants, K were selected on T/V and X met every gate on the historical evaluation period. The team had previously studied BTC, ETH and SOL during that period. Prospective validation is pending." |
| Not scorable | "inconclusive", with its cause. |

- All finalists are published together.
- Directional, annual and subset results are descriptive only.
- Never "a profitable strategy".

## 1. Data, periods and universe

### 1.1 Source

Binance USDⓈ-M public archives (data.binance.vision), each zip verified against its `.CHECKSUM`:
- hourly klines, including taker-buy quote volume;
- funding-rate history;
- the mark-price source named and pinned at S0 (§2.4).

**Historical contract listings include delisted contracts.**

### 1.2 Periods (B02)

| Name | Interval (half-open, UTC) |
|---|---|
| T | [2020-01-01 00:00, 2024-01-01 00:00) |
| V | [2024-01-01 00:00, 2025-01-01 00:00) |
| H | [2025-01-01 00:00, 2026-11-01 00:00) |

- **Start flat.** Each period starts flat with no pending orders.
- **Entries.** An entry is accepted only when its decision and its fill both belong to the scored period. An order for an open at or beyond the right boundary is cancelled.
- **Final close.** At the final in-period close, remaining positions are settled at that close, after in-bar protection, with adverse exit slippage and the exit fee.
  - No price or funding settlement from the next period is used.
  - The administrative close is assigned to the final in-period bar, week and month.
  - Forced exits are recorded separately.
- **Isolation.** Every T and V statistic is computed from its own isolated period.
- **Right boundary (R07).** At the right boundary, the final bar's protection and the administrative close are processed before stopping.
  - Funding, opening gaps and new orders timestamped at that boundary are not processed for the ending period.
  - The final close is attributed to the ending bar for all grouping.
- **Pre-period inputs (R07).** These may initialise indicators, point-in-time membership and trailing funding history. Positions, orders and P&L are never carried across periods.

### 1.3 Universe, point in time (B03)

At the start t of the first UTC hour of each month, up to 20 USDT perpetuals are selected using only information available at or before t. That means bars whose close time is ≤ t, the same convention as decisions at a close in §2.1. The selection applies to decisions at closes ≥ t. (rev5, Sol S0-R2 S04)

A contract is eligible if all of these hold:
- the contract is active;
- its listing date is ≤ 2022-12-31;
- at least 30 days have passed since listing;
- the preceding UTC calendar month of hourly quote volume is complete.

Eligible contracts are ranked by that month's summed quote volume, descending. Ties go by immutable contract id, ascending. If fewer than 20 qualify, fewer are kept.

**How membership works:**
- Membership controls **new entries** until the next rebalance.
- Existing positions keep their protection until their scheduled exit or a documented exchange settlement.
- Ties, exclusions and data coverage go into a dated membership manifest.
- An executable exit is never inferred from the last archived bar.
- An instrument is never replaced because of later coverage.

**Data gaps:**
- During a gap, new decisions that need the missing observations are suppressed.
- If an open trade cannot be priced or settled from the frozen sources, that variant-period is marked **data-inconclusive** and disclosed.

H memberships are computed only inside S4.

## 2. Simulation rules (all families)

### 2.1 Bars and timing (B08)

- Hourly bar [t, t+1h) is labelled by its open. Its close becomes available at t+1h.
- A decision at a close fills at the consecutive next bar's open. This assumes zero latency.
- A missing bar is never bridged as a "next open".

### 2.2 Order of events at a boundary

1. Settle funding for positions open immediately before the timestamp.
2. Handle existing positions: an opening gap through protection first, then scheduled time or signal exits.
3. Fill pending entries.

### 2.3 Fills

- In-bar protection is evaluated from the entry bar.
- An opening gap that crosses a level fills at that open. Otherwise a touched level fills at the level.
- If both stop and take could be reached after the open, the stop is assumed.
- Adverse fractional slippage s applies to every reference fill: buy × (1 + s), sell × (1 − s).
- Fee f is charged on the absolute filled notional on each side.

| Scenario | f | s |
|---|---|---|
| Base | 0.0005 | 0.0003 |
| Stress | 0.001 | 0.0006 |

For the stress run, the entire state machine is replayed with the stress values, recomputing fills, risks, exits and BUSY. Actual funding rates stay unchanged, and both trade counts are reported.

Both scenarios are **fixed small-order execution scenarios** (N01). Hourly bars cannot show spread, depth, latency, fee tier or capacity. No executable-size, capacity or historical fee-tier claim is made.

### 2.4 Risk, R and funding

- **Quantity.** Each USDT-linear leg uses unit quantity.
- **Levels.** The initial stop and any take are set from the slipped entry fill and the last decision-time ATR, and are then held fixed. A zero or invalid risk is skipped with a reason.
- **R.**
  - D = |entry fill − initial stop|.
  - R = [side × (exit fill − entry fill) − fees + funding cash flows] / D, with side = +1 for long and −1 for short.
- **Funding.**
  - At each actual settlement, book −side × settlement mark price × realised funding rate per unit.
  - The mark source and its timestamp convention are identified at S0, and the input files are pinned at S1.
  - If a required settlement input is unavailable, that variant-period is data-inconclusive. A zero rate is never imputed.
- **Time exits.** A hold of h hourly bars exits at the open h hours after entry, unless protection fired earlier.

### 2.5 ATR

ATR is 1h Wilder ATR(24):
- **True range:** max(H − L, |H − prevClose|, |L − prevClose|).
- **Seed:** the mean of the first 24 valid true ranges that have a prior close.
- **Update:** ATR = (23 × previous ATR + TR) / 24.
- **History:** initialised from the frozen history since listing and reset after a gap. Full contiguous windows are required.

Binary64 operation order and reference fixtures are frozen.

### 2.6 Positions and BUSY

**One position per (variant, symbol).**
- **Side filter (R01).** The catalogue side filter is applied before an entry is queued. Only F1–F4 have a `both` variant. F6 uses its single catalogue side.
- For F1–F4, `both` is **one two-sided state machine** with no hedging. Simultaneous contrary entries are rejected, logged and skipped.
- **Busy rule (R02).** For F1–F4 and F6, a symbol that is busy at the decision close does not queue a new entry, even when an exit is due at the next open. F5 has its own rebalance rule (§3.2).
- BUSY counts otherwise actionable leg signals.

## 3. Preregistered catalogue (N = 501, fixed)

### 3.1 Catalogue index (B06)

Every parameter tuple has a permanent index 1–501:
- families in table order F1 → F6;
- values in the printed order;
- the rightmost parameter varies fastest.

The full ordered catalogue is frozen at S0 as `CATALOGUE.csv`.

| Family | Grid (printed order) | Count |
|---|---|---|
| F1 Breakout | L ∈ {24, 72, 168}; stop ∈ {1.5, 2.5} ATR; take ∈ {3, 5} ATR; time stop ∈ {48, 168} bars; side ∈ {long, short, both} | 72 |
| F2 Mean reversion | L ∈ {24, 72, 168}; z0 ∈ {2.0, 2.5, 3.0}; time stop ∈ {24, 72} bars; stop ∈ {1.5, 2.5} ATR; side ∈ {long, short, both} | 108 |
| F3 Funding extremes | q ∈ {0.90, 0.95, 0.99}; hold ∈ {8, 24, 72} h; stop ∈ {1.5, 2.5, 3.5} ATR; side ∈ {long, short, both} | 81 |
| F4 Taker flow | W ∈ {4, 12, 24}; θ ∈ {0.55, 0.60}; v ∈ {1.25, 2.0}; breakout ∈ {yes, no}; take ∈ {3, 5} ATR; side ∈ {long, short, both}; fixed: stop 2.5 ATR, time stop 120 bars | 144 |
| F5 Cross-sectional | L ∈ {24, 72, 168} h; k ∈ {2, 4}; stop ∈ {2.5, 4} ATR; mode ∈ {long-short, long-only, short-only}; sign ∈ {momentum, reversal} | 72 |
| F6 Time of day | h ∈ {0, 4, 8, 12, 16, 20}; hold ∈ {1, 4} h; side ∈ {long, short}; fixed: stop 2.5 ATR | 24 |

### 3.2 Family semantics (B09, B10, B11)

**F1.** Long when the close is strictly above the highest high of the L preceding complete bars. Short when the close is strictly below their lowest low. The signal bar is excluded from the extremes.

**F2.**
- z = (close − SMA_L) / SD_L, where the window includes the current close and SD is the population SD (divisor L).
- No z-based order is issued while z is undefined.
- Entry: z ≤ −z0 → long, z ≥ z0 → short.
- Exit for a long: queued on z_prev < 0 and z_now ≥ 0. Exit for a short: z_prev > 0 and z_now ≤ 0. Adjacent defined z values are required.
- The exit fills at the next open (§2). Intrabar protection that has already triggered takes precedence.

**F3.**
- **History.** Each contract's actual settlement event stream is used, with a full verified trailing interval [τ − 90 days, τ) that excludes the current event.
- **Percentile.** For m prior settlements, p = (number below the current rate + 0.5 × number equal) / m, at published precision.
- **Direction (R01).** Short for p ≥ q, long for p ≤ 1 − q, no signal otherwise. The thresholds are inclusive.
- **Skips.** Incomplete history, missing fields and m = 0 are skipped. Each event is processed once.
- **Decision.** The first eligible decision close is strictly later than both the settlement and the documented availability of the final rate. If several events first become available at the same close, only the latest settlement is used and the others are logged.
- **Entry and hold.** Entry is at the next open. The triggering settlement is never credited to the new position. The hold is measured from the actual entry.
- **No availability evidence.** If point-in-time availability cannot be established for the source, F3 is data-inconclusive for that period. This is registered without changing the catalogue and without refilling a finalist slot.

**F4.**
- Taker share = Σ(taker-buy quote volume) / Σ(quote volume) over the W completed bars ending at the signal bar. The denominator must be positive.
- Long if share ≥ θ, short if share ≤ 1 − θ.
- **Volume condition:** the W-bar quote-volume sum ≥ v × the mean of the seven W-bar sums ending at the same UTC hour on each of the preceding 7 days.
- **Breakout** (when the grid says yes): F1's strict comparison over the 12 preceding bars, in the trade direction.

**F5.**
- **Ranking.** At each 00:00 UTC decision, use the completed closes C(t) and C(t − L h). Eligible current members are ranked by C(t) / C(t − L h) − 1, descending, then by contract id, ascending. A complete L-hour window and a valid ATR are required.
- **Skip.** The rebalance is skipped if fewer than 2k names qualify.
- **Selection.** The first k and last k of this single ordering are disjoint.
  - Momentum buys the top and sells the bottom; reversal sells the top and buys the bottom.
  - Long-only and short-only keep the corresponding side after the sign is applied.
- **Entry.** At the open immediately after the decision close.
- **Legs.** Each executed leg has its own fixed ATR stop from the entry timeframe, a 24-hour expiry and unit R weight.
- **Order at a rebalance (R02).** All 24-hour exits due at this rebalance execute before new entries. An otherwise eligible leg is queued if its previous position expires at this rebalance; that exit is processed before the entry.
- **Busy and stopped legs.** A still-busy leg is skipped without promoting a substitute. A stopped leg is not replaced before the next daily rebalance.

**F6.**
- h is the UTC hour of the intended entry open. The order is queued from the immediately preceding close, using calendar time alone.
- The time exit is at the open hold hours after entry, unless the 2.5 ATR stop fired earlier.

### 3.3 Not allowed

- Adding families.
- Adding or removing variants.
- Changing values, semantics, or the selection and analysis *specifications* after S0.

**Freeze points (R03).**
- The analytical specifications are frozen at S0.
- The executable bundle is frozen at the end of S2.
- After that, §4.3 applies only to documented implementation faults against the unchanged specification.

### 3.4 Changes after S0 (B04)

- Administrative addenda may not affect decisions, data, counts or tests.
- Any change to the search is a **new labelled study**, with prior access disclosed.

## 4. Process, isolation and registry

### 4.1 Development (B07)

- The engine and all families are developed and reviewed on **synthetic fixtures only**.
- Before any real-data scoring, these are frozen:
  - the engine;
  - the metric code;
  - the numerical environment;
  - the data manifests.
- T is then released for S3a only. Its complete output and the V shortlist are frozen before V is released to the scoring job.
- **The implementer has no interactive access to V.** V scoring is run by Opus-1 with the frozen bundle.
- **S3a (R03).** In S3a, Hydrogen runs the frozen bundle **offline, with no network**, in an isolated workspace that contains T only. The T output and the shortlist are sealed before S3b.
- **V stays out (R03).** Only Opus-1's scoring job receives V. During selection, V inputs and outputs are kept outside Hydrogen's workspace. That includes the ledger metrics.

### 4.2 Run ledger `ledger.jsonl` (B07)

**Every real-data invocation is registered before launch.** This includes:
- subsets;
- diagnostics;
- independent runs.

Start and terminal events are appended. Each event has:
- an immutable run id, purpose and parent id;
- inputs and config;
- the code hash and period;
- the status;
- metrics or the failure reason;
- output hashes.

A started run without a terminal event stays visible. Supersession is an appended link. The complete ledger is published.

### 4.3 Fault handling (B07)

For a demonstrated implementation fault, record:
- the counterexample;
- a blinded review;
- the affected code paths;
- the exposures.

| When the fault is found | What happens |
|---|---|
| Before V access | Every dependent variant and selection step is rerun, across all families when the code is shared. Old records are kept. |
| After V inspection, if the change could affect results | The revised selection is exploratory, and the registered run is closed as inconclusive. |
| After H access, if the fault affects the outcome | Confirmatory use of this H ends. |

### 4.4 Custody and independent implementation (B13)

- **S1 ingestion.** An unattended ingestion script:
  - verifies the archive checksums;
  - seals the H inputs, the listing metadata, the coverage rules and the manifest under `holdout/`.
- **What others see.** Designers, the implementer and the reporting reviewers see only receipt hashes and technical success. Every privileged access is logged in `holdout/ACCESS.log`.
- **Only pre-S4 read of H.** S1 automated checksum ingestion is the only read of H before S4, and it exposes only receipts.
- **Meaning of "H access" (C02).** In §§4.3, 5.3 and 6.2, "H access" or "opening" means unsealing for evaluation, or disclosing H observations or results. The receipt-only S1 ingestion is logged separately.
- **Independent implementation (R04).** After S3b and before S4, the independent implementer commits its implementation, built from the frozen specification and the synthetic fixtures.
  - Until that commit, the V scoring job shows Opus-1 only the permitted selection summaries. The primary source and its detailed traces are withheld.
  - Both implementations must then pass T/V parity before H is released.
- **Frozen before S4 (R04).** The hashes of these are frozen and verified:
  - both executables and their dependencies;
  - the selection ledger;
  - K;
  - the scenarios;
  - the index files;
  - the comparator;
  - the output contract.

  S4 executes those exact bundles once.

### 4.5 Lookahead fixture suite (B14, gate before S3)

The suite is deterministic and uses synthetic data:
- raw bars;
- listing snapshots;
- exchange events;
- timestamped funding inputs.

**Method.**
1. For each truncated prefix, rebuild membership, ranks, indicators, cash flows and state.
2. Rebuild again after mutating only the strictly future inputs.
3. Compare the full event trace up to the cutoff, allowing only fields observable at that instant.

No period-end liquidation is invented at a test cutoff.

**Required cases:**
- open before high/low;
- simultaneous stop and take;
- a gap through a stop;
- a missing hour;
- all three real period boundaries;
- funding at entry and at exit;
- late funding publication;
- an F2 zero crossing;
- F5 ties and a delisting;
- BUSY together with a scheduled exit;
- a **negative control** with a deliberately future-dependent signal, which must be detected.

The hashes of the fixtures, cutoffs, expected traces and results are published. Any unexplained difference blocks S3. The independent implementation must pass the same fixtures for its finalist families before S4.

## 5. Selection (mechanical)

### 5.1 Estimand and uncertainty (B05)

- **Estimand.** Pooled base-cost net R per closed trade. Each trade is assigned to the UTC ISO year-week of its exit.
- **Weekly vectors.** For every calendar week that intersects the period, keep the joint vector over all symbols: total R S_w and count n_w.
  - Empty weeks are kept as (0, 0).
  - Verified empty weeks are distinguished from missing data.
- **Mean.** m = ΣS_w / Σn_w.
- **T ranking.** SE = √(W/(W − 1) × Σ(S_w − m n_w)²) / Σn_w, where W is the number of calendar weeks. An undefined or zero SE makes the variant ineligible for ranking.
- **V and H intervals: circular block bootstrap.**
  - Sample runs of **4 consecutive whole calendar-week vectors**. Block starts are drawn independently and uniformly with replacement, concatenated to W weeks, and the last block is truncated.
  - For each resample, m* is computed from the resampled totals.
  - B = 99,999 draws per period, with identical indices across candidates.
  - **Index files** are generated before T scoring:
    - V uses `random.Random(501)` and H uses `random.Random(502)`, each calling `randrange(W)` for each block start;
    - the exact interpreter version is frozen;
    - both index-file hashes are published before S3.
- **Lower limit (one-sided, basic).** LB = m − q, where q is the ⌈(1 − α)B⌉-th smallest value of (m* − m).
  - **Requirements:** a positive total count, a nonzero between-week residual variance and a defined ratio in every draw. Otherwise V is ineligible or H2 is inconclusive.
- **Diagnostics only:** the number of active weeks, the largest weekly count share, and the limits for block lengths 1 and 8.
- **Calibration.** Inference is approximate under weak dependence. The frozen procedure is calibrated on prespecified synthetic clustered nulls before S3, and the measured rejection rates are published.

### 5.2 S3a: train (B06)

A variant is eligible on T if all of these hold:
- n_T ≥ 150 base-run trades;
- mean R_T > 0 at base costs;
- mean R_T > 0 at stress costs;
- a defined rank.

Within each family, eligible variants are sorted by descending full-precision t = m / SE, and the first 10 are kept. The kept variants are merged, sorted again by the same t, and the first 40 are kept. Exact ties are broken by ascending catalogue index.

### 5.3 S3b: validation (B06)

On V, a variant is eligible if all of these hold:
- **n_V ≥ 110** base-run trades;
- a defined base lower bound > 0 at α = 0.10;
- a defined stress mean > 0.

n_V ≥ 110 means that, at an unchanged rate, the expected n_H is about 200 (669 days of H against 366 days of V).

**Data-inconclusive (R05).** A required scenario that is data-inconclusive makes the variant ineligible at that T/V stage, even if partial metrics are finite. A verified absence of signals is distinct from unavailable required data.

Eligible variants are sorted by descending unrounded LB, then by catalogue index. The list is scanned once, accepting the first variant from each new family, until three are accepted or the list ends.

**Frozen before any H access:**
- the full ranking;
- every exclusion reason;
- the finalist ids;
- **K**.

Neither H trade counts nor H coverage may change this list.

### 5.4 No Deflated Sharpe Ratio (N02)

Instead, the following are published:
- **the full T catalogue:** eligibility, n, mean R, clustered SE, rank and exclusions;
- **all scored V outcomes.**

T/V ranks and V intervals are selection statistics, not confirmatory tests.

## 6. Historical evaluation gate (S4, run once)

### 6.1 Release (B13)

A single batch is authorised for all K finalists and all required H scenarios.

**An automated comparator checks, between the two implementations:**
- signals, BUSY and skip reasons;
- trade counts;
- contract id, side, entry and exit timestamps, and reasons — all exactly;
- prices, fees, funding and per-trade R — each pair of finite values within 1e−10 × max(1, |a|, |b|);
- rankings and all gate booleans;
- **every published field and interval (R04)**, under the frozen exact or numeric rules, including identical missing-value status.

Only on agreement is the complete report released, all at once.

**The run is recorded as inconclusive** on any of these:
- a mismatch;
- interrupted access after H is unsealed;
- a defect that affects the outcome.

H traces are not exposed for repair and retry. A future test needs a fresh evaluation period.

### 6.2 Levels (B04)

| K | One-sided H2 level |
|---|---|
| 1 | 0.05 |
| 2 | 0.025 |
| 3 | 0.05/3 |

- This denominator stays for every finalist, including one with insufficient data or trades.
- **For K = 0, H is not opened**, and its access history is registered for any future study.
- No substitution, no best-split claim and no repeated look are allowed.

### 6.3 Gates

**Data-inconclusive on H (R05).** Each affected gate is marked inconclusive, the cause is reported and no pass is awarded. K stays frozen, and the finalist is not replaced.

A finalist passes only if **all** of these hold:

| Gate | Condition |
|---|---|
| H1 | n_H ≥ 200 base-run trades. This is an activity screen. |
| H2 | LB(mean R_H) > 0 at the level in §6.2, full universe, base costs. **This is the sole formal statistical test.** |
| H3 | Mean R_H > 0 under the stress scenario. |
| H4 (B11) | Remove BTC, ETH and SOL from each frozen membership *before* signals, ranking, occupancy and trades. No replacements. Replay from flat at base costs with the same rules. At least one valid closed trade and a positive pooled mean R are required. An empty subset makes the gate inconclusive. For every H4 replay, publish n, symbols and active weeks (R08); for F5, also the number of distinct rebalance timestamps. H4 is a sign check, not independent evidence. |
| H5 (B12) | On all full-universe base-cost H trades, G = total signed net R must be > 0. For each contract, and separately for each UTC calendar month of exit, signed net R ÷ G must be ≤ 0.40, without rounding. Losses stay in both G and the group sums. Publish both maxima, their groups, counts by symbol and by month, and the largest rebalance-day share. |

**Always reported:**
- LONG and SHORT separately and together;
- the BUSY share;
- 2025 and 2026 separately;
- forced period-end exits;
- **for each finalist and scenario (N01, R08):**
  - within each trade: gross P&L at reference prices, adverse-fill cost relative to those references, fees, funding and net P&L, each divided by the same initial risk, with slippage deducted exactly once;
  - trades per active day and median holding time;
  - cost R per trade by family and symbol;
  - F2 and F6 turnover flagged.

## 7. Plan

| Step | Who | What |
|---|---|---|
| S0 | CEO | Approve this digest. Freeze the protocol, `CATALOGUE.csv`, the mark-source convention and `EXPOSURE.md`. |
| S1 | Opus-1 (custodian script) | Download and verify the data. Build the T/V memberships. Seal H. Generate and publish the bootstrap index files. |
| S2 | Hydrogen; engine reviewer | Engine and families on synthetic fixtures. Lookahead suite (§4.5). Null calibration (§5.1). Freeze the executable bundle. |
| S3a | Hydrogen (frozen bundle, offline, T only) | Score all 501 variants on T. Seal the output and the shortlist. |
| S3b | Opus-1 (frozen bundle) | Score the shortlist on V. Freeze the finalists and K. |
| S3c | Opus-1 (independent implementer) | Commit the independent implementation (§4.4). Pass T/V parity. Freeze both bundles and the S4 artefacts. |
| S4 | Opus-1 | A single H batch with both bundles and the comparator (§6.1). |
| S5 | Opus-1, reviewed by the engine reviewer | Final report, in the wording of §0. |

Expected duration: about 5–6 weeks. Synthetic-first development (B07) makes S2 longer than in draft 1.

A passing finalist goes to forward paper trading under a new protocol written before it starts.

## 8. Freeze (N03)

`PROTOCOL.FREEZE.json` records:
- the reviewed digests (`6cab03af…` draft 1, `14cf6658…` rev2, `c7978e72…` rev3), the CEO-approved rev4 (`950582a7…`) and the final digest;
- the hashes of the S0 attachments (R09): the ordered catalogue `CATALOGUE.csv`, the exposure register `EXPOSURE.md`, and the mark-source and timestamp specification;
- the author, the independent draft reviewer, the engine reviewer, the H custodian and the S0 signatory, by name or model and role;
- the disposition of every blocking finding (`DISPOSITION-ASTRA.md`);
- who reviewed the amended text, and who approved this exact digest before any scoring.

A draft review is distinct from S0 approval.

The live V2-C test and its protocol are not affected.

## Addenda

(none)

### Addendum 1: 21.11.2026, administrative

**Frozen text.** The frozen rev5 text is the first 30 342 bytes of this file, with sha256 `3c0d3a91e6690ce03669231196513e3417ab2387d3d1f5d5e64491e72da86624` (see `PROTOCOL.FREEZE.json`). It is unchanged.

**Change.** The S1 ingestion script review (§4.4, "reviewed by the engine reviewer") is done by **Gemini 4 Neon (Google)** instead of Sol or Astra.
- **Reason:** Sol's limits are exhausted for about four hours, and Astra's remaining limit is low.
- **Decided by:** the CEO in chat: "Давай лучше ревью неон проведет".
- **Vendor check:** the script's author is Opus-1 (Anthropic), so the review stays cross-vendor.

**Scope.**
- This applies to the S1 script review only. The engine and fixture reviewer for S2 and later is unchanged: Sol, or Astra if Sol is unavailable.
- Neon receives no market data. It receives only the script, the frozen protocol, SOURCE-SPEC and the freeze record.

**Effect.** This addendum has no effect on decisions, data, counts or tests (§3.4).
