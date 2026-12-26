# RESEARCH-1A: disposition of Sol's review of draft 1

Review: `sol-review-1a/review/SOL-REVIEW-1A.md`, verdict `FREEZE_AFTER_CHANGES`, 5 × P1, 3 × P2. All 17 inputs matched.

Draft 1 `8eec70f1…3eea` → draft 2 `RESEARCH-1A-draft2.md`. Author: Opus-1, 07.12.2026.

| Id | Level | Disposition | Where in draft 2 |
|---|---|---|---|
| B01 | P1 | **Accepted.** "Unseen" removed. The inherited exposure (BTC/ETH/SOL replay over V and H) is restated. Exposure is listed by role, including the four T rule variants actually tried, the outputs used to choose the cap and shortlist, the risk-floor analysis, and unknowns (Hydrogen). V status is checked against the ledger (23 events, no S3b) and the S1 receipt; H against `H-SEAL.json` and `ACCESS.log`. A0 records them before approval. The mandatory caveat is replaced verbatim. | §0.1, §3 A0, §4 |
| B02 | P1 | **Accepted.** Sol's replacement text is adopted, split into lists, with the meaning unchanged. The unit is a leg, including F5. N, F, the reason-level join, 50 × F > N, F = N, N = 0, the precedence of unsettleable legs, preservation of other causes and the F3 history status are all defined. | §1.1, 1A-1 to 1A-4 |
| B03 | P1 | **Accepted.** Sol's replacement text is adopted, split into lists, with the meaning unchanged. The estimand is per retained leg and W is unchanged. H4 is simulated in full with 1A applied to its own outputs, and an empty scored H4 subset is inconclusive. H5 uses one retained base sample. The gate-to-run mapping is stated. Raw records are published, and the comparator checks excluded identities. | 1A-5, 1A-6, 1A-8, 1A-9 |
| B04 | P1 | **Accepted.** A frozen reference for all 501 variants × 2 scenarios is built from the sealed S3a3 packages, bound to their hashes, with the script reviewed by the engine reviewer. There is an exact match for discrete fields and a 1e−10 relative tolerance for finite ones. The 17 ids are only an exploratory expectation, and a difference needs reconciliation, never a spec change. The exploratory recomputes get a truthful late ledger registration. | §2.3, §3 A0/A1 |
| B05 | P1 | **Accepted.** A0 and A1 bindings, route A for A2 with the rev13 preflight and F13-12 checks, `V_BATCHES` disabled, sealing before V, ledger linking, and a ban on parent packages as scoring inputs. Opus-1's prior T-trace exposure is an exception to the independent implementer's boundary, and further traces are withheld. The V and H access boundaries are stated. | §3 |
| M01 | P2 | **Accepted.** The shortlist figure is recomputed for the final 17 ids: max 0.70 % in both scenarios (v266) (`research-1a-explore/flagshare17.out`). The "0.7 % of all trades" aggregate is now verified from the sealed T packages (23 712 / 3 261 376 base, 23 672 / 3 269 001 stress) and kept only in this disposition, not in the rule's justification. The "0.01 R" claim and the risk-floor counterfactual are removed from the text, and the analysis is disclosed in §0.1 instead. | §1.3, §0.1, §5 |
| M02 | P2 | **Accepted.** Sol's replacement text is adopted, split into lists, with the meaning unchanged. These are required descriptive diagnostics: exclusions by week, side and contract, the top-week share, known shared gap dates, and (S + F × r) / N for the listed r with break-even −S/F. They are frozen before V, computed for H in the same batch, and kept out of ranks and gates. | 1A-10 |
| M03 | P2 | **Accepted.** All listed fixtures are added. The clustered-null calibration is rerun, and the behaviour of the filtered estimator under clustered synthetic gaps is documented. | §2.2 |

**Not adopted:** nothing.

**Sol's "not verified" items** stay as stated. Sol did not reproduce the 17-id list independently, and that list is now an expectation, not an acceptance criterion (B04).
