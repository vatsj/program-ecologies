"""Five voters, four alternatives, a Condorcet winner x, and a lone commitment (voter i votes z) after which
every outcome is blocked outright by a group of the other four. PROOFS P19."""
import itertools
A = 'xzts'
prefs = {'i': 'xzts', 'v1': 'tzxs', 'v2': 'xstz', 'v3': 'stxz', 'v4': 'zxst'}
better = lambda v, a, b: prefs[v].index(a) < prefs[v].index(b)
cw = [a for a in A if all(sum(better(v, a, b) for v in prefs) >= 3 for b in A if b != a)]
print('Condorcet winner:', cw)
F = ['v1', 'v2', 'v3', 'v4']
for w in A:                                    # after i commits to z: z needs 2 more votes, others need 3
    blocks = [(T, a) for a in A if a != w for r in range(1, 5) for T in itertools.combinations(F, r)
              if len(T) + (a == 'z') >= 3 and all(better(v, a, w) for v in T)]
    print('outcome', w, 'blocked outright by', blocks)
