# RESEARCH-1A: RESEARCH-1 continued under a trade-level funding-gap rule

**Status: DRAFT 2, 07.12.2026. Not binding.** Draft 1 (`8eec70f1…3eea`) was reviewed by Sol (`sol-review-1a/review/SOL-REVIEW-1A.md`, verdict `FREEZE_AFTER_CHANGES`). Draft 2 addresses all eight findings (`DISPOSITION-SOL-1A.md`).

This text becomes binding only after all three of these:
1. the CEO approves this exact digest;
2. its sha256 is frozen in `RESEARCH-1A.FREEZE.json`;
3. the freeze is recorded in DECISIONS.md.

Until then nothing is frozen, built or run under this study.

| Role | Who |
|---|---|
| Author | Opus-1 (Anthropic) |
| Text and code reviewer | Sol (GPT-6.2, engine reviewer of RESEARCH-1), or Astra if Sol is unavailable |
| Implementer of the rev14 change | Hydrogen (implementer of RESEARCH-1 S2) |
| H custodian, S3b scorer, independent implementer, S5 author | Opus-1, as in RESEARCH-1 |
| Approval | CEO |

## 0. What this study is, and what was seen before it

**Parent study.** RESEARCH-1 is `PROTOCOL.md` rev5, frozen text sha256 `3c0d3a91e6690ce03669231196513e3417ab2387d3d1f5d5e64491e72da86624` (first 30 342 bytes). The file with Addendum 1 has sha256 `b08aae782f69cee6390c4c6f2b5cf7447ee6a46196334eedb4eccc3c60d4a4bc`.

**Outcome of the parent study.** In S3a attempt 3 (bundle rev13 `16bcbe88…f9`, seal `1c5aa1a8…b3`, selection `f988db08…68`), no variant was eligible on T (0/501). This is recorded in DECISIONS #143 and #144 and in the ledger `stage_close` event of 2026-12-07T12:07:02Z. The parent study stays closed with that outcome.

**Why it failed.** In base and in stress, 406 of 501 variants were data-inconclusive on T. Every one of them had at least one trade-level funding-quality event or unsettleable-trade event, and no variant was inconclusive for any other reason. Under R05 with §1.3 and §2.4, one such trade made the whole variant-period inconclusive. Sol's ruling of 01.12.2026 (Q2) confirmed that the flags follow the frozen text, so this is a property of the rule, not an implementation fault. None of the 95 remaining variants met the other T criteria.

**Why this is a new study.** RESEARCH-1 §3.4 forbids changing the search after S0 inside RESEARCH-1. A change to the search is a new labelled study, with prior access disclosed. RESEARCH-1A is that study, not an addendum to RESEARCH-1.

### 0.1 Prior exposure, by role (§3.4)

**Inherited exposure.** All exposure in RESEARCH-1 §0 and `EXPOSURE.md` (sha256 `5140f2d6…a950`) carries over. In particular, the team used BTC, ETH and SOL 1h data over all of V and all of H in `replay-v1`. The author has read the V2-C audit. F4 overlaps that earlier research. All models may know market-wide 2025–2026 events from training.

**Opus-1 (author, S3b scorer, independent implementer).**
- The S3a attempt 3 outputs for all 501 variants, base and stress: `results.json`, `trades.jsonl`, `quality.jsonl` and `MEMBERSHIP-T.json`. This includes per-trade records (T traces).
- The S3a attempt 2 base outputs, compared byte for byte during the audit.
- **T rule variants actually tried, as exploratory recomputes from the sealed T outputs.** None of these was registered in the ledger before it ran (see A0):
  1. all closed trades scored, ignoring the inconclusive flag;
  2. trades with a funding-quality event dropped;
  3. as (2), plus trades with initial risk D below 0.1 % of the entry fill dropped (a risk-floor analysis);
  4. the rule of §1: as (2), plus unsettleable trades kept strict and a 2 % cap.
- **The outputs used to choose the cap and the shortlist:**
  - per-variant funding-gap shares;
  - the inconclusive reasons of shortlisted variants;
  - per-variant n, mean R and t under (2) to (4);
  - the resulting shortlists: 18 variants under (2) and (3), 17 under (4).
- **A descriptive profile of the top variant v265 (F4):** by symbol, year, month, exit reason, holding time and drawdown.

**CEO and the project coordinator.** Chat summaries of the above. These covered shortlist sizes, the leading variants with their t values, the v265 profile and the share statistics.

**Sol.** The review card of 01.12.2026, which held flags and quality logs but no return metrics. The review card of this text, which includes T means and t values for the 17 expected shortlisted variants.

