"""T(A,B)=AB for general 4x4 A,B (16 x 16 x 16), built from the definition. Standard library only.
Index conventions: a = 4*i+k (entry A_ik), b = 4*k+j (entry B_kj), c = 4*i+j (entry (AB)_ij)."""
def tensor():
    T = [[[0]*16 for _ in range(16)] for _ in range(16)]
    for a in range(16):
        A = [[1 if 4*i+k == a else 0 for k in range(4)] for i in range(4)]
        for b in range(16):
            B = [[1 if 4*k+j == b else 0 for j in range(4)] for k in range(4)]
            for i in range(4):
                for j in range(4):
                    T[a][b][4*i+j] = sum(A[i][k]*B[k][j] for k in range(4))
    return T

def load(path):
    """Load a decomposition file (rows = terms); returns integer matrices U, V, W (M x 16 each)."""
    import json
    from fractions import Fraction as F
    d = json.load(open(path))
    out = []
    for key in "UVW":
        rows = [[F(s) for s in row] for row in d[key]]
        if any(x.denominator != 1 for r in rows for x in r):
            raise ValueError("non-integer coefficient in " + str(path))
        out.append([[int(x) for x in r] for r in rows])
    return out[0], out[1], out[2], d.get("name", "")

def nonmonomial_forms(rows):
    """Distinct input linear forms with >= 2 nonzero coefficients, identified up to sign."""
    S = set()
    for x in rows:
        nz = [c for c in x if c]
        if len(nz) <= 1: continue
        first = next(c for c in x if c)
        s = 1 if first > 0 else -1
        S.add(tuple(c*s for c in x))
    return S
