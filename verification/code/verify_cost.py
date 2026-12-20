#!/usr/bin/env python3
"""For every decomposition in data/*.json: build explicit additions-only circuits (greedy CSE), check that each circuit
computes EXACTLY the required linear forms (evaluation on all unit vectors), and that the whole algorithm returns A@B on
random integer matrices. Reports C = M + L_in + L_out.  A scalar multiplication is counted as 1; negations are free."""
import sys, glob, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load
from circuit import algorithm_circuits, slp_matrix, multiply

def costs(path):
    U, V, W, name = load(path); M = len(U)
    cu, cv, cw = algorithm_circuits(U, V, W)
    exact = (slp_matrix(*cu, 16) == U and slp_matrix(*cv, 16) == V and
             slp_matrix(*cw, M) == [[W[t][c] for t in range(M)] for c in range(16)])
    rng = random.Random(1); ok = True
    for _ in range(20):
        a = [rng.randint(-50, 50) for _ in range(16)]; b = [rng.randint(-50, 50) for _ in range(16)]
        ref = [sum(a[4*i+k]*b[4*k+j] for k in range(4)) for i in range(4) for j in range(4)]
        ok &= (multiply((cu, cv, cw), a, b) == ref)
    return dict(name=Path(path).name, M=M, Lin=len(cu[0])+len(cv[0]), Lout=len(cw[0]), exact=exact, ok=ok)

if __name__ == "__main__":
    print(f"{'file':34s} {'M':>3s} {'L_in':>5s} {'L_out':>6s} {'C':>5s}  circuits-exact  A@B-test")
    bad = 0
    for p in sorted(glob.glob(str(Path(__file__).resolve().parents[2] / "data" / "*.json"))):
        r = costs(p); bad += (not r["exact"]) + (not r["ok"])
        print(f"{r['name']:34s} {r['M']:3d} {r['Lin']:5d} {r['Lout']:6d} {r['M']+r['Lin']+r['Lout']:5d}  {str(r['exact']):>14s}  {str(r['ok']):>8s}")
    print("FAILURES:", bad)
    sys.exit(0 if bad == 0 else 1)