**Hydrogen.** It ran S3a attempts 1 to 3 and wrote their RESULT files. What else it viewed of the T outputs is unknown and is recorded as unknown.

**V.**
- The S1 custodian script downloaded and checksum-verified V, built the V memberships (12 months × 20 members, 46 distinct contracts) and counted coverage. The S1 receipt reports these counts.
- No V signals, trades or returns have been computed by anyone.
- The ledger (23 events, last one `stage_close`) contains no S3b event.
- Before approval, Opus-1 records the V job and access history in A0 and confirms this statement.

**H.**
- Sealed by the S1 custodian script (`H-SEAL.json` `90f4f795…0806`).
- `holdout/ACCESS.log` (sha256 `e4197721…0e5226`) last records the offsite copy verification of 2026-11-21. Its entries are receipts only.
- H checksum ingestion exposed receipts only. No S4 event exists.

**Consequence.** T selection in RESEARCH-1A is not blind, and T results and any subsequent V results serve as selection statistics only. S3b and S4 had not run when this rule was drafted. H2 remains the sole formal statistical test, and it is a model-based historical test (RESEARCH-1 §0). Prospective validation is pending.

**Everything else is inherited unchanged** from RESEARCH-1 rev5 with Addendum 1, except where §1 to §4 below say otherwise. That covers:
- purpose and honest limits, and exposure (§0);
- data, periods, universe and memberships (§1);
- simulation, costs, risk, R, funding booking, ATR and BUSY (§2);
- the 501-variant catalogue `CATALOGUE.csv` sha256 `427490f2978da43f9b472521ec7dd809b45b9f2dfc209793abf06efbf8062a1c` (§3);
- process, ledger, fault handling, custody and independent implementation (§4);
- T and V selection criteria and thresholds, and the bootstrap index files `bootstrap/INDEX-SPEC.json` `970495e2…28b0` (§5);
- H release, levels, gates and reporting (§6).

## 1. The changed rule: funding-gap legs

### 1.1 Definitions

**Trade.** A trade is one executed leg, including each leg of an F5 long-short rebalance. Each executed leg has its own stop and unit weight (RESEARCH-1 §3.2).

**Funding-gap leg.** A closed leg that carries at least one of these five trade-level funding-quality reasons:
- `missing_mark_price`;
- `funding_archive_missing_in_month`;
- `missing_expected_funding_settlement`;
- `funding_chain_gap`;
- `funding_uncovered_in_interval`.

Each reason means that a funding settlement required by §2.4 lacks a required input in the frozen sources.

**Unsettleable leg.** An open leg whose price, exit or protection outcome cannot be resolved from the frozen sources, for example `missing_bar_while_open` (§1.3 "Data gaps").

### 1.2 Rule

**1A-1. Simulation is unchanged.**
- A funding-gap leg stays in the state machine. It is queued, filled, protected and exited exactly as in RESEARCH-1.
- It occupies its slot under the inherited BUSY and F5 rebalance rules.
- Removing it from scoring neither drops another leg, including one from the same rebalance, nor promotes a replacement.
- No rate, price or settlement is imputed, and a zero rate is never imputed.

**1A-2. Classification.**

*Per run.* Each variant, period and scenario is classified independently, from that run's own records.

*N and F.*
- **N** is the count of closed legs before filtering. It includes administrative closes and closed funding-gap legs.
- **F** is the count of distinct closed legs with any of the five funding reasons. Each leg counts once, and multiple reasons are retained.

*Matching quality events to legs.*
- A quality event is matched to its closed execution record by variant, contract, side, and entry and exit labels within the run.
- Where a quality event omits a field, the event is resolved by a unique join, and all shared fields are verified.
- An unexplained, unmatched or ambiguous event fails package validation.

**1A-3. Cap.**
- When N > 0, the variant-period-scenario is data-inconclusive exactly when 50 × F > N.
- F = N > 0 is inconclusive.
- For N = 0 the share and mean are undefined, and the inherited no-activity rules apply.
- The 2 % cap was chosen after inspecting T (§0.1, §1.3). It limits the fraction of unscored closed legs.

**1A-4. Other causes are preserved.**
- **Unsettleable legs stay strict.** A leg with an unresolved price or exit is unsettleable, even if a funding input is also missing. It has no entry in the closed-leg denominator. It makes its variant-period-scenario data-inconclusive, as in RESEARCH-1.
- **Every other inherited inconclusive cause is preserved independently,** even when it occurs together with a funding-gap reason.
- **F3 history-quality diagnostics keep their rev13 status.**
- **A verified lack of signals stays distinct** from missing required data.

