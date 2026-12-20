from flip import *
import flip, random, time
for T in (0.5,2,1e9):
    hits=[]
    for seed in range(5):
        random.seed(seed); s=State(classical(2)); t0=time.time(); it=0; found=None
        while time.time()-t0<8 and found is None:
            for _ in range(200): step(s,T); it+=1
            if s.M()<=7: found=it
        hits.append(found)
    print(f"2x2 T={T:g}: steps until M<=7 per seed = {hits}")
