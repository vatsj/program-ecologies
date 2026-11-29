"""Leader-value core with transfers, sink version.  notes/2026-11-27-forces-existence.md."""
import itertools, random, json, os
import networkx as nx
import lvc_forces as F

def tu_worth(n, nact, u, S):
    best = None
    Fo = [i for i in range(n) if i not in S]
    for aS in itertools.product(range(nact), repeat=len(S)):
        profs = list(itertools.product(range(nact), repeat=len(Fo)))
        def full(b):
            x = [None] * n
            for i, a in zip(S, aS): x[i] = a
            for i, a in zip(Fo, b): x[i] = a
            return tuple(x)
        G = nx.DiGraph(); G.add_nodes_from(profs)
        for b in profs:
            for c in profs:
                if c == b: continue
                T = [Fo[k] for k in range(len(Fo)) if b[k] != c[k]]
                if sum(u[full(c)][i] for i in T) > sum(u[full(b)][i] for i in T) + 1e-12: G.add_edge(b, c)
        C = nx.condensation(G)
        worst = min(sum(u[full(b)][i] for i in S) for k in C.nodes if C.out_degree(k) == 0 for b in C.nodes[k]['members'])
        best = worst if best is None else max(best, worst)
    return best

def tu_nonempty(n, nact, u):
    X = list(itertools.product(range(nact), repeat=n))
    vN = max(sum(u[x]) for x in X); v = {}
    for r in range(1, n):
        for S in itertools.combinations(range(n), r): v[S] = tu_worth(n, nact, u, S)
    e = 1e-9
    if n == 2: return v[(0,)] + v[(1,)] <= vN + e
    ok = v[(0,)] + v[(1,)] + v[(2,)] <= vN + e
    ok &= v[(0,)] + v[(1, 2)] <= vN + e and v[(1,)] + v[(0, 2)] <= vN + e and v[(2,)] + v[(0, 1)] <= vN + e
    ok &= (v[(0, 1)] + v[(0, 2)] + v[(1, 2)]) / 2 <= vN + e
    return ok

if __name__ == '__main__':
    bos = {(0, 0): (2, 1), (1, 1): (1, 2), (0, 1): (0, 0), (1, 0): (0, 0)}
    print('battle of the sexes, transferable core nonempty:', tu_nonempty(2, 2, bos))
    random.seed(20261130); out = {}
    for n, nact, trials in ((2, 3, 5000), (3, 2, 20000), (3, 3, 2000)):
        X = list(itertools.product(range(nact), repeat=n))
        c = dict(trials=trials, tu=0, ntu=0, ntu_not_tu=0, tu_not_ntu=0)
        for _ in range(trials):
            u = {x: tuple(random.random() for _ in range(n)) for x in X}
            a = tu_nonempty(n, nact, u); b = F.analyse(n, nact, u, leader_picks=False)[0]
            c['tu'] += a; c['ntu'] += b; c['ntu_not_tu'] += (b and not a); c['tu_not_ntu'] += (a and not b)
        out[f'n{n}_a{nact}'] = c; print(n, nact, c, flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'runs', 'lvc-tu.json'), 'w'), indent=1)
