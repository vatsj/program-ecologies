"""Response game (RS, 2026-12-14): start at profile a, single players get turns by mu, payoff = long-run law of
the profile. Example where a is a strict strong Nash of the base game but the pair gains by cycling. PROOFS P20."""
import numpy as np
u={('U','L'):(1,1),('U','R'):(3,0),('D','L'):(0,3),('D','R'):(0.9,0.9)}; X=list(u)
def value(r1,r2,p1,start=('U','L'),n=6000):
    M=np.zeros((4,4))
    for i,(a,b) in enumerate(X):
        M[i,X.index((r1[b],b))]+=p1; M[i,X.index((a,r2[a]))]+=1-p1
    d=np.zeros(4); d[X.index(start)]=1
    for _ in range(n): d=d@M
    return np.round(sum(d[i]*np.array(u[x]) for i,x in enumerate(X)),3)
const=({'L':'U','R':'U'},{'U':'L','D':'L'})
cyc_a=({'L':'U','R':'D'},{'U':'R','D':'L'})      # (U,L) -> (U,R) -> (D,R) -> (D,L) -> (U,L)
cyc_b=({'L':'D','R':'U'},{'U':'L','D':'R'})      # the reverse cycle
for p1 in (0.1,0.3,0.5,0.7,0.9):
    print('p1',p1,'constants',value(*const,p1),'cycle',value(*cyc_a,p1),'reverse cycle',value(*cyc_b,p1))
