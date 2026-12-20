import io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()):
    from fmm import paar
from ternary import *
print(f"{'size':>7s} {'zeros':>5s} {'naive':>7s} {'Paar(greedy)':>13s} {'t(s)':>6s} {'FourRussians':>13s} {'best k':>6s}")
for n in (32,64):
    for p0 in (1/3,):
        W=rand_ternary(n,n,p0,seed=n)
        t0=time.time(); pa=paar([list(map(int,r)) for r in W]); dt=time.time()-t0
        res=best_k(W,ks=range(2,7)); k=min(res,key=res.get)
        print(f"{n:3d}x{n:<3d} {p0:5.2f} {naive_adds(W):7d} {pa:13d} {dt:6.1f} {res[k]:13d} {k:6d}")
