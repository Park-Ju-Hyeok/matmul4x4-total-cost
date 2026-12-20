from fmm import *
def winograd():
    U=[(1,0,0,0),(0,1,0,0),(1,1,-1,-1),(0,0,0,1),(0,0,1,1),(-1,0,1,1),(1,0,-1,0)]
    V=[(1,0,0,0),(0,0,1,0),(0,0,0,1),(1,-1,-1,1),(-1,1,0,0),(1,-1,0,1),(0,-1,0,1)]
    W=[(1,1,1,1),(1,0,0,0),(0,1,0,0),(0,0,-1,0),(0,1,0,1),(0,1,1,1),(0,0,1,1)]
    return [(list(u),list(v),list(w)) for u,v,w in zip(U,V,W)]
Wn=winograd(); C2=classical(2)
assert verify(Wn,2)
report("Winograd^2 (49)",kron(Wn,2,Wn,2),4)
report("outer-Wino/inner-classical (56)",kron(Wn,2,C2,2),4)
report("outer-classical/inner-Wino (56)",kron(C2,2,Wn,2),4)
