"""RESEARCH-1B §1.3: calibration of the frozen §5.1 bootstrap for P (W = 27) on the prespecified synthetic nulls.

Written by Opus-1 from the M5 specification of the S2 card (README-S2-R1.md, M5) and PROTOCOL §5.1. No engine code.
Models N1-N5 and their parameters, 2 000 replicates per cell, the generator
numpy.random.default_rng(numpy.random.SeedSequence([d, a, p, rep])) and the four alpha levels are those of M5.
For P: p = 2; the activity of the H cells is kept (base 200, high 600 expected legs), which is the H1 threshold
region, so lambda = n / 27 per week. N5 alternates 8-week blocks from low over the 27 weeks (8 low, 8 high, 8 low,
3 high). Power cells d = 11, 12, 21, 22 (base, 1 000 replicates) are reported as diagnostics.
The procedure is the frozen one: B = 99 999, circular blocks of 4 weeks, the P index, ranks ceil((1 - alpha) B).
An undefined LB counts as a non-rejection. A vectorised form is used; on 50 replicates per model it is checked
against A4's own bootstrap_result (rev8 a4/gates.py): equal definedness and LB > 0, |LB difference| <= 1e-12.
The results do not change the rule (§1.3).
Usage: python -I -B calibrate_p_w27.py <a4 rev8 dir> <P-index.bin> <P-INDEX-SPEC.json> <out.json>
"""
import hashlib, json, math, sys, time
import numpy as np

A4, INDEX, SPEC, OUT = sys.argv[1:5]
sys.path.insert(0, A4)
from a4.gates import bootstrap_result  # noqa: E402
from a4.scoring import load_index  # noqa: E402

B = 99999
LEVELS = (("0.10", 90000), ("0.05", 95000), ("0.025", 97500), ("0.05/3", 98333))
VAR = 1.69
spec = json.load(open(SPEC, encoding="utf-8"))
W = len(spec["periods"]["P"]["weeks"])
assert W == 27
STARTS, _ = load_index(INDEX, W)
C = np.zeros((B, W), dtype=np.float64)          # how often each week is drawn in each resample
for i, st in enumerate(STARTS):
    seq = [(b + j) % W for b in st for j in range(4)][:W]
    for w in seq:
        C[i, w] += 1.0


