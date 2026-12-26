# RESEARCH-1: exposure register (S0 attachment, §0 B01). rev3

Compiled by Opus-1 on 21.11.2026 from the project's files and notes. rev2 applies GPT-6.2 Sol's S0 review (E01, E02). rev3 applies Sol's S0-R2 re-check of E5a–E5e and E9.

**Rules for this register**
- "unknown" means unknown.
- Entries say which source they rest on.
- Downloading a dataset, looking at the series, and seeing results are kept apart.
- After S0, entries are only appended with a date. Nothing is removed.

**Periods:**
- T = 2020–2023;
- V = 2024;
- H = 2025-01 → 2026-10.

| # | Who | When | Instruments, data | Kind of access | Overlap | Source of this entry |
|---|---|---|---|---|---|---|
| E1a | Opus-1 | 10.2026 | BTC, ETH, SOL; spot and perpetual 1h; funding; 2025-10-01 → 2026-09-30 | Authored the data-quality audit (series viewed) | H | `CORE02-004/ANALYSIS.md` |
| E1b | Sol | 10.2026 | same as E1a | Reviewed that audit. Whether Sol viewed the series directly is **unknown** | H | Opus-1's record |
| E2a | Hydrogen | 11.2026 | `MaBuyResearch/replay-v1`: BTC, ETH, SOL perpetual 1h klines 2023-10-31 → 2026-11-01, funding from 2023-09 (downloaded 12.11.2026) | Designed, preregistered and backtested V2-C and H0-C. Results seen. The exact span used per data type is **unknown** | end of T, V, H | `AUDIT-V2C/AUDIT-REPORT.md`, `download-log.jsonl` |
| E2b | Neon | 11.2026 | same dataset | Reviewed CRITERIA-V2. Results seen; direct series access **unknown** | V, H | `AUDIT-REPORT.md` §3 P3 |
| E3 | Opus-1 | 20.11.2026 | same dataset | Independent re-implementation of V2-C and H0-C. Robustness by side, year and month, and an 81-variant parameter neighbourhood. Opus-1 has read the best months (2025-09, 2025-02, 2026-01) and the short-side dominance | end of T, V, H | `AUDIT-V2C/` |
| E4 | CORE02-004 books H0/H1/H2: designers **unknown** | 11.2026 | BTC, ETH, SOL; design data **unknown** | Rule design for the live paper books | possibly V, H | Opus-1's record |
| E5 | Legacy MaBuy ML and bots (before CORE02): authors **unknown** | before 10.2026 | **unknown** | Production models (LSTM v3/v4, `scripts/weekly_retrain.py`) trained on Binance data; training sets **unknown** | **unknown** | repository file names; `audits/lstm-v3*`, `lstm-v4*` |
| E5a | Research materials in the MaBuy repository; participants and individual authors **not recorded** | 10.2026 | BTC, ETH, SOL. The daily series covers 2020-09 → 2026-10 (`audits/trend-history-20261016`); **the test interval is 2021-10 → 2026-10** | **Trend backtest:** monthly 12-month long/cash recipe. Recorded result: `MONTHLY_12M_LONG_CASH_RECIPE_NOT_SUPPORTED`. **Subject** overlap with F1/F5 (trend and price momentum) only | T (part), V, H | `audits/trend-design-20261016`, `trend-execution-20261016` |
| E5b | same | 10.2026 | BTC, ETH, SOL spot and perpetual; funding; 2025-10 → 2026-10 | **Funding carry backtest:** weekly cash-and-carry. Recorded result: `WEEKLY_CARRY_RECIPE_NOT_SUPPORTED`. **Subject** link to F3 (funding). It is **not** an earlier test of F3's extreme-rate signal | H | `audits/carry-design-20261016`, `carry-execution-20261016` |
| E5c | same | 10.2026 | BTC, ETH, SOL hourly; training from 2025-10, folds 2026-04 → 2026-10 | **Taker buy-share forecasting:** walk-forward study of the feature. Recorded result: `NO_INCREMENTAL_SUPPORT`. The result concerns that forecast; F4 has its own trading logic. **Subject** overlap with F4 only | H | `audits/buy-share-design-20261015`, `buy-share-execution-20261015` |
| E5d | same | 10.2026 | BTC, ETH, SOL hourly 2025-10 → 2026-10 | **Baselines and neural models.** `NO_ROBUST_HISTORICAL_ADVANTAGE` is recorded in `audits/long-history-baselines-20261013/result.json`. `NO_NEURAL_ADVANTAGE` is recorded in `audits/lstm-internal-validation-20261013`. Other `lstm-*` folders are pointers for search only. Conclusions are attributed to the reports, not to people | H | the paths named |
| E5e | same | 15.10.2026 | the "viewed year" 2025-10 → 2026-09, BTC/ETH/SOL | **Route decision** for further research: "Do not reopen closed recipes on the viewed year", as reported by Opus-1. Who studied the series, the results or the decision is **unknown** | H | `audits/research-route-20261015` |
| E6 | Live paper runners rev1–rev4 and r5 (team) | live decisions from 12.11.2026 | BTC, ETH, SOL | Live decisions after H. Use of earlier history for warm-up or development is **unknown** | live decisions: none; warm-up: **unknown** | Opus-1's records |
| E7 | Opus-1 (Claude Opus 5.5) | training | general market knowledge | Stated knowledge cutoff June 2026, **not independently confirmed**. May know market-wide events of part of H | H (general) | model's system information |
| E8 | GPT-6.2 Astra, GPT-6.2 Sol, Gemini 4 Hydrogen, Gemini 4 Neon | training | general market knowledge | Cutoffs **unknown** | possibly H (general) | — |
| E9 | CEO | 2025–2026 | crypto market in general | On 21.11.2026 the CEO said his backtests are in the MaBuy folder, and Opus-1 reported finding materials E5a–E5e there. **Unknown:** which of those tests the CEO commissioned; which results of E1–E3 and E5a–E5e he saw; his direct access to series; dates and coverage. General familiarity with the market during H is recorded | H (general) | CEO's message 21.11.2026 (it confirms the location of the materials) |
| E10 | All | — | contracts outside BTC/ETH/SOL in the future universe (their number is unknown until S1) | The available materials hold **no record** of direct access to their archives. Completeness of this statement is **unknown** (see E5) | — | absence of records |
| E11 | Sol | 21.11.2026 | BTCUSDT `fundingRate` 2023-09, one file | Format check during the S0 review | T | `sol-review-s0/review/SOL-REVIEW-S0.md` |
| E12 | Opus-1 | 21.11.2026 | live funding observations BTC/ETH/SOL 12.11–21.11.2026, read-only | Measured the funding-rate publication delay (SOURCE-SPEC §3.3) | none (after H) | this register |

**F4.**
- F4 overlaps V2-C in subject: taker flow, volume and breakout.
- Opus-1 wrote the F4 grid after reading E3.
- How much the earlier results influenced its choice is **unknown**.

**Earlier MaBuy research in the same subjects (E5a–E5e).**
- As reported by Opus-1, materials E5a–E5d concern BTC, ETH and SOL and contain the conclusions of the individual tests listed in their rows. E5e records a route decision.
- The completeness of the search, access by others and coverage of other contracts are **unknown**.
- The entries show a **subject** overlap with F1/F5, F3 and F4. That is a reason to disclose prior access. H4 remains a sensitivity check.

**What this register does not prove.** It lists known access only. Unknown access (E4, E5, E8, E10) is not ruled out; E5a–E5e were found by searching the MaBuy folder on 21.11.2026 and may not be exhaustive. That is why H is described as a model-based historical test and not as an unseen sample (§0).
