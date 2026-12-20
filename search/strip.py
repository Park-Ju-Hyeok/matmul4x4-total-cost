import io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()):
    from fmm import paar
from ternary import *
n=256; W=rand_ternary(n,n,1/3,seed=256)
nv=naive_adds(W); res=best_k(W,ks=range(3,7)); k=min(res,key=res.get)
print(f"256x256 zeros=1/3: naive={nv}  FourRussians(k={k})={res[k]}")
for s in (32,):
    t0=time.time(); tot=0
    for c in range(0,n,s):
        sub=W[:,c:c+s]
        tot+=paar([list(map(int,r)) for r in sub])
    tot+=n*(n//s-1)       # sum the strip partial results per row
    print(f"  Paar on column strips of width {s}: {tot}  ({time.time()-t0:.0f}s)  ratio vs naive {tot/nv:.2f}")