def gen(d, a, rep, mean=0.0, p=2):
    rng = np.random.default_rng(np.random.SeedSequence([d, a, p, rep]))
    nbar = (200.0, 600.0)[a]
    lam = nbar / W
    model = d % 10 if d > 10 else d
    model = {11: 1, 12: 2, 21: 1, 22: 2}.get(d, model)
    S, n = np.zeros(W), np.zeros(W)
    if model in (1, 3, 4):
        u = 0.0
        if model == 3:
            sv = 0.2 * VAR
            u = rng.normal(0.0, math.sqrt(sv))
        for w in range(W):
            if model == 3 and w > 0:
                u = 0.5 * u + rng.normal(0.0, math.sqrt(0.2 * VAR * (1 - 0.25)))
            k = rng.poisson(lam)
            if model == 1:
                r = rng.normal(0.0, 1.3, k)
            elif model == 3:
                r = u + rng.normal(0.0, math.sqrt(0.8 * VAR), k)
            else:
                r = np.where(rng.random(k) < 0.6, -1.0, rng.exponential(1.5, k))
            S[w], n[w] = math.fsum(r + mean) if k else 0.0, k
    else:                                    # N2 clusters; N5 regimes of 8 weeks from low, clusters as N2
        for w in range(W):
            lw = lam if model == 2 else lam * (0.25 if (w // 8) % 2 == 0 else 1.75)
            kc = rng.poisson(lw / 4)
            tot, cnt = [], 0
            for _ in range(kc):
                c = rng.normal(0.0, math.sqrt(0.25 * VAR))
                tot.extend((c + rng.normal(0.0, math.sqrt(0.75 * VAR), 4) + mean).tolist())
                cnt += 4
            S[w], n[w] = math.fsum(tot), cnt
    return S, n


def lbs_batch(Ss, ns):
    """Ss, ns: (W, k). -> list of dicts level -> LB or None (undefined)."""
    k = Ss.shape[1]
    N = ns.sum(0)
    out = [None] * k
    ok = N > 0
    m = np.where(ok, Ss.sum(0) / np.where(ok, N, 1), 0.0)
    rss = ((Ss - m * ns) ** 2).sum(0)
    ok &= rss != 0.0
    SS, NN = C @ Ss, C @ ns
    ok &= (NN > 0).all(0)
    diffs = np.where(NN > 0, SS / np.where(NN > 0, NN, 1), 0.0) - m
    part = np.partition(diffs, [r - 1 for _, r in LEVELS], axis=0)
    for j in range(k):
        if ok[j]:
            out[j] = {lv: float(m[j] - part[r - 1, j]) for lv, r in LEVELS}
    return out


def wilson(x, n, z=1.959963984540054):
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [c - h, c + h]


def cell(d, a, reps, mean=0.0):
    rej = {lv: 0 for lv, _ in LEVELS}
    undef, ntot, parity = 0, 0.0, []
    for lo in range(0, reps, 100):
        batch = [gen(d, a, r, mean) for r in range(lo, min(reps, lo + 100))]
        Ss = np.stack([b[0] for b in batch], 1)
        ns = np.stack([b[1] for b in batch], 1)
        res = lbs_batch(Ss, ns)
        for j, r in enumerate(res):
            ntot += ns[:, j].sum()
            if r is None:
                undef += 1
                continue
            for lv, _ in LEVELS:
                rej[lv] += r[lv] > 0.0
        if lo == 0 and mean == 0.0 and a == 0:          # parity with A4's own bootstrap on 50 replicates
            for j in range(50):
                ref = bootstrap_result(Ss[:, j].tolist(), [int(x) for x in ns[:, j]], STARTS, 4)
                v = res[j]
                same_def = ref["defined"] == (v is not None)
                diff = max(abs(ref["lbs"][lv] - v[lv]) for lv, _ in LEVELS) if (same_def and v is not None) else 0.0
                same_sign = (not ref["defined"]) or all((ref["lbs"][lv] > 0) == (v[lv] > 0) for lv, _ in LEVELS)
                parity.append((same_def, same_sign, diff))
    alphas = {lv: {"reject_count": int(rej[lv]), "rejection_rate": rej[lv] / reps, "wilson_95_ci": wilson(rej[lv], reps),
                   "undefined_count": undef} for lv, _ in LEVELS}
    return {"d": d, "a": a, "p": 2, "activity": ("base", "high")[a], "true_mean_R": mean, "n_reps": reps,
            "mean_n": ntot / reps, "undefined_count": undef, "alphas": alphas}, parity


def main():
    t0 = time.time()
    nulls, power, parity = [], [], []
    for d in (1, 2, 3, 4, 5):
        for a in (0, 1):
            c, p = cell(d, a, 2000)
            nulls.append(c)
            parity += p
    for d, mean in ((11, 0.10), (12, 0.10), (21, 0.25), (22, 0.25)):
        power.append(cell(d, 0, 1000, mean)[0])
    par = {"reps_checked": len(parity), "definedness_match": all(x[0] for x in parity),
           "sign_match": all(x[1] for x in parity), "max_abs_lb_diff": max(x[2] for x in parity)}
    par["passed"] = par["definedness_match"] and par["sign_match"] and par["max_abs_lb_diff"] <= 1e-12
    doc = {"schema": "research1b.calibration_p.v1", "period": "P", "W": W, "B": B, "block_len_weeks": 4,
           "index_sha256": hashlib.sha256(open(INDEX, "rb").read()).hexdigest(),
           "spec_sha256": hashlib.sha256(open(SPEC, "rb").read()).hexdigest(),
           "script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
           "a4_gates_sha256": hashlib.sha256(open(A4 + "/a4/gates.py", "rb").read()).hexdigest(),
           "activity": {"base": 200, "high": 600, "lambda_per_week": {"base": 200 / W, "high": 600 / W}},
           "null_cells": nulls, "power_cells": power, "parity_check": par,
           "env": {"python": sys.version, "numpy": np.__version__}, "elapsed_sec": round(time.time() - t0, 1)}
    raw = (json.dumps(doc, indent=1, sort_keys=True) + "\n").encode("utf-8")
    open(OUT, "wb").write(raw)
    print("calibration P W=27 done; parity", par["passed"], "sha256", hashlib.sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
