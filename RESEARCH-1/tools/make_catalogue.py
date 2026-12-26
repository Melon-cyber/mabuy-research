"""Generate RESEARCH-1 CATALOGUE.csv from PROTOCOL.md §3.1 (rev4).

Families in table order F1..F6; values in printed order; rightmost parameter
varies fastest. Fixed parameters are written to every row of their family.
Deterministic, stdlib only.
"""
import csv, hashlib, itertools, sys
from pathlib import Path

FAMILIES = [
    ("F1", [("L", [24, 72, 168]), ("stop_atr", [1.5, 2.5]), ("take_atr", [3, 5]),
            ("time_stop_bars", [48, 168]), ("side", ["long", "short", "both"])], {}),
    ("F2", [("L", [24, 72, 168]), ("z0", [2.0, 2.5, 3.0]), ("time_stop_bars", [24, 72]),
            ("stop_atr", [1.5, 2.5]), ("side", ["long", "short", "both"])], {}),
    ("F3", [("q", [0.90, 0.95, 0.99]), ("hold_h", [8, 24, 72]), ("stop_atr", [1.5, 2.5, 3.5]),
            ("side", ["long", "short", "both"])], {}),
    ("F4", [("W", [4, 12, 24]), ("theta", [0.55, 0.60]), ("v", [1.25, 2.0]),
            ("breakout", ["yes", "no"]), ("take_atr", [3, 5]), ("side", ["long", "short", "both"])],
     {"stop_atr": 2.5, "time_stop_bars": 120}),
    ("F5", [("L", [24, 72, 168]), ("k", [2, 4]), ("stop_atr", [2.5, 4]),
            ("mode", ["long-short", "long-only", "short-only"]), ("sign", ["momentum", "reversal"])], {}),
    ("F6", [("h", [0, 4, 8, 12, 16, 20]), ("hold_h", [1, 4]), ("side", ["long", "short"])],
     {"stop_atr": 2.5}),
]
EXPECTED = {"F1": 72, "F2": 108, "F3": 81, "F4": 144, "F5": 72, "F6": 24}


def fmt(v):
    if isinstance(v, float):
        return repr(v)
    return str(v)


def rows():
    idx = 0
    for fam, grid, fixed in FAMILIES:
        names = [n for n, _ in grid]
        n_fam = 0
        for combo in itertools.product(*[vals for _, vals in grid]):  # rightmost fastest
            idx += 1
            n_fam += 1
            params = dict(zip(names, combo))
            vid = fam + ":" + ",".join(f"{k}={fmt(v)}" for k, v in params.items())
            fixed_s = ";".join(f"{k}={fmt(v)}" for k, v in fixed.items())
            yield {"index": idx, "family": fam, "variant_id": vid, "fixed": fixed_s}
        assert n_fam == EXPECTED[fam], (fam, n_fam)


def main(out):
    data = list(rows())
    assert len(data) == 501 and data[-1]["index"] == 501
    assert len({r["variant_id"] for r in data}) == 501
    with open(out, "w", newline="\n", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["index", "family", "variant_id", "fixed"], lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    b = Path(out).read_bytes()
    print(out, len(data), "rows", hashlib.sha256(b).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
