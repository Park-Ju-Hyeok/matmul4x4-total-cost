from als import *
import time
rng=np.random.default_rng(5)
print("long runs: 80 restarts x 1500 iterations")
for r in (49,48,47,46,44,40):
    t0=time.time(); best=9
    for s in range(80):
        e,_=als(r,1500,rng,lam=1e-2)
        best=min(best,e)
        if best<1e-6: break
    print(f"  r={r}: best error {best*100:7.3f}%  ({time.time()-t0:.0f}s)")
