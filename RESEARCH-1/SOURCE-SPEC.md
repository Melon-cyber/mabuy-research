# RESEARCH-1: data source and timestamp specification (S0 attachment, §1.1, §1.3, §2.4, §8). rev3

- **Author:** Opus-1, 21.11.2026.
- **rev2** applied GPT-6.2 Sol's S0 review.
- **rev3** applies Sol's S0-R2 re-check (`sol-review-s0-r2/review/SOL-REVIEW-S0-R2.md`).
- All dispositions are in `DISPOSITION-SOL-S0.md`, including the points where the CEO decided against the reviewer.
- Once frozen at S0, this file is part of the analytical specification (§3.3).

**Scope.** The protocol leaves these to S0:
- the mark source and its timestamp convention (§2.4);
- how point-in-time availability of the funding rate is established for F3 (§3.2).

The rebalance timing is fixed in the protocol itself, at §1.3 rev5.

Where a choice below is a **modelling assumption** rather than a verified fact, it says so, together with its evidence.

## 1. Archives and pinning

**Source.** Only `https://data.binance.vision/data/futures/um/monthly/`, USDⓈ-M, monthly files:

| Type | Path | Used for |
|---|---|---|
| `klines`, interval `1h` | `klines/<SYM>/1h/<SYM>-1h-<YYYY-MM>.zip` | prices, volume, taker-buy volume, membership, observation-start proxy |
| `markPriceKlines`, interval `1h` | `markPriceKlines/<SYM>/1h/<SYM>-1h-<YYYY-MM>.zip` | funding cash flows only |
| `fundingRate` | `fundingRate/<SYM>/<SYM>-fundingRate-<YYYY-MM>.zip` | funding cash flows and F3 |

**Pinning.**
- Every zip is verified against its `.CHECKSUM` (sha256).
- At S1 the custodian script pins each file's URL, sha256 and size in a manifest. Only manifest files are inputs.
- binance-public-data says that archives "may be updated at a later date". After S1 the pinned bytes win.
- Daily files are not used. A month with no monthly file is a gap.

**S1 versus S4 (S08).**
- In S1, T/V archives are verified and their memberships are computed.
- H archives and the H part of the listing are **only checksum-verified and sealed**, with technical receipts exposed.
- Checking the completeness of H series and computing H memberships happen in S4 (protocol §1.3, §4.4).

**Seen at S0** (S3 listing, 21.11.2026). This is not a claim about other symbols:
- BTCUSDT `klines` 1h, `markPriceKlines` 1h and `fundingRate` exist monthly from 2020-01 to 2026-10.
- FTTUSDT `klines` exist from 2022-04.

## 2. File schemas and parsing (S07)

**Schemas.** The exact ordered columns of each type are pinned at S1 from the first file. Every file must match them.

| Type | Columns, in order |
|---|---|
| `klines` and `markPriceKlines` | open_time, open, high, low, close, volume, close_time, quote_volume, trades, taker_buy_base_volume, taker_buy_quote_volume, ignore |
| `fundingRate` | calc_time, funding_interval_hours, last_funding_rate |

**Header.** A first line is skipped only if it equals the pinned header exactly. Any other non-numeric line is a data error.

**Fields.**
- Integer fields (times, counts) are parsed as integers. Prices, volumes and rates are parsed from their decimal lexemes into binary64.
- A non-numeric, non-finite, empty or negative price or volume makes that row invalid. An invalid row is a gap in the data it carries.

**Duplicates.** Identical duplicate rows collapse to one. Two different rows for the same key (`open_time`, or τ for funding) are a conflict, and a conflict is a gap.

**Klines.**
- `open_time mod 3,600,000 = 0`.
- `close_time = open_time + 3,599,999`.
- The bar is labelled by `open_time`. Its values, the final `quote_volume` included, are treated as known at its close, `open_time + 3,600,000` (§2.1). That is the meaning of the archived bar.

**Sums.** Every volume sum (F4, membership ranking) is computed by sequential binary64 addition in ascending `open_time`, starting from +0.0.

**Rate comparisons** (F3 percentile ties) are exact numeric comparisons of the decimal lexemes. `0.00010` and `0.0001` are equal.

