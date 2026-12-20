import numpy as np, time
n=4; N=16
T=np.zeros((N,N,N))
for i in range(n):
    for k in range(n):
        for j in range(n): T[i*n+k,k*n+j,i*n+j]=1
nT=np.linalg.norm(T)   # = 8

def als(r,iters,rng,lam=1e-3):
    U=rng.normal(size=(N,r)); V=rng.normal(size=(N,r)); W=rng.normal(size=(N,r))
    T0=T.reshape(N,N*N); T1=np.transpose(T,(1,0,2)).reshape(N,N*N); T2=np.transpose(T,(2,0,1)).reshape(N,N*N)
    def kr(a,b): return np.einsum('ir,jr->ijr',a,b).reshape(-1,a.shape[1])
    for it in range(iters):
        l=lam*(0.98**it)+1e-9
        for which in range(3):
            if which==0: A,B,Tm=V,W,T0
            elif which==1: A,B,Tm=U,W,T1
            else: A,B,Tm=U,V,T2
            K=kr(A,B); G=K.T@K+l*np.eye(r)
            X=np.linalg.solve(G,K.T@Tm.T).T
            if which==0: U=X
            elif which==1: V=X
            else: W=X
    R=np.einsum('ir,jr,kr->ijk',U,V,W)
    return np.linalg.norm(T-R)/nT,(U,V,W)

rng=np.random.default_rng(0)
print("rank r | best relative Frobenius error over restarts")
for r in (24,28,32,36,40,44,48):
    t0=time.time(); best=9
    for s in range(12):
        e,_=als(r,400,rng)
        best=min(best,e)
    print(f"  r={r}:  {best*100:6.2f}%   ({time.time()-t0:.0f}s)")
# slice singular values (approximate-lemma check)
S=np.zeros((16,16))
for i in range(4): S[i*4+0,i*4+0]=1   # q=(k=0,j=0): rows p=(i,k=0), cols c=(i,j=0)
print("slice singular values for one B-column q:",np.linalg.svd(S,compute_uv=False)[:4])
