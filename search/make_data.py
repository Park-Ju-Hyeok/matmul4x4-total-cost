#!/usr/bin/env python3
"""Writes the exact integer decompositions in ../data/ (rows = terms; U,V,W as strings).  Needs only fmm.py / wino.py."""
import io, contextlib, json
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
    from wino import winograd
from fmm import classical, strassen, kron, verify
S = strassen(); Wn = winograd(); C2 = classical(2)
out = Path(__file__).resolve().parents[1] / "data"; out.mkdir(exist_ok=True)

def hybrid(k):
    """outer Winograd 2x2 on 2x2 blocks; the inner 2x2 product of outer term t uses Winograd for t < k, classical otherwise."""
    D = []
    for t, term in enumerate(Wn):
        D += kron([term], 2, Wn if t < k else C2, 2)
    return D

def dump(fname, name, D):
    assert verify(D, 4), name
    d = {"name": name, "convention": "rows = terms; a=4i+k, b=4k+j, c=4i+j (row-major); (AB)_c = sum_t (U_t.a)(V_t.b) W_tc",
         **{key: [[str(x) for x in D[t][i]] for t in range(len(D))] for i, key in enumerate("UVW")}}
    json.dump(d, open(out / fname, "w"))
    print(fname, len(D))

dump("classical_r64.json", "classical algorithm", classical(4))
dump("strassen_sq_r49.json", "Strassen (x) Strassen", kron(S, 2, S, 2))
for k in range(8):
    D = hybrid(k)
    dump(f"hybrid_k{k}_r{len(D)}.json",
         f"outer Winograd 2x2 on blocks, inner Winograd on the first {k} of 7 block products, classical on the rest" + (" (= Winograd (x) Winograd)" if k == 7 else ""), D)
