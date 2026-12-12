"""Two prisoner's dilemmas played at once (payoffs add). Leader-value equilibria with commitments to one action
and with commitments to a subset of own actions. notes/2026-12-12-substructure.md."""
import itertools, functools
T,R,P,S=5,3,1,0
pd={('C','C'):(R,R),('C','D'):(S,T),('D','C'):(T,S),('D','D'):(P,P)}
A=['CC','CD','DC','DD']
def u(x):
    a,b=x; g1=pd[(a[0],b[0])]; g2=pd[(a[1],b[1])]
    return (g1[0]+g2[0], g1[1]+g2[1])
def subsets(X, proper=True):
    X=list(X)
    for r in range(1,len(X)+(0 if proper else 1)):
        for c in itertools.combinations(X,r): yield frozenset(c)
def make(partial):
    @functools.lru_cache(None)
    def L(A1,A2):
        prof=[(a,b) for a in sorted(A1) for b in sorted(A2)]
        def forced(B1,B2):
            F=L(B1,B2)
            return F if F else tuple((a,b) for a in sorted(B1) for b in sorted(B2))   # nothing is narrowed
        out=[]
        for x in prof:
            ok=True
            # grand coalition commits to a profile
            if any(u(y)[0]>u(x)[0] and u(y)[1]>u(x)[1] for y in prof): ok=False
            # single player commits to a subset of own actions (singletons only if not partial)
            for i,(Ai,Aj) in enumerate(((A1,A2),(A2,A1))):
                if not ok: break
                if len(Ai)==1: continue
                for B in subsets(Ai):
                    if not partial and len(B)>1: continue
                    F=forced(B,A2) if i==0 else forced(A1,B)
                    if all(u(y)[i]>u(x)[i] for y in F): ok=False; break
            # pair commits to a proper product subset (partial only)
            if ok and partial:
                for B1 in subsets(A1,False):
                    for B2 in subsets(A2,False):
                        if (B1,B2)==(A1,A2) or len(B1)*len(B2)==1: continue
                        F=forced(B1,B2)
                        if all(u(y)[0]>u(x)[0] and u(y)[1]>u(x)[1] for y in F): ok=False; break
                    if not ok: break
            if ok: out.append(x)
        return tuple(out)
    return L
full=frozenset(A)
for name,partial in (('plain LVE (commit to one action)',False),('partial commitments (commit to a subset)',True)):
    L=make(partial)
    print(name)
    print('  full game:', [(x,u(x)) for x in L(full,full)])
    print('  player 2 bans C in game 2:', [(x,u(x)) for x in L(full,frozenset(['CD','DD']))])
    print('  both ban C in game 2:', [(x,u(x)) for x in L(frozenset(['CD','DD']),frozenset(['CD','DD']))])
    print('  player 1 pinned to CD:', [(x,u(x)) for x in L(frozenset(['CD']),full)])
