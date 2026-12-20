#!/usr/bin/env python3
"""Exact check of the facts behind Lemma 2 (monomial side => M >= 64) and its approximate version (Lemma 3)."""
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import tensor
T = tensor()
def rank(Mx):
    A = [[F(x) for x in r] for r in Mx]; rk = 0; rows = len(A); cols = len(A[0])
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if A[r][c] != 0), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]
        for r in range(rows):
            if r != rk and A[r][c] != 0:
                f = A[r][c]/A[rk][c]; A[r] = [x - f*y for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk
def partial_perm(Mx):
    return (all(sum(1 for x in r if x) <= 1 for r in Mx) and
            all(sum(1 for r in Mx if r[c]) <= 1 for c in range(len(Mx[0]))) and
            all(x in (0, 1) for r in Mx for x in r))
okB = okA = True
for q in range(16):
    SB = [[T[a][q][c] for c in range(16)] for a in range(16)]      # slice with B-index q: (A index) x (C index)
    SA = [[T[q][b][c] for c in range(16)] for b in range(16)]      # slice with A-index q: (B index) x (C index)
    okB &= (rank(SB) == 4 and partial_perm(SB)); okA &= (rank(SA) == 4 and partial_perm(SA))
print("B-index slices: all 16 have rank 4 and are 0/1 partial permutation matrices:", okB)
print("A-index slices: all 16 have rank 4 and are 0/1 partial permutation matrices:", okA)
print("=> Lemma 2: if every B-form (or every A-form) is a monomial, M >= 4*16 = 64.")
print("=> a partial permutation matrix has all nonzero singular values equal to 1, so the best rank-3 approximation of a")
print("   slice has Frobenius error exactly 1; ||T||_F = sqrt(64) = 8 (T has 64 entries equal to 1), hence relative error >= 1/8 = 12.5%.")
nnz = sum(1 for a in range(16) for b in range(16) for c in range(16) if T[a][b][c])
print("number of nonzero entries of T (||T||_F^2):", nnz)
sys.exit(0 if (okA and okB and nnz == 64) else 1)
