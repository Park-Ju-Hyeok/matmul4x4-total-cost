#!/usr/bin/env python3
"""Cost C_w = w*M + (L_in + L_out) (a multiplication costs w additions). Lower envelope over the verified algorithms.
--with-external adds two points that are NOT re-verified here (reported values)."""
import sys, glob
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_cost import costs
pts = []
for p in sorted(glob.glob(str(Path(__file__).resolve().parents[2] / "data" / "*.json"))):
    r = costs(p); pts.append((r["name"], r["M"], r["Lin"] + r["Lout"], "verified"))
if "--with-external" in sys.argv:
    pts += [("fused-56 (user-reported, 140 total)", 56, 84, "NOT re-verified"),
            ("48-mult (literature-reported, 204 other ops)", 48, 204, "NOT re-verified")]
print(f"{'algorithm':46s} {'M':>3s} {'adds':>5s}  status")
for n, M, A, s in pts: print(f"{n:46s} {M:3d} {A:5d}  {s}")
def best(w): return min(pts, key=lambda x: (w*x[1] + x[2], x[1]))
print("\nbest algorithm by w (scan step 0.01, w in [0.5, 80]); thresholds are exact line intersections")
prev = None
for k in range(50, 8001):
    w = k/100; b = best(w)
    if b[0] != prev:
        thr = w if prev is None else (b[2]-[x for x in pts if x[0] == prev][0][2]) / ([x for x in pts if x[0] == prev][0][1] - b[1])
        print(f"  from w = {thr:7.3f}: {b[0]:46s} cost = {w*b[1]+b[2]:8.1f}   (classical: {64*w+48:8.1f})")
        prev = b[0]
