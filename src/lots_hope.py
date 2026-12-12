"""Test of RS's hope under single-player turns (notes/2026-12-12-substructure.md) on random two-player 2x2 games:
is every LVE outcome (P15(b): weakly efficient, each player at least its leader value) the sure outcome of a
profile of response functions that no single player and no pair strictly gains by rewriting, for every mu?"""
import itertools, numpy as np, random, json
F=list(itertools.product((0,1),repeat=3))            # (opening, reply to 0, reply to 1)
S=[(None,None),(0,None),(1,None),(None,0),(None,1)]+list(itertools.product((0,1),repeat=2))
def laws(p1):
    L={}
    for f in F:
        for g in F:
            M=np.zeros((9,9))
            for i,(a,b) in enumerate(S):
                na=f[0] if b is None else f[1+b]; nb=g[0] if a is None else g[1+a]
                M[i,S.index((na,b))]+=p1; M[i,S.index((a,nb))]+=1-p1
            d=np.zeros(9); d[0]=1; acc=np.zeros(9)
            for t in range(400):
                d=d@M
                if t>=200: acc+=d
            L[(f,g)]=acc[5:]/200
    return L
MUS=(0.2,0.5,0.8); LAW={p:laws(p) for p in MUS}; X=list(itertools.product((0,1),repeat=2))
random.seed(20261212); n=3000; eps=1e-9
cnt=dict(games=0,lve_games=0,lve_outcomes=0,lve_stable_all_mu=0,lve_stable_some_mu=0,stable_set_same=0,stable_nonempty_all=0)
for _ in range(n):
    u={x:(random.random(),random.random()) for x in X}
    U=np.array([u[x] for x in X])
    def stable(p):
        V={k:l@U for k,l in LAW[p].items()}; out=set()
        for (f,g),v in V.items():
            if any(V[(f2,g)][0]>v[0]+eps for f2 in F) or any(V[(f,g2)][1]>v[1]+eps for g2 in F): continue
            if any(w[0]>v[0]+eps and w[1]>v[1]+eps for w in V.values()): continue
            out.add((f,g))
        return out
    st={p:stable(p) for p in MUS}
    br2=lambda a: max((0,1),key=lambda b:u[(a,b)][1]); br1=lambda b: max((0,1),key=lambda a:u[(a,b)][0])
    v1=max(u[(a,br2(a))][0] for a in (0,1)); v2=max(u[(br1(b),b)][1] for b in (0,1))
    lve=[x for x in X if u[x][0]>=v1-eps and u[x][1]>=v2-eps and not any(u[y][0]>u[x][0] and u[y][1]>u[x][1] for y in X)]
    cnt['games']+=1; cnt['lve_games']+=bool(lve); cnt['stable_set_same']+=(st[0.2]==st[0.5]==st[0.8])
    cnt['stable_nonempty_all']+=all(st[p] for p in MUS)
    for x in lve:
        i=X.index(x); hit=[any(LAW[p][k][i]>1-1e-6 for k in st[p]) for p in MUS]
        cnt['lve_outcomes']+=1; cnt['lve_stable_all_mu']+=all(hit); cnt['lve_stable_some_mu']+=any(hit)
print(cnt); json.dump(cnt,open('runs/lots-hope.json','w'))
