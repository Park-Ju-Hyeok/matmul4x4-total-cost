#!/usr/bin/env python3
"""Additions-only circuits for y = W x with W in {-1,0,1}^(n x n) (fixed weights, e.g. BitNet-style layers). Standard library only.
(1) small sizes: greedy Paar CSE vs Four-Russians-style circuit.   (2) larger sizes: Four-Russians-style circuit.
Four-Russians-style: split the columns into blocks of k; every needed +-1/0 pattern of a block is built once (prefix trie, one
addition per new pattern with >= 2 nonzeros) and shared by all rows; each row then sums its block values.
Correctness: sizes <= 256 are checked EXACTLY (evaluation on all n unit vectors); n = 512 by 3 random integer vectors."""
import random, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuit import paar_slp, eval_slp, slp_matrix

def rand_ternary(m, n, p0, seed):
    rng = random.Random(seed); q = (1-p0)/2
    return [[0 if (u := rng.random()) < p0 else (-1 if u < p0+q else 1) for _ in range(n)] for _ in range(m)]

def naive_adds(W): return sum(max(sum(1 for c in r if c)-1, 0) for r in W)

def fr_circuit(W, k):
    m, n = len(W), len(W[0]); ops = []; memo = {}
    def newvar(a, b, sg): ops.append((a, b, sg)); return n+len(ops)-1
    def get(blk, patt):
        nz = [j for j, c in enumerate(patt) if c]
        if not nz: return None
        if len(nz) == 1: return (blk*k+nz[0], patt[nz[0]])
        s = 1 if patt[nz[0]] > 0 else -1
        norm = tuple(c*s for c in patt); key = (blk, norm)
        if key in memo: v, ps = memo[key]; return (v, s*ps)
        j = nz[-1]; c = norm[j]
        pv, ps = get(blk, tuple(norm[t] if t != j else 0 for t in range(len(norm))))
        v = newvar(pv, blk*k+j, ps*c); memo[key] = (v, ps)
        return (v, s*ps)
    refs = []
    for i in range(m):
        terms = []
        for b in range(0, n, k):
            patt = tuple(W[i][b:b+k]); patt += (0,)*(k-len(patt))
            t = get(b//k, patt)
            if t: terms.append(t)
        if not terms: refs.append(None); continue
        acc, sa = terms[0]
        for v, sb in terms[1:]: acc = newvar(acc, v, sa*sb)
        refs.append((acc, sa))
    return ops, refs

def check(ops, refs, W, exact):
    n = len(W[0])
    if exact: return slp_matrix(ops, refs, n) == [list(r) for r in W]
    rng = random.Random(7)
    for _ in range(3):
        x = [rng.randint(-10**6, 10**6) for _ in range(n)]
        if eval_slp(ops, refs, x) != [sum(w*xi for w, xi in zip(r, x)) for r in W]: return False
    return True

print("(1) greedy Paar CSE vs Four-Russians-style, zeros = 1/3")
print(f"{'size':>9s} {'naive':>8s} {'Paar':>8s} {'t(s)':>6s} {'FR':>8s} {'best k':>6s}  exact-check(Paar,FR)")
for n in (32, 64):
    W = rand_ternary(n, n, 1/3, n); t0 = time.time(); ops, refs = paar_slp(W, n); dt = time.time()-t0
    res = {k: fr_circuit(W, k) for k in range(2, 7)}; k = min(res, key=lambda q: len(res[q][0]))
    print(f"{n:4d}x{n:<4d} {naive_adds(W):8d} {len(ops):8d} {dt:6.1f} {len(res[k][0]):8d} {k:6d}  {check(ops, refs, W, True)}, {check(*res[k], W, True)}")
print("\n(2) Four-Russians-style circuits, best k in 3..7")
print(f"{'size':>9s} {'zeros':>5s} {'naive':>8s} {'k':>2s} {'FR adds':>8s} {'ratio':>6s}  verified")
allok = True
for n in (128, 256, 512):
    for p0 in (1/3, 0.5):
        W = rand_ternary(n, n, p0, n); ks = range(3, 8) if n <= 256 else range(4, 7)
        res = {k: fr_circuit(W, k) for k in ks}; k = min(res, key=lambda q: len(res[q][0]))
        ok = check(*res[k], W, exact=(n <= 256)); allok &= ok
        print(f"{n:4d}x{n:<4d} {p0:5.2f} {naive_adds(W):8d} {k:2d} {len(res[k][0]):8d} {len(res[k][0])/naive_adds(W):6.2f}  {ok}" + ("  (exact)" if n <= 256 else "  (3 random vectors)"))
sys.exit(0 if allok else 1)
