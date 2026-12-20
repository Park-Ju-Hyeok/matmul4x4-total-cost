import itertools
from collections import Counter

def classical(n):
    D=[]
    for i in range(n):
        for k in range(n):
            for j in range(n):
                u=[0]*(n*n); v=[0]*(n*n); w=[0]*(n*n)
                u[i*n+k]=1; v[k*n+j]=1; w[i*n+j]=1
                D.append((u,v,w))
    return D

def strassen():
    # a11,a12,a21,a22 = 0..3 ; same for b, c
    U=[(1,0,0,1),(0,0,1,1),(1,0,0,0),(0,0,0,1),(1,1,0,0),(-1,0,1,0),(0,1,0,-1)]
    V=[(1,0,0,1),(1,0,0,0),(0,1,0,-1),(-1,0,1,0),(0,0,0,1),(1,1,0,0),(0,0,1,1)]
    W=[(1,0,0,1),(0,0,1,-1),(0,1,0,1),(1,0,1,0),(-1,1,0,0),(0,0,0,1),(1,0,0,0)]
    return [(list(u),list(v),list(w)) for u,v,w in zip(U,V,W)]

def kron(D1,n1,D2,n2):
    n=n1*n2; out=[]
    def lift(x1,x2):
        r=[0]*(n*n)
        for i1 in range(n1):
            for k1 in range(n1):
                a=x1[i1*n1+k1]
                if a==0: continue
                for i2 in range(n2):
                    for k2 in range(n2):
                        b=x2[i2*n2+k2]
                        if b: r[(i1*n2+i2)*n+(k1*n2+k2)]=a*b
        return r
    for (u1,v1,w1) in D1:
        for (u2,v2,w2) in D2:
            out.append((lift(u1,u2),lift(v1,v2),lift(w1,w2)))
    return out

def verify(D,n):
    # T[(i,k),(k2,j),(i2,j2)] = [i==i2][k==k2][j==j2]  -- exact integer check of all n^6 entries
    N=n*n
    for a in range(N):
        i,k=divmod(a,n)
        for b in range(N):
            k2,j=divmod(b,n)
            for c in range(N):
                i2,j2=divmod(c,n)
                want=1 if (i==i2 and k==k2 and j==j2) else 0
                got=sum(u[a]*v[b]*w[c] for u,v,w in D)
                if got!=want: return False
    return True

def nonmono_forms(vecs):
    S=set()
    for x in vecs:
        nz=[(i,c) for i,c in enumerate(x) if c]
        if len(nz)<=1: continue
        s=1 if nz[0][1]>0 else -1
        S.add(tuple(c*s for c in x))
    return S

def paar(rows):
    """greedy common-subexpression elimination for +-1 matrices; returns #additions"""
    rows=[{i:c for i,c in enumerate(r) if c} for r in rows]
    # dedupe identical rows (up to sign) first
    seen=set(); uniq=[]
    for r in rows:
        if len(r)<=1: continue
        key=tuple(sorted(r.items())); s=-1 if list(sorted(r.items()))[0][1]<0 else 1
        key=tuple((i,c*s) for i,c in sorted(r.items()))
        if key in seen: continue
        seen.add(key); uniq.append(dict(key))
    rows=uniq; nv=10**6; adds=0
    while True:
        cnt=Counter()
        for r in rows:
            ks=sorted(r)
            for x,y in itertools.combinations(ks,2):
                cnt[(x,y,r[x]*r[y])]+=1
        if not cnt: break
        (x,y,s),m=cnt.most_common(1)[0]
        if m<2: break
        adds+=1; nv+=1
        for r in rows:
            if x in r and y in r and r[x]*r[y]==s:
                cx=r[x]; del r[x]; del r[y]; r[nv]=cx
    adds+=sum(len(r)-1 for r in rows)
    return adds

def report(name,D,n):
    ok=verify(D,n)
    M=len(D)
    FA=nonmono_forms([u for u,_,_ in D]); FB=nonmono_forms([v for _,v,_ in D])
    F=len(FA)+len(FB)
    lb=2*M-n*n+F
    Lin=paar([u for u,_,_ in D])+paar([v for _,v,_ in D])
    # output: rows = C entries, columns = products
    Wm=[[D[t][2][c] for t in range(M)] for c in range(n*n)]
    Lout=paar(Wm)
    print(f"{name:34s} verify={ok!s:5s} M={M:3d} F={F:3d} lowerbound={lb:4d} | greedy Lin={Lin:3d} Lout={Lout:3d} C={M+Lin+Lout:4d}")
    return M,F,lb

if __name__=="__main__":
    S=strassen(); C2=classical(2)
    assert verify(S,2) and verify(C2,2)
    report("classical 4x4",classical(4),4)
    report("Strassen^2 (49)",kron(S,2,S,2),4)
    report("outer-Strassen/inner-classical (56)",kron(S,2,C2,2),4)
    report("outer-classical/inner-Strassen (56)",kron(C2,2,S,2),4)
