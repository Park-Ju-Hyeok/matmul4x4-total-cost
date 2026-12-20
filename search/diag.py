from flip import *
import random,time
for T in (3,10,1e9):
    random.seed(7); s=State(classical(4))
    t0=time.time(); minM=64; maxF=0; accepted_moves=0
    traj=[]
    it=0
    while time.time()-t0<25:
        for _ in range(500): step(s,T); it+=1
        minM=min(minM,s.M()); maxF=max(maxF,s.F())
        if it%50000==0: traj.append((s.M(),s.F(),s.P()))
    print(f"T={T:g} steps={it} minM={minM} maxF={maxF} final(M,F,P)={s.M(),s.F(),s.P()} traj={traj[:6]}")
    # sanity: state must still be a valid algorithm
    print("  still valid:",verify([(list(a),list(b),list(c)) for a,b,c in s.t.values()],4))
