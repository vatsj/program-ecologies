"""Single-player turns (notes/2026-12-12-substructure.md) on Battle of the Sexes. A response function is
(opening, reply to A, reply to B). Payoff = long-run law of the profile. Lists profiles from which no single
player and no pair strictly gains by rewriting."""
import itertools, numpy as np, sys
u={('A','A'):(2,1),('B','B'):(1,2),('A','B'):(0,0),('B','A'):(0,0)}
F=list(itertools.product('AB',repeat=3)); idx={'A':1,'B':2}
def value(f1,f2,p1):
    S=[(None,None)]+[(a,None) for a in 'AB']+[(None,b) for b in 'AB']+list(u)
    M=np.zeros((len(S),len(S)))
    for i,(a,b) in enumerate(S):
        na=f1[0] if b is None else f1[idx[b]]; nb=f2[0] if a is None else f2[idx[a]]
        M[i,S.index((na,b))]+=p1; M[i,S.index((a,nb))]+=1-p1
    d=np.zeros(len(S)); d[0]=1; acc=np.zeros(len(S))
    for t in range(600):
        d=d@M
        if t>=200: acc+=d
    acc/=400
    return sum(acc[S.index(s)]*np.array(u[s]) for s in u)
for p1 in (0.5,0.8):
    V={(f,g):value(f,g,p1) for f in F for g in F}; eps=1e-9; out={}
    for (f,g),v in V.items():
        if any(V[(f2,g)][0]>v[0]+eps for f2 in F) or any(V[(f,g2)][1]>v[1]+eps for g2 in F): continue
        if any(w[0]>v[0]+eps and w[1]>v[1]+eps for w in V.values()): continue
        out.setdefault(tuple(np.round(v,3)),[]).append((''.join(f),''.join(g)))
    print('p1 =',p1,'stable payoffs:',{k:len(v) for k,v in out.items()})
    print('   both "open with favourite, then match":',np.round(V[(('A','A','B'),('B','A','B'))],3))
