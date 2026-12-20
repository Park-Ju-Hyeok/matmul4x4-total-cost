from flip import *
import random, time
def P2(s): return 2*s.M()-4+s.F()
best={}  # M -> min P2 seen
random.seed(11); T=2.0
for rep in range(6):
    s=State(classical(2)); t0=time.time()
    while time.time()-t0<8:
        for _ in range(200): step(s,T)
        M=s.M(); p=P2(s)
        if M not in best or p<best[M][0]: best[M]=(p,s.F())
print("2x2: M -> (min lower bound 2M-4+F, F)  [classical: M=8 -> 12]")
for M in sorted(best): print(" M=%d  bound=%d  F=%d"%(M,*best[M]))
