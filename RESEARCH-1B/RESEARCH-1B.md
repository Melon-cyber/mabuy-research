# RESEARCH-1B: confirmation of RESEARCH-1A finalist 267 on a fresh period P

**Status: DRAFT 11, 12.12.2026. Not binding.**
- Draft 1 (`758e01ca…`) was reviewed by Sol (`sol-review-1b/review/SOL-REVIEW-1B.md`, `9de41755…`, verdict `FREEZE_AFTER_CHANGES`).
- Draft 2 addressed every finding (`sol-review-1b/DISPOSITION-SOL-1B.md`). Sol's re-check R2 (`SOL-REVIEW-1B-R2.md`, `ee42fb75…`) accepted the P index and the protocol changes, with two refinements (D1, B4) and collector findings.
- Draft 3 addressed R2 (`sol-review-1b/DISPOSITION-SOL-1B-R2.md`). Sol's R3 (`SOL-REVIEW-1B-R3.md`, `e24e353f…`) closed D1 and asked to refine B4 and the collector.
- Draft 4 addressed R3 (`sol-review-1b/DISPOSITION-SOL-1B-R3.md`). Sol's R4 (`SOL-REVIEW-1B-R4.md`, `24e058b3…`) accepted the November re-verification order and listed every remaining item in its §4.
- Draft 5 closed that list (`sol-review-1b/DISPOSITION-SOL-1B-R4.md`). Draft 6 closed the two remaining R5 items (`SOL-REVIEW-1B-R5.md`, `c8ce42a5…`). Draft 7 closed the R6 recovery item (`SOL-REVIEW-1B-R6.md`, `15273820…`). Draft 8 closed the single R7 blocker (`SOL-REVIEW-1B-R7.md`, `333f38d1…`); Sol's R8 (`7fb42358…`) gave `FREEZE` for the custody.
- Draft 9 recorded the CEO decisions of 12.12.2026 on D1–D3 (§5; D3 changed at the CEO's request) and made Astra the reviewer (CEO, 12.12.2026). Astra's B0 review (`astra-review-1b/review/ASTRA-REVIEW-1B.md`, `e0958875…`, `FREEZE_AFTER_CHANGES`) asked for five changes.
- Draft 10 made them (`astra-review-1b/DISPOSITION-ASTRA-1B.md`). Astra's R2 (`ASTRA-REVIEW-1B-R2.md`, `efbcb1a6…`) closed four and left one blocker in §2.4.
- Draft 11 closes it (`astra-review-1b/DISPOSITION-ASTRA-1B-R2.md`).

This text becomes binding only after all three of these:
1. Astra re-checks it;
2. the CEO approves the exact digest and decisions D1–D3;
3. its sha256 is frozen in `RESEARCH-1B.FREEZE.json`, and the freeze is recorded in DECISIONS.md and the ledger.

Until then, nothing is built or run under this study **except the custody of P** (§3), which the CEO approved on 10.12.2026.

| Role | Who |
|---|---|
| Author, P custodian, independent implementer, S5 author | Opus-1 (Anthropic) |
| Text and code reviewer | Astra (CEO, 12.12.2026). Sol reviewed drafts 1–8 and the custody (R1–R8). |
| Engine implementer | Hydrogen |
| Approval | CEO |

## 0. What this study is, and what was seen before it

**Parent.** RESEARCH-1A (`RESEARCH-1/RESEARCH-1A.md`, amendment 1) closed **inconclusive**:
- attempt 1 was interrupted after H was unsealed (DECISIONS #150);
- the rerun hit a PROTOCOL §6.1 mismatch in published gate-report fields. The engine's `gates_s4b` lost two `missing_mark_price` funding-gap trades from its raw counts.

The H gate decisions were never opened (#153, `S5-REPORT-1A-ADDENDUM-1.md`).

**What is tested.** Variant 267 of RESEARCH-1A, `F4:W=4,theta=0.55,v=1.25,breakout=yes,take_atr=5,side=both`. It passed selection on T and V and was never confirmed. There is no new search and no new selection.

**Why a new study.** It has a new evaluation period, a new bootstrap index and an engine fix. H is retired for confirmation (PROTOCOL §6.1, RESEARCH-1A §5, #153).

### 0.1 Prior exposure

| Data | Seen before this freeze |
|---|---|
| T, V | Fully. They are selection statistics, as in RESEARCH-1A. |
| H (2025-01 – 2026-10) | **The finalist's outcome on H was seen by no one.** Opus-1, Sol and Astra saw comparator path names and A4-minus-engine differences on 15 diagnostic fields. Probes saw manifest structure and timestamp lengths. H gate decisions, metrics and trades were never opened. **Inherited contact:** earlier team research (`replay-v1`) used BTC, ETH and SOL market data that overlaps H. |
| P (2026-11 – 2027-04) | No one. P is collected unattended and sealed from 10.12.2026 (§3). `replay-v1` does not reach P. |

**Timing.** November 2026 precedes this registration. Its archives were published before 10.12.2026, and nobody opened them. H2 remains a model-based historical test, November included.

## 1. Period P and the test

### 1.1 Period P

PROTOCOL §1.2, including R07, applies to P in place of H. P is UTC **[2026-11-01 00:00, 2027-05-01 00:00)**.
- **Start.** P starts flat, with no pending orders. Entries are accepted only when both the decision and the fill are inside P.
- **Final hour.** In-bar protection is processed first. Then remaining positions are closed administratively at the final close, with adverse exit slippage and the exit fee. That close is assigned to the last April bar, its UTC month (2027-04) and its ISO week (2027-W17).
- **Right boundary.** Funding, opening gaps and new orders timestamped at 2027-05-01 00:00 are not processed. No settlement from after P is used.
- **Pre-period inputs.** The T, V and H months, in that order, under D2. They may initialise indicators (ATR from listing or the last gap), point-in-time membership (October 2026 for the November membership), listing age and relisting, and trailing funding. Positions, orders, BUSY and P&L are never carried in.
- **Synthetic check, before any P access.** Both boundaries, the year change 2026→2027 and empty weeks (B3).

### 1.2 Test, gates and reporting

- **Variant and level.** K = 1, the finalist is 267, α = 0.05 (PROTOCOL §6.2).
- **Rules from RESEARCH-1A, unchanged.** The F4 rules, costs, membership rule, rule 1A (funding-gap legs, 2 % cap), the base and stress scenarios, H4, R05, and 1A-6 to 1A-10.
- **Gates.** PROTOCOL §6.3 with RESEARCH-1A 1A-6, on P, with unchanged thresholds:
  - **H1.** n_P ≥ 200 **retained base legs after rule 1A**. About 250 (503 legs over 53 V weeks) is an orientation only, and the threshold stands. Failing H1 is a real, accepted risk.
  - **H2.** LB(mean R_P) > 0, base costs, full universe, using the index of §1.3. This is the sole formal test.
  - **H3.** Mean R_P > 0 under stress.
  - **H4.** BTC, ETH and SOL are removed before signals. The replay uses its own 1A outputs (1A-6).
  - **H5.** G = the signed total net R of the retained full-universe base legs, and G > 0 is required. Signed R ÷ G must be ≤ 0.40, unrounded, separately for every contract and for every **UTC exit month**, with losses kept in every sum. Both maxima, their groups, the leg counts and the rebalance-day diagnostic are published. With six months the month condition binds harder than on H; this is noted, not changed.
  - **R05.** It applies to each affected gate in its own scenario.
- **Always reported.** PROTOCOL §6.3 and the 1A-9/1A-10 diagnostics. The year split is **Nov–Dec 2026** and **Jan–Apr 2027**, descriptive only, with no gate.

### 1.3 Bootstrap index for P

- **Spec.** PROTOCOL §5.1, unchanged.
- **Weeks.** W = **27** UTC ISO weeks intersect P, 2026-W44 … 2027-W17. That includes the partial edge weeks and verified zero vectors. The full list is in the spec file.
- **Main index.** B = 99 999, L = 4, `random.Random(503)`, 7 calls of `randrange(27)` per draw. Stored as `uint16` little-endian, 1 399 986 bytes, with circular block wrap and truncation to W.
- **Generation (done).**
  - **Script:** `tools/make_p_index.py`, Python 3.13.14, the interpreter frozen for V/H. Version `f76f73a7…` generated the index; this is recorded in the spec. The current version `b4c64a8d…` differs only in that it verifies an existing spec and never rewrites it.
  - **Control.** In the same run it regenerated the frozen V (501) and H (502) indices from `RESEARCH-1/bootstrap/INDEX-SPEC.json`, and both sha256 values matched.
  - **Output:** `bootstrap/P-index.bin` sha256 `17e7a03c8397b3ae4a25bd29e4a1284d2c37f666bee24ecf094e0e7fd83116bd`, spec `bootstrap/P-INDEX-SPEC.json` (`39c093f6…`).
- **Diagnostics.** L = 1 and L = 8 use the same layout with seeds 5031 and 5038, and ⌈W/L⌉ calls per draw.
- **Fixed by the freeze.** The lower-bound formula and the inconclusive conditions are unchanged.
- **Calibration.** Calibration for W = 27 runs on the prespecified synthetic clustered nulls of PROTOCOL §5.1, before any P access. The rejection rates are published. They do not change the rule.

## 2. Engine, independent implementation, layout

### 2.1 Engine rev16

Rev16 is rev15 plus period P, the `gates_s4b` fix, and nothing else.

**P adaptation.** Hydrogen lists and changes every place where H is built in. Astra verifies the list against at least:
- `PERIOD_BOUNDS_MS` and `loader._LAST_H_MONTH`;
- listing boundaries;
- the `H-index.bin` bindings in S4a and S4b;
- trust and ledger bindings;
- the access guard;
- the membership file names;
- the period names in A4 and the comparators.

It also needs:
- an adapter for the P manifests;
- a test that any read of P is refused during T/V work and before admission.

**`gates_s4b` fix.**
- **Cause.** Package verification returns retained legs, and the gate re-classification then loses source legs and quality events.
- **Fix.** The gates receive the **full verified classification** of the run package. These must all come from it:
  - `n_closed_raw`, `funding_gap_count`, `funding_gap_reasons`, `weekly_n_raw`, `weekly_funding_gap_n`;
  - `funding_gap_cap_exceeded`;
  - the statuses and reasons.
- **Scoring is unchanged.** Retained legs still feed the estimates and are cross-checked against the verified package.

**Acceptance of rev16, before the freeze.** Through real inputs, verifier → `gates_s4b` → `compare_gates`, for base, stress and H4, the tests cover:
- exclusion of a `missing_mark_price` leg;
- exact weekly raw and retained counts, including a week emptied by exclusion;
- a funding-gap share of exactly 2 % and one above 2 %;
- R05;
- zero mismatches against A4.

The full T/V regression is then repeated.

### 2.2 A4 revision 8

Rev8 is rev7 plus period P (the same adaptation list). T/V parity and the V dry run are repeated with zero mismatches.

### 2.3 Data layout

- **Structure.** One archive root with a common non-empty prefix, `data/t/…`, `data/v/…`, `data/h/…`, `data/p/…`, read with `--strip-prefix data/`. This is the form that already passed on V.
- **H months (D2).** They reach `data/h/` by a registered copy that checks every sha256 against H-SEAL and writes its own provenance inventory.
- **Availability.** Every input must be available by its point-in-time cut-off. The cut-offs are fixed in the job.

### 2.4 Comparators, reference and release (D3)

- **Comparators.** As in RESEARCH-1A amendment 1, `compare_a4` runs three times (base, stress, H4) and `compare_gates` once. Both are in A4 rev8. `compare_gates` checks both gate reports against the gate reference and against each other, under the two tiers of D3.
- **Release order in B5.** Each step runs only if the one before it passed:
  1. **Run and seal.** The two implementations run, then `compare_a4` ×3, `gate_reference.py` and `compare_gates`. `compare_gates` writes the **full mismatch list** and seals it. The list gives every mismatching path, both values and the reference value, with absence shown as absent. Its sha256 is entered in the ledger, and nobody opens it before step 4. Until release, the batch tools show the operator only pass or fail per check, the number of mismatches, and sha256 of the outputs. They show no values, differences, sizes of result files or other trace of the outcome.
  2. **Failures.** Any package, decision or schema failure makes the run inconclusive, with no retry. D1 applies only to an interrupted attempt.
  3. **Blind cause check.** If only diagnostic mismatches remain, Opus-1 and Astra check the cause of every one independently, under PROTOCOL §4.3, before any decision is opened.
     - **What they see: the blind view only,** a second output of `compare_gates`. For each mismatch it gives:
       - the path template with the scenario, but with list indices, week numbers, contract names and map keys replaced by placeholders;
       - the kind of mismatch: value differs, key present on one side only, or type differs;
       - the safe signs: packages, decisions and schema passed.

       It gives no values, no reference values, no differences, signs or ratios, and no count or position that could hint at the outcome. For example, `block_1.total_n` and the sign of `breakeven_r` are not shown.
     - **How they decide.** Each finds the cause in the code of both implementations and reproduces it on synthetic data. Each answers `REPORTING_ONLY`, `POSSIBLE_EFFECT` or `CANNOT_DECIDE`. If the cause cannot be established blind, the answer is `CANNOT_DECIDE`.
     - **Outcome.** Any answer other than `REPORTING_ONLY` from either of them makes the run inconclusive, with no release and no retry. This rule is fixed now.
  4. **Release.** Only then is the full report released together with the sealed full mismatch list, whose hash is checked against the ledger. S5 publishes the outcome, that list, the cause analysis and the verified values.
- **Access boundaries.** The RESEARCH-1A §3 information boundaries and the §6.1 disclosure rule apply to P as they did to H.

## 3. Custody of P (CEO «Да» 10.12.2026 11:56:41Z; on collector v8 since 11.12.2026)

- **Collector v1.** It ran first, on 10.12.2026, and sealed 402 files for 2026-11 with 0 problems. Its three inventories are registered in the RESEARCH-1B ledger (seal `8dbed1ef…`, listing `b4b6aec2…`, problems `b8dae411…`) and are now read-only.
- **Pause.** The weekly task was disabled on 10.12.2026, so that v1 cannot rewrite its inventories before migration.
- **Not used.** Collectors v2, v3 and v4 (`99301a80…`, `df529f7d…`, `676f2017…`, reviewed in R2, R3 and R4).
- **Collector v8** (`tools/p_collect_v8.py`, `49c0c5e8…`; v5–v7 reviewed in R5–R7, not used). The run order is that of v4: OS lock, closure of interrupted attempts, verified state, **offline verification of every pinned pair and every stored source version, receipted before any network access**, source, atomic commit. Since v5:
  - one class map for every problem status;
  - a cumulative source history;
  - verification of all stored versions.

  See `COLLECTION-REGISTRATION.md`, draft 5.
- **What is public.** Only `P-STATUS.json`, holding counts, hashes and service fields.

### 3.1 Problem classes and R05

Every problem status has exactly one class. An unknown status counts as INTEGRITY. The code (`CLASS` in the collector), this table and the registration are the same list.

| Class | Statuses | Input for the job | Effect |
|---|---|---|---|
| INTEGRITY | `ERROR` (network or transport), `LOCAL_MISMATCH`, `SEALED_FILE_MISSING`, `LOCAL_CHECKSUM_MISSING`, `LOCAL_CHECKSUM_MISMATCH`, `LOCAL_WITHOUT_CHECKSUM`, `VERSION_CORRUPT`, `VERSION_MISSING`, `EMPTY_UNIVERSE` | — | Blocks `final_with_disclosures` and admission until a later run or a registered decision clears it. |
| PRESENT | `SOURCE_CHANGED`, `SOURCE_GONE`, `SOURCE_CHECKSUM_INVALID`, `VERSION_NOT_VERIFIED`, `LISTED_BEFORE_NOW_ABSENT` | **Present**: the pinned original is intact and verified, and it is the version of record. | Disclosed. Not missing data. |
| ABSENT | `ABSENT_UNEXPLAINED`, and for a key never verified: `MISSING_CHECKSUM`, `BAD_CHECKSUM_FILE`, `MISSING`, `CHECKSUM_MISMATCH`, `LISTED_WITHOUT_CHECKSUM` | **Absent**: no verified bytes exist. | Disclosed. Reaches the job as missing data through the P adapter and is handled under R05, as on H. A ruling cannot turn it into data. |
| INFO | `UNIVERSE_SYMBOL_ADDED`, `UNIVERSE_SYMBOL_MISSING_FROM_LISTING` | Symbol-level; each key carries its own class. | Disclosed. |

An object that disappears at the source while its pinned original is intact (`SOURCE_GONE`, `LISTED_BEFORE_NOW_ABSENT`) is **present**. Only a key with no verified bytes is **absent**.

### 3.2 Corrections by Binance

- **Version of record.** The **first verified (pinned) version** is the version of record.
- **Later versions.** Each is stored beside the original under its full hash, after verification.
- **Re-verification.** **Every** stored version, current or earlier, is re-verified offline on every run: the zip hash, and a CHECKSUM naming that hash.
- **History.** `P-STATE.json` keeps a cumulative history of every source event: key, status, source hash, first and last generation, and whether that version was stored. Every version the history records as stored must still be present: a lost pair (zip and CHECKSUM both gone) is `VERSION_MISSING`, an integrity problem. A version the source never let us verify is recorded as not stored and is not expected. An event is never removed, even if Binance later returns to the original. `complete` requires an empty history.
- **S5.** S5 reports corrections from this history and the generation chain, not from current counts. It re-verifies every stored pair it cites.

### 3.3 Migration and switch-on

**Done on 11.12.2026.** After Sol's R8 `FREEZE` and the CEO's «да» (17:43:54Z), the migration ran with the task disabled (run `1925b544`, 17:44–18:04Z): 402 of 402 pinned pairs `LOCAL_OK`, 402/402 sealed, 0 problems, terminal OK, generation 0001. `verify_receipts_v4.py --mode switch` printed VERIFIED with all 402 v1 pins intact. After the CEO's «Конечно» (18:38:02Z), `switch_task_v8.ps1` enabled the task on v8 (state Ready, next run 14.12.2026 10:00 local).

The migration was defined as a v8 run with the old task disabled. In order, the run checks:
- the v1 inventories against the registered hashes;
- the November bytes and CHECKSUM files against the pins, receipted separately as `local_verify` with `migration_from_v1`;
- the source.

**A migration publishes nothing unless its offline verification is all `LOCAL_OK`.** Otherwise the run stops before any network access with terminal `FAILED`; no generation is written, so after a registered fix the repeat is again a migration from v1, and every attempt stays in the ledger and in `verify/`. If the run has another integrity problem (for example a network error), it is repeated, and the task stays disabled.

**A generation stays bound to the attempt that published it, whatever happened next.** **Every attempt has exactly one terminal receipt, and its binding is read from disk.** On any exit before the terminal, the run looks for the generation whose `COMMITTED` names it and writes `FAILED` with that binding; if the ledger already holds a terminal for the run (or cannot be read), it writes nothing more. Console output after the terminal is outside the collection and its failure is ignored. A run killed after publishing is closed by the next run as `INTERRUPTED` with the same binding, read from the generation it left, its inventories re-hashed. Earlier generations are history: integrity problems in them do not block, because every later attempt re-verifies everything offline; only the last attempt must succeed. A generation whose inventories no longer verify stops every later run until a registered decision resolves it.

`tools/switch_task_v8.ps1` (`23ab703c…`) then runs `tools/verify_receipts_v4.py` (`6c811d9b…`). Only if it prints VERIFIED does the script set the v8 action, read it back, enable the task and check the postcondition. If the postcondition fails, it disables the task again.

### 3.4 Admission to B4

`verify_receipts_v4.py --mode admission` checks all of the following on the **last collection attempt**:
- **(A)** It is a run of the reviewed v8 code, and no attempt in the ledger has more than one terminal receipt. Its ledger terminal is OK or PARTIAL, with zero integrity problems, and nothing comes after it in the ledger.
- **(S)** `P-STATUS.json` has the receipted hash and names the same run, generation and LOCAL-VERIFY.
- **(C)** The generations are exactly 0001…N, N being the last attempt's. Every generation's `COMMITTED` has the hash named by the single terminal receipt of the run it names (same generation, inventory map and LOCAL-VERIFY), and every inventory re-hashes to that map. That terminal may be OK, PARTIAL, FAILED after publishing, or INTERRUPTED with a verified binding.
- **(V)** The LOCAL-VERIFY document of the run has the same hash in its receipt, in `COMMITTED`, in the status and in the terminal. Every pinned pair of the base state is `LOCAL_OK`, and every stored version is OK.
- **(M)** Generation 0001 was committed by a v1 migration that verified every v1 pin (402) `LOCAL_OK`, and the current pins keep every v1 pin unchanged.

The flag must also allow admission: `complete: true`, or `final_with_disclosures: true` plus a registered blind ruling that lists problems and the source history by class, status and count only.

- **What withdraws admission.** A later start, `FAILED` or `INTERRUPTED` receipt withdraws admission based on an earlier status, until a later run passes. The next run closes an interrupted attempt in the ledger.
- **Integrity or provenance breach.** It excludes admission until a registered decision resolves it.
- **The full B4 path is tested in B3 on synthetic data:**
  - the last successful receipt and its inventories;
  - refusal after a later failed attempt;
  - ABSENT inputs reaching the job as missing data (R05).

## 4. Stages

| Step | Who | What |
|---|---|---|
| B0 | Opus-1, Astra, CEO | Review and freeze this text. The ledger root event links to the #153 `stage_close`. |
| B1 | Hydrogen, Astra | Engine rev16 (§2.1), its acceptance, and the freeze. |
| B2 | Opus-1 | Rebuild T → S3a → V → S3b on rev16. The analytic outputs must be byte-identical to rev15: shortlist 17, K = 1, [267]. Any difference stops the study for analysis under PROTOCOL §4.3. |
| B3 | Opus-1 | A4 rev8 and T/V parity. A full dry run on V in the P layout. A synthetic P run of the unchanged job, with negative cases and the §1.1 boundary checks. Astra checks the job verbatim, as in amendment 1, R1–R3. A4 rev8 implements D3 with `gate_reference.py`, `compare_gates` and `GATES-SCHEMA-1B.json`. Its synthetic tests, each for base, stress and H4, are:
- both reports losing excluded legs, as in Astra's (205, 5) case, fails;
- changing only report copies is listed and passes to the blind check;
- a decision-field mismatch fails;
- a decision key on one side only fails;
- a reason key absent from one report's map is a diagnostic mismatch, and the map itself missing is a schema failure;
- N = 0 follows 1A-3;
- changing any report copy changes no decision path;
- the blind view leaks nothing: on synthetic runs where `block_1.total_n` differs around n = 200 (H1) and where the stress `breakeven_r` has either sign (H3), the blind view is byte-identical between the outcomes;
- before release, the batch tools print no value, difference or result-file size.

The job also writes the `P_COMPUTE_BEGIN` boundary record (D1). The D2 history chain is checked on synthetic data. W = 27 calibration (§1.3). The B4 admission path of §3.4 on synthetic data, including refusal after a later failed attempt and ABSENT inputs reaching the job under R05. |
| B4 | Opus-1 | Admission (§3.4, `verify_receipts_v4.py --mode admission`). A blind P probe of structure and timestamp length only, as for H. Then freeze the job, the bundles and the P index. CEO «да». |
| B5 | Opus-1 | One P batch: S4a, then the P runs of both implementations, the gates, `compare_a4` ×3, the gate reference and `compare_gates`, in the release order of §2.4. |
| B6 | Opus-1, reviewed by Astra | S5 report. |

## 5. Decisions (CEO, 12.12.2026 08:32:55Z)

### D1. One technical retry, only for an interrupted attempt

**CEO: «да».**
- **Scope.** D1 applies only to an attempt that a technical failure stopped **before the computation-start boundary**. A completed attempt is decided by D3, and no retry follows a mismatch.
- **Boundary, marked in the frozen job at B4.** The job writes the log record `P_COMPUTE_BEGIN` immediately before the simulator opens the first P market-data file. An attempt that wrote this record is past the boundary.
- **Safe journal fields.** To show where an attempt stopped, only these may be read: stage names, the presence of the boundary record, timestamps, exit codes, file names, sha256, and sizes only of files written before the boundary. Nothing else is opened.
- **Evidence.** The attempt has no boundary record, and nothing beyond safe fields was disclosed. Astra confirms this independently from the safe fields.
- **What the retry needs:** a new registration, hashes, a CEO decision and new directories. Only a technical fix may change; inputs and computation rules stay fixed.
- **When it is inconclusive, with no retry:** any doubt, a boundary record present, any computed result, or a second failure.
- **Disclosure.** If a retry took place, S5 and the caveat (§6) say so.

### D2. Sealed H months as history for P

**CEO: «да».**
- **Copy.** The sealed H months reach `data/h/` by a registered copy that checks sha256 against H-SEAL and writes a separate provenance inventory. Re-downloading would not guarantee the same bytes.
- **Where history starts.** For each contract, history is read in order from the T, V, H and then P months of the one archive root (`data/t`, `data/v`, `data/h`, `data/p`). It starts at listing, meaning the first available month, or after the last gap, as in PROTOCOL §2.5.
- **What the chain feeds:**
  - ATR(24), from listing and reset after a gap;
  - listing age and relisting, as frozen for H in RESEARCH-1A;
  - October 2026 (H) for the November membership;
  - trailing funding.
- **Cut-offs.** The point-in-time availability cut-offs are those of the frozen job.
- **No trading state crosses.** Positions, orders, BUSY, P&L and results start empty at the start of P (§1.1).

### D3. Release rule: trades and decisions strict, report copies of diagnostics disclosed

**CEO:** «Давай лучше ослабим, лучше хоть какой-то результат, чем снова неопределенно.» Opus-1 had recommended keeping §6.1. The rule below replaces "any mismatch in a published field" for P in RESEARCH-1B only.

**1. Packages, strict.** For each of base, stress and H4, `compare_a4` checks the full verified packages of RESEARCH-1A 1A-2 to 1A-8 under the §6.1 rules: every signal, BUSY and skip reason, execution record, contract, side, timestamp, exit reason, price, fee, funding and R, and the excluded-leg identities and their reasons. Any mismatch makes the run inconclusive.

**2. Gate reference, from the packages.** For each scenario, `gate_reference.py` (A4 rev8, reviewed by Astra in B3) computes these from the agreed packages, not from either gate report:
- the execution identities;
- the excluded-leg identities and reasons;
- N and F;
- the cap, 50 · F > N, with N = 0 handled under 1A-3;
- the retained legs;
- the weekly S and n vectors over the W weeks;
- every other R05 cause.

**3. Decisions, strict against the reference.** In each gate report, every path that is not a report copy in point 4 is a decision path. Decision paths must equal the reference and each other: numbers within the §6.1 tolerance, 1e−10 × max(1, |a|, |b|), and discrete values exactly. They include:
- the flags, statuses and R05 marks;
- `K`, `passed_count`, the finalist order, `all_passed`, `any_inconclusive` and `verdict`;
- every gate object H1–H5 with all its contents, including the H5 contract and month counts;
- `weekly_S`, `weekly_n` and the main bootstrap result.

Any difference, or a decision key present on one side only, makes the run inconclusive.

**4. Report copies of diagnostics, the closed list.** Below, s is `base`, `stress` or `h4` and f is the finalist.

| Path | Type |
|---|---|
| `finalists[f].metrics_s.n_closed_raw` | integer ≥ 0 |
| `finalists[f].metrics_s.funding_gap_count` | integer ≥ 0 |
| `finalists[f].metrics_s.funding_gap_reasons.<reason>` | integer ≥ 0. A reason key absent on one side reads as 0, which is a diagnostic mismatch. The map itself missing is a schema failure. |
| `finalists[f].metrics_s.weekly_n_raw[i]` | integer, list of length W |
| `finalists[f].metrics_s.weekly_funding_gap_n[i]` | integer, list of length W |
| `finalists[f].bootstrap.diagnostics.block_1.*` and `.block_8.*` | `defined` boolean; `undefined_reason` string or null; `m` and `rss` number or null; `total_n`, `B` and `block_len` integer; `lbs.<level>` number or null |
| gap diagnostics for s: `shared_gap_dates_utc` | list of strings |
| gap diagnostics for s: `variants[*].excluded_by_week`, `.excluded_by_side`, `.excluded_by_contract` | maps of counts and shares |
| gap diagnostics for s: `variants[*].top_week_share`, `.sensitivity.<r>`, `.breakeven_r` | number |

`compare_gates` checks these paths. The other fields of the gap-diagnostics file are decision paths: `N`, `F`, `n_retained`, `S`, the identities, `period`, `scenario` and `label`.

**5. Schema.** Both reports are validated against a mandatory schema of every required path and type, `GATES-SCHEMA-1B.json`. It is written in B3 and frozen at B4. Validation runs on each side, even when both sides lack the same field. A missing required field is a schema failure and makes the run inconclusive.

**6. When a report-copy mismatch does not make the run inconclusive.** All of these must hold:
- points 1, 3 and 5 pass;
- every mismatch is on a path of point 4;
- it is on the sealed full list, with both values and the reference value, and the blind view of it carries no values (§2.4);
- the blind cause check of §2.4 finds every one `REPORTING_ONLY`.

Otherwise the run is inconclusive, as before.

**7. Scope and disclosure.** This applies to P in RESEARCH-1B only. It is not retroactive: RESEARCH-1A on H stays inconclusive, its gate outputs stay closed, and nothing is said about what H would have shown. The rule was adopted after a mismatch of this kind stopped the H release, and §6 says so.

## 6. Allowed wording

RESEARCH-1B has one finalist. The RESEARCH-1 §0 table, written for 501 variants, is replaced by this one:

| Outcome | Wording |
|---|---|
| Pass | "The single finalist selected in RESEARCH-1A on T/V (variant 267, K = 1) met every gate on P (2026-11 – 2027-04)." |
| No pass | "The single RESEARCH-1A finalist did not meet all evaluation criteria on P." Every gate result is listed. Insufficient activity, statistical uncertainty, cost or concentration failure, and data or execution issues are shown separately. |
| Not scorable | "inconclusive", with its cause. |

Every outcome statement quotes this caveat next to it:

> "RESEARCH-1B tests one variant selected in RESEARCH-1A on T and V, after its rule was fixed following RESEARCH-1 T results. P (2026-11 – 2027-04) was collected unattended and sealed before any P output was seen; November 2026 precedes the registration. Two earlier attempts on H ended inconclusive without an H outcome. On the second, 15 mismatches in diagnostic gate-report fields, with every decision field matching, stopped the release, and the H decisions were never opened. For P the release rule was then changed. Trades and gate decisions must still match: numbers within the PROTOCOL §6.1 tolerance, discrete decisions exactly. Listed report copies of diagnostics may differ if a blind check finds them reporting-only. No statement is made about what H would have shown. BTC, ETH and SOL data used earlier in replay-v1 overlapped H and did not reach P. Six months is a short period; prospective validation is pending."

If a D1 retry took place, the caveat adds: "The P batch was run a second time after a technical stop before computation began."

Never "a profitable strategy", "works" or "proven".

## 7. Freeze

`RESEARCH-1B.FREEZE.json` records:
- this file's sha256;
- the reviewers (Sol for drafts 1–8 and the custody, Astra from draft 9), the review hashes and the disposition of every finding;
- the CEO decisions on D1–D3, quoted;
- the P custody bindings:
  - the collector v1 inventories, the v2–v8 hashes, the receipt verifier and the switch script hashes;
  - the task;
  - the generation and seal current at freeze;
- the P index and spec hashes, with the V/H control;
- the parent closure: #153, and ledger `stage_close` `46bed145…` as the ledger digest at closure.
