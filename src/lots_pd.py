"""RS's lots process (notes/2026-12-12-substructure.md) on one prisoner's dilemma: coalitions {1}, {2}, {1,2} get
turns with probabilities p1, p2, p12; on its turn a coalition plays its response to the others' current actions;
payoff = final profile as the number of turns grows. Plan: the pair plays CC, singles answer in kind. Deviation:
player 1 always defects."""
import numpy as np, itertools
T,R,P,S=5,3,1,0
u={('C','C'):(R,R),('C','D'):(S,T),('D','C'):(T,S),('D','D'):(P,P)}
states=list(u)
def final(p1,p2,p12,r1,r2,r12=('C','C'),start=('C','C'),n=4000):
    M=np.zeros((4,4))
    for i,(a,b) in enumerate(states):
        M[i,states.index((r1[b],b))]+=p1; M[i,states.index((a,r2[a]))]+=p2; M[i,states.index(r12)]+=p12
    d=np.zeros(4); d[states.index(start)]=1
    for _ in range(n): d=d@M
    return sum(d[i]*np.array(u[s]) for i,s in enumerate(states))
kind={'C':'C','D':'D'}; allD={'C':'D','D':'D'}
for p12 in (0.0,0.1,0.2,0.3,0.4,0.5,0.6):
    p1=p2=(1-p12)/2
    print(f"p12={p12:.1f} p1=p2={p1:.2f}  plan {final(p1,p2,p12,kind,kind)[0]:.3f}  player 1 always defects {final(p1,p2,p12,allD,kind)[0]:.3f}")
