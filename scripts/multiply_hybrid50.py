#!/usr/bin/env python3
"""Usage example: multiply two 4x4 matrices with the 50-multiplication hybrid algorithm (data/hybrid_k6_r50.json),
once directly from the coefficients and once through the explicit additions-only circuits (verification/code/circuit.py)."""
import json, sys
from fractions import Fraction as F
from pathlib import Path
root = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(root/"verification"/"code"))
from common import load
from circuit import algorithm_circuits, multiply
U, V, W, name = load(root/"data"/"hybrid_k6_r50.json"); M = len(U)
a = [3, -1, 4, 1, -5, 9, 2, 6, 5, 3, -5, 8, 9, 7, -9, 3]      # A, row-major
b = [2, 7, -1, 8, 2, -8, 1, 8, 2, 8, 4, -5, 9, 0, 4, 5]       # B, row-major
prods = [sum(U[t][i]*a[i] for i in range(16)) * sum(V[t][j]*b[j] for j in range(16)) for t in range(M)]   # 50 products
c = [sum(W[t][o]*prods[t] for t in range(M)) for o in range(16)]
ref = [sum(a[4*i+k]*b[4*k+j] for k in range(4)) for i in range(4) for j in range(4)]
print("algorithm:", name); print("products used:", M)
print("direct (coefficients) equals A@B:", c == ref)
circ = algorithm_circuits(U, V, W)
print("circuit (additions-only, L_in + L_out =", len(circ[0][0])+len(circ[1][0])+len(circ[2][0]), ") equals A@B:", multiply(circ, a, b) == ref)
