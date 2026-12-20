#!/usr/bin/env python3
"""Exact check of every decomposition in data/*.json against T built from the definition AB (4096 identities each)."""
import sys, glob
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import tensor, load, nonmonomial_forms
T = tensor(); bad_total = 0
print(f"{'file':34s} {'M':>3s} {'fail/4096':>9s} {'coeffs':>10s} {'nnz U/V/W':>14s} {'F':>4s} {'2M-16+F':>8s}")
for p in sorted(glob.glob(str(Path(__file__).resolve().parents[2] / "data" / "*.json"))):
    U, V, W, name = load(p); M = len(U); bad = 0
    for a in range(16):
        for b in range(16):
            for c in range(16):
                if sum(U[t][a]*V[t][b]*W[t][c] for t in range(M)) != T[a][b][c]: bad += 1
    coeffs = sorted({x for Mx in (U, V, W) for r in Mx for x in r})
    nnz = [sum(1 for r in Mx for x in r if x) for Mx in (U, V, W)]
    F = len(nonmonomial_forms(U)) + len(nonmonomial_forms(V))
    print(f"{Path(p).name:34s} {M:3d} {bad:9d} {str(coeffs):>10s} {str(nnz):>14s} {F:4d} {2*M-16+F:8d}")
    bad_total += bad
print("TOTAL FAILURES:", bad_total)
sys.exit(0 if bad_total == 0 else 1)
