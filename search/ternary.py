import numpy as np, random, time, sys

def naive_adds(W):
    return int(sum(max(int((r!=0).sum())-1,0) for r in W))

def build_circuit(W,k):
    """Four-Russians style additions-only circuit for y=W x, W in {-1,0,1}. Returns (ops, outputs, n_inputs).
    ops: list of (a, b, sgn): new_var = var[a] + sgn*var[b]. Outputs: per row (var or None, sign)."""
    m,n=W.shape; ops=[]; nxt=[n]
    memo={}
    def newvar(a,b,sg):
        ops.append((a,b,sg)); v=nxt[0]; nxt[0]+=1; return v
    def get(blk,patt):
        nz=[j for j,c in enumerate(patt) if c]
        if not nz: return None
        if len(nz)==1:
            return (blk*k+nz[0], patt[nz[0]])
        s=1 if patt[nz[0]]>0 else -1
        norm=tuple(c*s for c in patt)
        key=(blk,norm)
        if key in memo:
            v,ps=memo[key]; return (v,s*ps)
        j=nz[-1]; c=norm[j]
        prefix=tuple(norm[t] if t!=j else 0 for t in range(len(norm)))
        pv,ps=get(blk,prefix)
        v=newvar(pv,blk*k+j,ps*c)          # var_pv + (ps*c)*x_j
        memo[key]=(v,ps)
        return (v,s*ps)
    outs=[]
    for i in range(m):
        terms=[]
        for b in range(0,n,k):
            blk=b//k; patt=tuple(int(c) for c in W[i,b:b+k])
            if len(patt)<k: patt=patt+(0,)*(k-len(patt))
            t=get(blk,patt)
            if t: terms.append(t)
        if not terms: outs.append((None,1)); continue
        acc,sa=terms[0]
        for v,sb in terms[1:]:
            # sa*acc + sb*v = sa*(acc + (sa*sb)*v)
            acc=newvar(acc,v,sa*sb)
        outs.append((acc,sa))
    return ops,outs,n

def evaluate(ops,outs,n,x):
    val=list(x)+[0]*len(ops)
    for idx,(a,b,sg) in enumerate(ops): val[n+idx]=val[a]+sg*val[b]
    return [0 if v is None else s*val[v] for v,s in outs]

def best_k(W,ks=range(2,10)):
    res={}
    for k in ks:
        ops,_,_=build_circuit(W,k); res[k]=len(ops)
    return res

def rand_ternary(m,n,p0,seed):
    rng=np.random.default_rng(seed)
    q=(1-p0)/2
    return rng.choice([-1,0,1],size=(m,n),p=[q,p0,q])

if __name__=="__main__":
    print(f"{'size':>9s} {'zeros':>6s} {'naive adds':>11s} {'best k':>6s} {'FR adds':>9s} {'ratio':>6s}  verified")
    for (m,n) in [(128,128),(256,256),(512,512),(1024,1024)]:
        for p0 in (1/3,0.5):
            W=rand_ternary(m,n,p0,seed=m)
            nv=naive_adds(W)
            res=best_k(W,ks=range(3,9) if m<=512 else range(5,8))
            k=min(res,key=res.get)
            ops,outs,nin=build_circuit(W,k)
            rng=np.random.default_rng(1); x=[int(v) for v in rng.integers(-1000,1000,size=n)]
            ok = evaluate(ops,outs,nin,x)==[int(v) for v in (W@np.array(x))]
            print(f"{m:4d}x{n:<4d} {p0:6.2f} {nv:11d} {k:6d} {len(ops):9d} {len(ops)/nv:6.2f}  {ok}")
            sys.stdout.flush()
