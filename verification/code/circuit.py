"""Additions-only straight-line programs (SLPs) for +-1 matrices, built by greedy common-subexpression
elimination (Paar). Standard library only.
SLP format: ops = [(a, b, sg), ...]; variable n+idx = var[a] + sg*var[b]; inputs are variables 0..n-1.
refs[i] = None (zero row) or (var, sign) meaning  row_i . x = sign * var   (negation is not counted)."""
import itertools
from collections import Counter

def paar_slp(rows, n):
    ops = []; nv = n
    keys = {}; work = []; rowinfo = []
    for r in rows:
        d = {i: c for i, c in enumerate(r) if c}
        if not d: rowinfo.append(None); continue
        if any(abs(c) != 1 for c in d.values()): raise ValueError("coefficients must be in {-1,0,1}")
        s = 1 if d[min(d)] > 0 else -1
        key = tuple(sorted((i, c*s) for i, c in d.items()))
        rowinfo.append((key, s))
        if len(d) > 1 and key not in keys:
            keys[key] = dict(key); work.append(key)
    D = [keys[k] for k in work]
    while True:
        cnt = Counter()
        for r in D:
            for x, y in itertools.combinations(sorted(r), 2):
                cnt[(x, y, r[x]*r[y])] += 1
        if not cnt: break
        (x, y, s), m = cnt.most_common(1)[0]
        if m < 2: break
        ops.append((x, y, s)); v = nv; nv += 1
        for r in D:
            if x in r and y in r and r[x]*r[y] == s:
                cx = r[x]; del r[x]; del r[y]; r[v] = cx
    final = {}
    for key, r in zip(work, D):
        items = sorted(r.items())
        acc, sa = items[0]
        for v, c in items[1:]:
            ops.append((acc, v, sa*c)); acc = nv; nv += 1
        final[key] = (acc, sa)
    refs = []
    for info in rowinfo:
        if info is None: refs.append(None); continue
        key, s = info
        if len(key) == 1: i, c = key[0]; refs.append((i, s*c))
        else: v, sa = final[key]; refs.append((v, s*sa))
    return ops, refs

def eval_slp(ops, refs, x):
    val = list(x)
    for a, b, sg in ops: val.append(val[a] + sg*val[b])
    return [0 if r is None else r[1]*val[r[0]] for r in refs]

def slp_matrix(ops, refs, n):
    """The exact linear map computed by the SLP, as a list of rows (evaluated on the n unit vectors)."""
    cols = [eval_slp(ops, refs, [1 if i == j else 0 for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(len(refs))]

def algorithm_circuits(U, V, W):
    M = len(U)
    cu = paar_slp(U, 16); cv = paar_slp(V, 16)
    cw = paar_slp([[W[t][c] for t in range(M)] for c in range(16)], M)
    return cu, cv, cw

def multiply(circ, a, b):
    (ou, ru), (ov, rv), (ow, rw) = circ
    fa = eval_slp(ou, ru, a); fb = eval_slp(ov, rv, b)
    m = [p*q for p, q in zip(fa, fb)]            # the M scalar multiplications
    return eval_slp(ow, rw, m)