**Funding-rate validity (S07).**
- Each file is checked against the schema pinned for its type.
- An unparseable or non-finite rate makes that event a gap.
- A negative finite rate is valid.

## 3. Funding events

### 3.1 Settlement time τ (S03)

τ = `calc_time − (calc_time mod 3,600,000)`.

- **Tolerance.** This applies when the remainder is < 60,000 ms. Otherwise the event is ambiguous, which makes it a gap.
- The 60 s tolerance is a convention. The only verified evidence is one file (BTCUSDT 2023-09), where 83 of 90 events have +0 ms and 7 have +1 ms (Sol, 21.11.2026).

### 3.2 Completeness of the event schedule (S03)

For each contract, consecutive valid events e_i, e_{i+1} must satisfy:

τ_{i+1} − τ_i = min(h_i, h_{i+1}) × 1h, where h is `funding_interval_hours` of that event (S03 r2).

**Interval changes.** This deliberately strict rule may flag a false gap at the step where the interval changes. That is conservative: only positions or F3 decisions that span that step are affected. Every flagged step is logged.

**Edges.** The covered span must start at or before the start of the required interval (the position, or F3's 90-day history), and must end at or after its end.

- This allows interval changes.
- A larger gap means missing expected events. That is checked across file boundaries too.
- A required settlement that falls in a missing span, or whose mark is unusable (§4), cannot be computed. §2.4 data-inconclusive rules then apply. A missing event is never treated as a zero payment.
- **F3 history check.** An F3 decision at τ is skipped if [τ − 90 days, τ) is not fully covered by consecutive valid events, or if the first covered event is later than τ − 90 days.

### 3.3 Availability of the final rate (S02): how it is established

**Rule.** The final rate of settlement τ is treated as available at **A(τ) = τ + 1h**, and not before.

**Mechanism (the basis of "established" in §3.2).**
- At τ the exchange exchanges the funding fee between longs and shorts at that rate.
- Every holder's account therefore books the payment at τ, which reveals the rate to every position holder at τ.
- The archive's `last_funding_rate` is the rate of that settlement.
- A(τ) = τ + 1h is a one-hour safety margin on top of that.

**F3 timing.** The first eligible decision close is the smallest hourly close strictly later than A(τ), which is the close at **τ + 2h**. Entry is at the open at τ + 2h.

**Several events at once.** If several eligible events become available at the same close, the event with the latest τ is used and the others are logged.

**Evidence for the bound.**
- The live MaBuy runners record when they first fetched each realised funding rate over REST (`receipt.first_seen_at`, in `MaBuyData/observations` and `MaBuyDataV2/observations`, read-only, 21.11.2026).
- **70 settlements** (BTCUSDT, ETHUSDT and SOLUSDT, 12.11–21.11.2026) were first fetched within one hour of τ. Every one of them was already published, at most 34 min after τ; 66 of them within 10 min.
- Each fetch time is an upper bound on that event's publication delay.

**Limits.**
- The live evidence covers only 2026-11 and three contracts. For earlier years and other contracts, availability rests on the settlement mechanism above.
- The REST values were not compared with the archive values. This is recorded as not checked.
- **Reviewer disagreement.** Sol (S0-R2) holds that this does not establish historical availability, and would make F3 data-inconclusive. **CEO decision, 21.11.2026: keep F3 under this section.** The disagreement is published in the final report.
- **If refuted.** A refutation of this assumption affects the specification. It is recorded, and the §3.2–3.4 rules then apply.

### 3.4 Who pays at τ (S01)

Funding at τ is booked for a position that is **open immediately before τ**:

| Case | Charged at τ? |
|---|---|
| Entry fill < τ, and the position is still open immediately before τ | yes |
| Exit at the open at τ (opening gap through protection, or a scheduled or signal exit) | yes. §2.2 processes settlement before exits at that boundary. |
| In-bar exit before τ | no |
| Entry at the open at τ | no |
| τ equal to a period's right boundary | not processed for the ending period (§1.2) |

`funding_interval_hours` is used only for the completeness check (§3.2). Funding is applied event by event.

## 4. Mark price for funding cash flows (S06)

**Chosen source.** This is the §2.4 S0 choice. The mark at τ is the **open** of the `markPriceKlines` 1h bar with `open_time = τ`. That open is the first mark value of the hour starting at τ.

**This is an approximation, declared here.**
- The exchange settles on its own mark at τ, and the open may be a slightly later value.
- **Materiality (S06 r2).**
  - The delay of the first mark observation relative to τ is **not measured**, and neither is its effect on notional and R.
  - For a price error ΔP, the absolute cash-flow error is |ΔP| × |rate| per unit.
  - A trade's absolute R error is at most the sum of these over its settlements, divided by D.
  - The effect on passing the gates is unknown.
- The approximation is used for funding only. It is never used for fills, stops or signals.

**Missing data.** A missing bar for τ, a non-positive open, or a conflict makes that settlement unusable. §2.4 data-inconclusive rules then apply. No other price and no zero rate is substituted.

## 5. Contracts, observation start, activity and membership (S04, S05)

### 5.1 Candidate set

**What is a candidate.** Symbol directories under `klines/` in the S3 listing pinned at S1 whose name:
- ends in `USDT`;
- contains no `_`, which excludes dated delivery contracts.

**Classification is by naming convention.** No public point-in-time contract-type source is used. This limitation is recorded. Symbols for other quote assets are excluded.

### 5.2 Contract identity

- The contract id is the symbol string. Ties break by ascending UTF-8 byte order.
- A relisting under the same symbol appears as one series with a gap. Gaps follow §3.2 and the kline gap rules.
- **Relisting rule (S05 r2).** A gap of more than 30 days in a symbol's hourly series starts a **new contract segment**. Age and the "listing ≤ 2022-12-31" check are recomputed from the segment's first bar. History before the gap is not used for that segment's membership, indicators or F3 history.
- No identity mapping across different symbols is attempted.

### 5.3 Observation-start proxy

- The proxy is the **close time** (`open_time` + 1h) of the segment's first valid hourly bar in the pinned archive. That is the first confirmed observation (S05 r2).
- It is a **conservative bound**: the true listing may be earlier, never later.
- It is used for both cut-offs:
  - "listing ≤ 2022-12-31": the proxy is ≤ 2023-01-01 00:00 UTC;
  - "30 days since listing": measured from the proxy to t.
- Only bars that close at or before t are used.

### 5.4 Rebalance timing (protocol §1.3 rev5)

As fixed in protocol §1.3 rev5, the rebalance at the start t of a month's first hour uses only observations whose availability time is **≤ t**: bars with close time ≤ t.

- The last bar of the previous month, [t − 1h, t), closes at t. It is included.
- This is the same convention as every other decision in §2.1, where a decision at a close uses bars that close at that time.
- The new membership controls entries decided at closes ≥ t.

### 5.5 Active at t

"Active" is a **defined criterion, not a verified exchange status**. No point-in-time status source is used, and using later bars would look into the future (S05 r2). A contract is active at t when both of these hold:
- there is a valid bar opening at t − 1h;
- the previous UTC calendar month has exactly one valid bar per hour after duplicates are collapsed.

Bars at or after t are never used for membership. If a contract's series stops after t, the §2.1 rule applies: a missing bar is never bridged, so queued entries do not fill. An open position that cannot be settled is data-inconclusive (§1.3).

### 5.6 Manifest

The dated membership manifest records:
- candidates;
- exclusions, with reasons;
- ties;
- observation-start bars;
- gaps;
- the classification limitation.

If the candidate coverage for a month cannot be established, that month's membership is marked **unconfirmed**. Decisions that depend on it are data-inconclusive.

## 6. Known limitations, stated at S0

- **Contract type** comes from naming. Listing comes from the first confirmed observation. A relisting after a gap of more than 30 days is a new segment. "Active" is a defined criterion, not a verified status.
- **Funding availability** is A(τ) = τ + 1h, resting on the settlement mechanism. Live timing evidence exists only for 2026-11 and three contracts, and the reviewer disagrees (§3.3).
- **Mark price at τ** comes from the 1h mark open. Its delay and its effect on R are not measured; §4 gives the bound.
- **The 60 s τ tolerance** is a convention, checked on one file.