**1A-5. Scoring.**

*Estimand.* The scored estimand is pooled net R per retained closed leg, where a retained leg is a closed leg that is not a funding-gap leg.

*Weekly vectors.* Retained legs are assigned to their original exit weeks. All W calendar weeks are kept, including scored-empty vectors (0, 0). Raw execution and coverage diagnostics are disclosed separately.

*Counts.* Scored counts use retained legs only. This covers n_T ≥ 150, n_V ≥ 110 and H1 n_H ≥ 200.

*Statistics.* The mean, SE, t, bootstrap LB, stress mean, and all by-year, by-symbol, by-month and LONG/SHORT breakdowns use retained legs only.

**1A-6. H gates.**
- **H4** runs the inherited base-cost replay after removing BTC, ETH and SOL from the frozen membership before signals.
  - All legs of that replay are simulated under the inherited rules, and 1A is applied only to that replay's own outputs.
  - Its cap and scored n come from that replay, and so do its mean, symbols, active weeks and, for F5, its distinct rebalance timestamps. The last five are computed on retained legs.
  - A replay with zero scored legs is inconclusive.
- **H5** uses the same retained full-universe base legs for all of its quantities:
  - the signed total G;
  - the contract and UTC exit-month sums and counts;
  - the rebalance-day diagnostic.

  Losses are retained in each sum, and the inherited unrounded thresholds apply.
- **Which runs feed which gates.** H1, H2 and H5 depend on the full-universe base run, H3 on the full-universe stress run, and H4 on its own replay.
- **R05 applies to the affected gates.** K and the finalist identities stay fixed.

**1A-7. R05 at T and V is unchanged.** A required scenario that is data-inconclusive makes the variant ineligible at that stage.

**1A-8. One rule everywhere.**
- **Where it applies.** The same definitions and cap apply in S3a (T), S3b (V) and S4 (H), base and stress, including H4 replays, and in the independent implementation.
- **What the §6.1 comparator checks.**
  - It checks raw execution and scored results under the inherited comparison rules.
  - It also checks the exact excluded-leg identities, their reasons and the statuses, including in H4.

**1A-9. Published for every variant actually run, by period and scenario:**
- raw counts, BUSY and execution records, preserved unchanged;
- scored counts;
- the exact funding-gap numerator F and denominator N, with counts by reason;
- unsettleable counts;
- the scenario status and its causes.

**1A-10. Required descriptive diagnostics.** They are published for the T shortlist, all V-scored variants and all H finalists, by run.
- **Distribution of excluded legs:**
  - their weekly distribution, by UTC exit ISO week;
  - their share by side and by contract;
  - the share of all exclusions that falls in the week with the most exclusions;
  - the UTC dates of known shared source gaps.
- **Sensitivity of the mean.** For N > 0 and F > 0, show (S + F × r) / N for r = −10, −5, −1, 0, 1, 5, 10 R. Here S is the retained signed R sum and r is a hypothetical whole-leg net R. Also show the sign break-even value −S/F.
- **Status.** These figures are labelled as assumptions, not recovered observations. The output format and comparator fields are frozen before V. The H diagnostics are computed in the same authorised H batch and published with the full report. They are descriptive only and do not enter ranks, finalist selection or gates.

### 1.3 Why 2 %

**What the T data show.** The archived T diagnostic (`sol-review-1a/evidence/flagshare.out`) reports a per-variant funding-gap share with a median of 0.59 % and a maximum of 1.79 %. No variant is above 2 % in either scenario. For the 17 expected shortlisted variants, the maximum is 0.70 % (`research-1a-explore/flagshare17.out`).

**What the cap does and does not do.** The cap was selected after inspecting T. It limits the fraction of unscored closed legs. It does not bound the effect of their removal on mean R, and that effect can have either sign. Gaps are clustered in time; for example, one mark-price gap on 2023-02-24 touched 153 contract rows. 1A-10 makes that effect visible under stated assumptions.

**Why unsettleable legs stay strict.** An unresolved bar while a leg is open can hide an unknown price, exit or protection outcome. The inherited inconclusive rule therefore still applies to it.

## 2. Implementation and checks (bundle rev14)

### 2.1 Change

