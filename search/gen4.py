import random, time, sys
from flip import *
from fmm import classical, strassen, kron, verify, paar
from wino import winograd
S=strassen(); W=winograd(); C2=classical(2)
starts={"Strassen^2":kron(S,2,S,2),"Winograd^2":kron(W,2,W,2),"Wino-block56":kron(W,2,C2,2)}
SECS=int(sys.argv[1])
def real_cost(terms):
    D=[(list(a),list(b),list(c)) for a,b,c in terms]
    M=len(D)
    Lin=paar([u for u,_,_ in D])+paar([v for _,v,_ in D])
    Lout=paar([[D[t][2][c] for t in range(M)] for c in range(16)])
    return M+Lin+Lout
allbest={}
for name,T,seed in [("Strassen^2",2.0,1),("Winograd^2",2.0,2),("Wino-block56",2.0,3),("Winograd^2",5.0,4)]:
    random.seed(seed); s=State([tuple(map(tuple,t)) for t in starts[name]])
    best={}; t0=time.time(); it=0
    while time.time()-t0<SECS:
        for _ in range(200): step(s,T); it+=1
        M=s.M(); P=s.P()
        if M not in best or P<best[M][0]: best[M]=(P,s.F(),[tuple(x) for x in s.t.values()])
    print(f"\n[{name}, T={T}] steps={it}  start M={len(starts[name])} -> M range visited {min(best)}..{max(best)}")
    for M in sorted(best):
        if M<=60 or M in (64,):
            print(f"   M={M:3d}  min bound P={best[M][0]:4d}  (F={best[M][1]})")
    for M in best:
        if M not in allbest or best[M][0]<allbest[M][0]: allbest[M]=best[M]+(name,)
print("\n=== overall: lowest bound per M across all runs ===")
overallmin=min(v[0] for v in allbest.values())
for M in sorted(allbest):
    if M<=64: print(f"   M={M:3d} bound={allbest[M][0]:4d} (from {allbest[M][3]})")
# real cost for the best few states
print("\n=== real greedy-CSE circuit cost of lowest-bound states ===")
for M in sorted(allbest, key=lambda m: allbest[m][0])[:3]:
    terms=allbest[M][2]
    ok=verify([(list(a),list(b),list(c)) for a,b,c in terms],4)
    print(f"   M={M}: verified={ok}, bound={allbest[M][0]}, greedy real cost C={real_cost(terms)}")
print("\nany bound < 112 ?", overallmin<112, " (min bound =",overallmin,")")
