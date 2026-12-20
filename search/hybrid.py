import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from wino import winograd
from fmm import classical, kron, verify, paar
Wn=winograd(); C2=classical(2)

def hybrid(k):
    """outer Winograd on 2x2 blocks; inner block-product t uses Winograd for t<k, classical otherwise."""
    D=[]
    for t,term in enumerate(Wn):
        inner = Wn if t<k else C2
        D+=kron([term],2,inner,2)
    return D

def cost(D):
    M=len(D)
    Lin=paar([u for u,_,_ in D])+paar([v for _,v,_ in D])
    Lout=paar([[D[t][2][c] for t in range(M)] for c in range(16)])
    return M,Lin+Lout

rows=[]
M,A=cost(classical(4)); rows.append(("classical",M,A))
for k in range(8):
    D=hybrid(k); ok=verify(D,4); M,A=cost(D)
    rows.append((f"outer-Wino + {k} Wino-inner",M,A)); assert ok
print(f"{'algorithm':28s} {'M':>3s} {'adds':>5s} {'M+adds (w=1)':>12s}")
for n,M,A in rows: print(f"{n:28s} {M:3d} {A:5d} {M+A:12d}")

# user's fused 56 (verified earlier by user): 56 mults, 84 adds ; reported 48-mult alg: 48 mults, 204 other ops
extra=[("fused 56 (user's 140)",56,84),("48-mult alg (reported, unverified here)",48,204)]
algs=[(n,M,A) for n,M,A in rows]+extra
print("\nBest algorithm by weight w (cost = w*M + adds):")
prev=None
import numpy as np
for w in np.arange(1,60.01,0.25):
    best=min(algs,key=lambda x:w*x[1]+x[2])
    if best[0]!=prev:
        print(f"  from w={w:5.2f}: {best[0]:40s} cost={w*best[1]+best[2]:.1f}  (classical={64*w+48:.1f})")
        prev=best[0]