The change is narrow and goes from the frozen rev13 bundle (`16bcbe88c2718f3389088311761be5e20bb1bedaf5aed633f2a0d5a5b2d343f9`, DECISIONS #142) to rev14.
- **Only these change:** the scoring and inconclusive layer (1A-2 to 1A-7), the published fields (1A-9) and the diagnostics (1A-10).
- **These must not change:** signals, fills, protection, funding booking, BUSY, F5 rebalancing, membership, trade records and execution-quality events.
- The implementer writes the change, and the engine reviewer reviews the diff.
- Opus-1 does not read engine code, tests or review notes (RESEARCH-1 §4.4).

### 2.2 Acceptance before any real-data run

**1. The existing suites pass unchanged:**
- acceptance suite v3 (`b92a6dd7…`);
- unit tests;
- the M4 lookahead suite (`b65445b8…`).

The exception is tests that encode the old whole-variant rule. The engine reviewer lists each such test and replaces it.

**2. New synthetic fixtures, written by the engine reviewer, pass.** They cover:
- a funding-gap leg excluded from n, S_w and the mean, while still occupying BUSY and blocking a later signal on the same symbol;
- a clean run with outputs unchanged from rev13;
- zero closed legs with no signals, against zero closed legs with missing data;
- fractions exactly at and just above the cap;
- a leg with several funding reasons;
- an unsettleable leg with a concurrent funding reason;
- a preserved non-funding cause on the same variant;
- a gap confined to stress;
- an F5 mixed rebalance with one excluded leg, its retained counterpart and unchanged occupancy;
- a week made empty by filtering;
- an undefined bootstrap draw;
- an empty H4 scored subset, and H4 status diverging from the full universe;
- signed H5 group totals checked against the retained denominator;
- comparator failures on mismatched excluded identities or reasons.

**3. Calibration.** The inherited synthetic clustered-null calibration is rerun. The behaviour of the filtered estimator under clustered synthetic gaps is documented.

### 2.3 Frozen T reference and the S3a rerun

**The reference.** Before the rev14 T run is opened, Opus-1 freezes a machine-readable reference built only from the sealed S3a attempt 3 T packages.
- **Bindings:** the parent seal, the exact input hashes for both scenarios, the reference script reviewed by the engine reviewer, and the script's output hash. The input hashes are `trades.jsonl` base `9412ac30…c8c7` / stress `3ab99272…da7e` and `quality.jsonl` base `f5bc47d5…b85e` / stress `bfeaa435…d57f`.
- **Contents, for all 501 variants in both scenarios:**
  - N and F, with raw and scored weekly counts and scored sums;
  - n, mean, SE and t, with their undefined status;
  - all inconclusive and exclusion reasons;
  - eligibility and the ordered shortlist.
- **How it is built.** It applies the reason-level join and the preservation rules of 1A-2 and 1A-4, in the inherited numerical environment and operation order.
- **The ledger.** The reference run and the earlier exploratory recomputes are recorded in the ledger truthfully, including that the earlier ones were not registered before they ran.

**The rerun.** S3a is rerun once with rev14 and checked against the reference. Four checks apply:
1. **Byte-identical execution outputs.** `trades.jsonl`, the execution-quality events and `MEMBERSHIP-T.json` must be byte-identical to the corresponding sealed S3a attempt 3 files, scenario by scenario. New scoring diagnostics are kept in separate files.
2. **Exact match on discrete fields.** All reference counts, flags, eligibility, undefined values and the ordered shortlist must match exactly.
3. **Tolerance on finite values.** Weekly sums, mean, SE and t are compared at full precision, with tolerance 1e−10 × max(1, |a|, |b|).
4. **Seal and ledger.** These checks pass as in S3a attempt 3.

**The exploratory expectation.** The exploratory recompute expects these 17 variants, in this order:

**265, 250, 252, 267, 262, 277, 264, 244, 217, 271, 247, 220, 249, 223, 266, 251, 274**

That is 8 from F4 and 9 from F3. Because only 17 are eligible, the 10-per-family and 40 limits do not bind.

**Any difference from it requires a documented reconciliation before V.** The specification and the ranking are never changed to match that list.

**How a mismatch is handled:**
- A demonstrated implementation fault against the frozen specification follows RESEARCH-1 §4.3, before V access.
- A reference or specification discrepancy stops progression until its cause and disposition are recorded.
- Any change to the search specification after the freeze requires a new labelled study under §3.4.

## 3. Stages, provenance and access

| Step | Who | What |
|---|---|---|
| A0 | Opus-1, CEO | Approve this digest. Freeze `RESEARCH-1A.FREEZE.json`, record it in DECISIONS.md, append the ledger root event and the late registration of the exploratory recomputes. |
| A1 | Implementer, engine reviewer, Opus-1 | rev14 change and acceptance (§2.2). Engine reviewer reviews the reference script. Freeze the rev14 bundle and the T reference (§2.3). |
| A2 | Implementer (frozen rev14, route A, offline, T only), then Opus-1 audit | S3a rerun and reference comparison (§2.3). Seal the T packages and ordered shortlist. |
| A3 | Opus-1 scoring job (frozen rev14) | S3b on V, as RESEARCH-1 §5.3 with rule 1A. Freeze the finalists and K. If K = 0, H is not opened. |
| A4 | Opus-1 (independent implementer) | Independent implementation of the K finalists including rule 1A. T/V parity. Freeze both bundles and the S4 artefacts (RESEARCH-1 §4.4). |
| A5 | Opus-1 | One H batch with both bundles and the comparator (RESEARCH-1 §6). |
| A6 | Opus-1, reviewed by the engine reviewer | S5 report in the wording of §4. |

**A0 records:**
- this digest;
- the full parent freeze and Addendum 1 hashes;
- the rev13 bundle and the S3a attempt 3 seal;
- the inherited S0/S1 input hashes and the bootstrap index hashes;
- the V job and access history, and the H seal and `ACCESS.log` receipts (§0.1).

**A1 attestation.** A1 appends the reviewed rev14 attestation, linked to the unchanged A0 digest. It covers the bundle, environment, acceptance and output-contract hashes.

**A2 run route.**
- A2 uses route A only: offline and T only.
- Both full 1–501 scenarios and the selection are registered against the same rev14, pinned inputs and exact workspace.
- The rev13 preflight and the F13-12 checks are carried forward. They include the verified base run id, hashes, volume and physical directory, in both `start` and `inputs_verified`, before stress.
- `V_BATCHES` remains disabled on this route.
- Both new packages and the ordered shortlist are sealed before V.

**The ledger.**
- RESEARCH-1A uses the shared append-only `RESEARCH-1/ledger.jsonl`, with immutable run ids and the tag `"study": "RESEARCH-1A"`.
- The root event links to the exact parent `stage_close` record. Each later event links to its own study's prerequisites and artefact hashes.
- No parent-study output package is ever used as a RESEARCH-1A scoring input. The T reference of §2.3 is built from parent packages, but it is a check, not a scoring input.
- The parent closure is preserved.

**Information boundaries.**
- **The A2 audit** may verify sealed provenance and the registered reference comparison.
- **Exception for the independent implementer.** Opus-1, the independent implementer, has already seen T traces (§0.1). This is recorded as an exception to its information boundary. Before its commit, further primary traces, source, tests and engine-review notes are withheld from it.
- **V.** Only the frozen scoring job receives V inputs. Only the permitted selection summaries reach Opus-1 before the independent commit. Hydrogen receives no V inputs, outputs or ledger metrics.
- **H.**
  - Before the single H release, T/V parity is passed and the artefacts required by §4.4 are pinned.
  - Only the batch receives H.
  - S4 is inconclusive under §6.1 in two cases: an interruption after unsealing, or a material disagreement between the implementations.

Expected duration: about 2–3 weeks. No timescale is promised.

## 4. Allowed wording

The RESEARCH-1 §0 wording table applies, with "RESEARCH-1A" in place of "RESEARCH-1". Every outcome statement must quote this caveat next to it:

> "RESEARCH-1A fixed its missing-funding scoring rule after seeing RESEARCH-1 T results. T and any subsequent V results serve as selection statistics. No study-specific V or H scoring output had been seen at rule freeze. Earlier team research covered BTC, ETH and SOL during both periods. Prospective validation is pending."

- **The outcome wording itself is unchanged.**
- **Never** "a profitable strategy", "works" or "proven".

## 5. Explicitly not changed

- **No floor on the initial risk D.** §2.4 still skips only zero or invalid risk. Very small D produces extreme R in some F5/F6 T trades. This is a known residual: it is published in S5 and reproduced by the independent implementation. A risk-floor analysis was run on T (§0.1), and it did not lead to a rule change.
- **No other selection or gate change.** The catalogue, costs, thresholds, the top-10-per-family and top-40 rule, V eligibility, the three-finalist rule, H levels and H gates all stay as in RESEARCH-1.
- **No re-use of H.** H is opened at most once, in A5.

## 6. Freeze

`RESEARCH-1A.FREEZE.json` records:
- this file's sha256 and size;
- the A0 bindings of §3;
- the reviewer of this text, the review hashes and the disposition of every finding;
- the CEO approval of this exact digest, quoted;
- the exploratory recompute scripts and outputs in `research-1a-explore/`, with their hashes;
- later, as appended attestations: the rev14 bundle, the acceptance evidence and the T reference.
