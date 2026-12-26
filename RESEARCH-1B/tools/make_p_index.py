"""RESEARCH-1B: bootstrap index for period P (Opus-1). No market data is read.

Same layout as RESEARCH-1/bootstrap/INDEX-SPEC.json: uint16 little-endian;
for draw in range(B): for block in range(ceil(W/4)): randrange(W), Random(seed).
Control: regenerates V (501) and H (502) from their frozen week lists and must match the frozen sha256.
P: the UTC ISO weeks intersecting [2026-11-01, 2027-05-01), seed 503.
Run: python -I -B -X utf8 tools/make_p_index.py
"""
import datetime as dt
import hashlib
import json
import math
import random
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_1 = ROOT.parent / "RESEARCH-1" / "bootstrap" / "INDEX-SPEC.json"
OUT = ROOT / "bootstrap"
B, L = 99_999, 4
P_START, P_END = dt.date(2026, 11, 1), dt.date(2027, 5, 1)   # half-open, UTC
SEED_P = 503


def build(seed: int, W: int) -> bytes:
    r = random.Random(seed)
    k = math.ceil(W / L)
    return b"".join(struct.pack("<%dH" % k, *[r.randrange(W) for _ in range(k)]) for _ in range(B))


def iso_weeks(start: dt.date, end: dt.date):
    weeks, d = [], start
    while d < end:
        y, w, _ = d.isocalendar()
        if not weeks or weeks[-1] != [y, w]:
            weeks.append([y, w])
        d += dt.timedelta(days=1)
    return weeks


def main():
    spec1 = json.loads(SPEC_1.read_text(encoding="utf-8"))
    control = {}
    for name, d in spec1["periods"].items():
        assert d["W"] == len(d["weeks"])
        got = hashlib.sha256(build(d["seed"], d["W"])).hexdigest()
        control[name] = {"seed": d["seed"], "W": d["W"], "frozen_sha256": d["sha256"], "regenerated_sha256": got, "match": got == d["sha256"]}
    if not all(c["match"] for c in control.values()) or sys.version.split()[0] != spec1["python"].split()[0]:
        print("CONTROL FAILED", json.dumps(control), sys.version)
        return 1
    weeks = iso_weeks(P_START, P_END)
    W = len(weeks)
    data = build(SEED_P, W)
    OUT.mkdir(exist_ok=True)
    f = OUT / "P-index.bin"
    if f.exists():
        assert hashlib.sha256(f.read_bytes()).hexdigest() == hashlib.sha256(data).hexdigest(), "existing P-index differs"
    else:
        f.write_bytes(data)
    spec = {"B": B, "block_len_weeks": L, "layout": spec1["layout"], "python": sys.version,
            "generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "generator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "control_regeneration": control,
            "diagnostic_block_lengths": {"1": {"seed": 5031}, "8": {"seed": 5038},
                                         "note": "same layout with L in place of 4: ceil(W/L) randrange(W) calls per draw"},
            "periods": {"P": {"interval_utc": ["2026-11-01T00:00:00Z", "2027-05-01T00:00:00Z"], "W": W,
                              "blocks_per_draw": math.ceil(W / L), "bytes": len(data), "file": "P-index.bin",
                              "seed": SEED_P, "sha256": hashlib.sha256(data).hexdigest(), "weeks": weeks}}}
    sp = OUT / "P-INDEX-SPEC.json"
    if sp.exists():   # verify only: never rewrite a written spec
        old = json.loads(sp.read_text(encoding="utf-8"))
        assert old["periods"] == spec["periods"] and old["control_regeneration"] == spec["control_regeneration"], "existing spec differs"
        print("existing P-INDEX-SPEC.json verified, not rewritten")
    else:
        sp.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    print("P index: W=%d (%s..%s), bytes %d, sha256 %s; control V/H regenerated: match"
          % (W, weeks[0], weeks[-1], len(data), spec["periods"]["P"]["sha256"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
