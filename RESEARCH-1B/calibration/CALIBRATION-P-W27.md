# RESEARCH-1B §1.3: calibration of the frozen bootstrap for P (W = 27)

Opus-1, 15.12.2026, stage B3, before any P access. The results are published and do not change the rule (§1.3).

## What was run

- **Procedure.** The frozen PROTOCOL §5.1 rule, unchanged: B = 99 999 resamples of circular 4-week blocks, drawn from the
  P index `bootstrap/P-index.bin` (`17e7a03c…`, spec `39c093f6…`), W = 27 weeks (2026-W44 … 2027-W17); the lower bound at
  each level is the rank ⌈(1 − α)·B⌉ statistic. An undefined lower bound counts as no rejection.
- **Nulls.** The prespecified synthetic nulls N1–N5 of the S2 card (M5), true mean R = 0, written from the card and not
  from engine code: N1 independent legs, N2 clusters of 4, N3 an AR(1) weekly shock, N4 a skewed loss/win mix, N5 8-week
  low/high activity regimes. Activity as in the H cells: about 200 (base) and 600 (high) legs over the period.
  2 000 replicates per cell. Power cells d = 11, 12 (true mean +0.10) and d = 21, 22 (+0.25), 1 000 replicates.
- **Script.** `calibrate_p_w27.py` (`5d236bc2…`). It uses a vectorised form of the bootstrap. On 250 replicates
  (50 per model) that form was checked against A4 rev8's own `bootstrap_result`: the same definedness and sign in every
  case, largest difference of a lower bound 3.3e−16.
- **Output.** `CALIBRATION-P-W27.json` (`952de4bc…`), 184 s.

## Check of the generator on V

To see whether the synthetic nulls are built the same way as in the S2 calibration, the same script was run on V
(W = 53, V index, activity 110/330), `v-crosscheck/` (`CAL-V-CROSS.json` `a40bb96e…`). Its rates agree with the frozen
engine calibration (`s2-frozen-1a3b2a67/work/calibration/CALIBRATION.md`) within sampling noise, for example at α = 0.05:
N1 base 0.072 against 0.062, N3 base 0.090 against 0.094, N4 base 0.045 against 0.049, N5 base undefined 196 against 170.

## Results on P, false rejection rate at α = 0.05 (the K = 1 level)

| Null | Base (~200 legs) | High (~600 legs) |
|---|---|---|
| N1 independent | 0.085 [0.073, 0.098] | 0.079 [0.068, 0.091] |
| N2 clusters of 4 | 0.085 [0.073, 0.098] | 0.080 [0.068, 0.092] |
| N3 AR(1) weekly shock | 0.132 [0.117, 0.147] | 0.112 [0.099, 0.127] |
| N4 skewed | 0.056 [0.046, 0.067] | 0.067 [0.056, 0.078] |
| N5 activity regimes | 0.082 (135 undefined) | 0.095 |

Brackets are 95 % Wilson intervals. Other levels are in the JSON. For comparison, on H (W = 96) the same nulls gave
0.046–0.095 at α = 0.05 and on V (W = 53) 0.049–0.101.

**Power (true mean +0.10 / +0.25, base activity, α = 0.05):** independent 0.36 / 0.88, clusters of 4 0.27 / 0.71.

## Reading

With 27 weeks the frozen rule rejects a true null more often than the nominal 5 %: about 8 % for independent and
clustered legs and about 13 % with a weekly common shock (N3). On H and V the excess was smaller. The cause is the
short period: a block bootstrap over 27 weeks understates the spread of the mean. The power figures are higher than on
H for the same reason, so they are not an advantage of P.

This does not change the rule or the threshold (§1.3). S5 must quote these rates next to the H2 result, so that a pass
of H2 on P is read as evidence at roughly the 8–13 % false-pass level under these nulls, not at 5 %.
