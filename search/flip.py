import random, math, sys, time
from collections import defaultdict
from fmm import classical, verify, paar, nonmono_forms

N=4; D=16
def norm(x):
    for c in x:
        if c: return (x,1) if c>0 else (tuple(-t for t in x),-1)
    return (x,1)
def nonmono(k): return sum(1 for c in k if c)>1

class State:
    def __init__(s,terms):
        s.t={}; s.nid=0
        s.idx=[defaultdict(set) for _ in range(3)]
        s.fc=[defaultdict(int),defaultdict(int)]
        for u,v,w in terms: s.add((tuple(u),tuple(v),tuple(w)))
    def add(s,term):
        i=s.nid; s.nid+=1; s.t[i]=term
        for p in range(3):
            k=norm(term[p])[0]; s.idx[p][k].add(i)
            if p<2 and nonmono(k): s.fc[p][k]+=1
        return i
    def rem(s,i):
        term=s.t.pop(i)
        for p in range(3):
            k=norm(term[p])[0]; s.idx[p][k].discard(i)
            if not s.idx[p][k]: del s.idx[p][k]
            if p<2 and nonmono(k):
                s.fc[p][k]-=1
                if s.fc[p][k]==0: del s.fc[p][k]
        return term
    def M(s): return len(s.t)
    def F(s): return len(s.fc[0])+len(s.fc[1])
    def P(s): return 2*s.M()-16+s.F()

def vadd(a,b,sg=1): return tuple(x+sg*y for x,y in zip(a,b))
def small(v): return all(abs(c)<=2 for c in v)
def zero(v): return not any(v)

def reduce_term(s,i):
    """merge term i with any term sharing two factors (up to sign)."""
    if i not in s.t: return
    t=s.t[i]
    keys=[norm(t[p])[0] for p in range(3)]
    for p,q,r in ((0,1,2),(0,2,1),(1,2,0)):
        cand=(s.idx[p][keys[p]]&s.idx[q][keys[q]])-{i}
        if cand:
            j=next(iter(cand)); tj=s.t[j]
            sp=norm(t[p])[1]*norm(tj[p])[1]; sq=norm(t[q])[1]*norm(tj[q])[1]
            # tj = (sp*S)⊗(sq*Q)⊗R_j  -> sp*sq * S⊗Q⊗Rj
            newr=vadd(t[r],tj[r],sp*sq)
            old=[s.rem(i),s.rem(j)]
            if not zero(newr):
                nt=list(t); nt[r]=newr
                ni=s.add(tuple(nt)); reduce_term(s,ni)
            else:
                # both terms cancelled: neighbors may now merge; nothing more to do
                pass
            return True
    return False

def step(s,T):
    i=random.choice(list(s.t)) if len(s.t)<400 else None
    ti=s.t[i]
    p=random.randrange(3)
    k=norm(ti[p])[0]
    grp=s.idx[p][k]
    if len(grp)<2: return
    j=random.choice(list(grp-{i}))
    tj=s.t[j]
    sg=norm(ti[p])[1]*norm(tj[p])[1]
    q,r=random.sample([x for x in range(3) if x!=p],2)
    # j' = (S_i, sg*Q_j, R_j)
    Qj=tuple(sg*c for c in tj[q])
    newQi=vadd(ti[q],Qj); newRj=vadd(tj[r],ti[r],-1)
    if not (small(newQi) and small(newRj)): return
    before=s.P()
    oi=s.rem(i); oj=s.rem(j)
    ids=[]
    a=list(oi); b=[None]*3
    b[p]=oi[p]; b[q]=Qj; b[r]=newRj
    a[q]=newQi
    new=[]
    if not zero(newQi): new.append(tuple(a))
    if not zero(newRj): new.append(tuple(b))
    for nt in new: ids.append(s.add(nt))
    after=s.P()
    d=after-before
    if d<=0 or random.random()<math.exp(-d/T):
        for ii in ids: reduce_term(s,ii)
    else:
        for ii in ids: s.rem(ii)
        s.add(oi); s.add(oj)

def run(seed,secs,T):
    random.seed(seed)
    s=State(classical(4))
    best=(s.P(),s.M(),s.F(),None); bestM=(s.M(),s.P())
    t0=time.time(); it=0
    while time.time()-t0<secs:
        for _ in range(200):
            step(s,T); it+=1
        P=s.P()
        if P<best[0]: best=(P,s.M(),s.F(),[tuple(x) for x in s.t.values()])
        if s.M()<bestM[0]: bestM=(s.M(),P)
    return seed,T,it,best,bestM

if __name__=="__main__":
    import multiprocessing as mp
    secs=int(sys.argv[1])
    jobs=[(1,secs,0.3),(2,secs,0.6),(3,secs,1.0),(4,secs,1.5)]
    with mp.Pool(4) as pool: res=pool.starmap(run,jobs)
    for seed,T,it,best,bestM in res:
        print(f"seed={seed} T={T} steps={it} bestP={best[0]} (M={best[1]},F={best[2]}) minM={bestM[0]} (P there={bestM[1]})")
        if best[3] is not None and best[0]<112:
            print("  !!! P<112 candidate; verifying…", verify([(list(a),list(b),list(c)) for a,b,c in best[3]],4))
