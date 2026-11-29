"""Leader-value equilibria as response maps where only deviations are commitments.
notes/2026-11-27-forces-existence.md (RS, 2026-11-29)."""
import itertools, random, json, os, sys

def solve(n, nact, u):
    Q = sorted(itertools.product([None] + list(range(nact)), repeat=n), key=lambda q: sum(a is not None for a in q))
    supp = lambda q: [i for i in range(n) if q[i] is not None]
    blanks = lambda q: [i for i in range(n) if q[i] is None]
    subs = {}
    for p in Q:                                   # proper sub-subprofiles of p
        sp = supp(p); lst = []
        for r in range(0, len(sp)):
            for keep in itertools.combinations(sp, r):
                lst.append(tuple(p[i] if i in keep else None for i in range(n)))
        subs[p] = lst
    rho = {}; inh = {}
    def inherited(p):
        return any(all(rho[q][i] == p[i] for i in supp(p) if q[i] is None) for q in subs[p])
    def ok(p, x):
        for q in subs[p]:
            D = [i for i in supp(p) if q[i] is None]
            y = rho[q]
            if all(y[i] == p[i] for i in D):      # p continues q: consistency
                if x != y: return False
            elif not inh[q]:                      # D deviates from the plan at a deviation node (or the root)
                if all(u[x][i] > u[y][i] for i in D): return False
        return True
    found = set()
    def rec(k):
        if k == len(Q): return True
        p = Q[k]; B = blanks(p)
        opts = [p] if not B else None
        if opts is None:
            opts = []
            for a in itertools.product(range(nact), repeat=len(B)):
                x = list(p)
                for i, v in zip(B, a): x[i] = v
                opts.append(tuple(x))
        for x in opts:
            if ok(p, x):
                rho[p] = x; inh[p] = (k > 0) and inherited(p)
                if rec(k + 1): return True
        rho.pop(p, None); inh.pop(p, None)
        return False
    root = Q[0]
    for x in itertools.product(range(nact), repeat=n):
        rho.clear(); inh.clear()
        if ok(root, x):
            rho[root] = x; inh[root] = False
            if rec(1): found.add(x)
    return found

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(__file__))
    random.seed(20261204); n, nact, trials = 3, 2, 3000
    X = list(itertools.product(range(nact), repeat=n))
    # deviations-only recursive core, two conventions
    def make_T(u, require_sub):
        memo = {}
        def T(fixed):
            if fixed in memo: return memo[fixed]
            fd = dict(fixed); free = [i for i in range(n) if i not in fd]
            def full(assign):
                x = [None] * n
                for i, a in fd.items(): x[i] = a
                for i, a in zip(free, assign): x[i] = a
                return tuple(x)
            if not free:
                memo[fixed] = [()]; return memo[fixed]
            res = []
            for b in itertools.product(range(nact), repeat=len(free)):
                ux = u[full(b)]; good = True
                for r in range(1, len(free) + 1):
                    for S in itertools.combinations(range(len(free)), r):
                        for aS in itertools.product(range(nact), repeat=r):
                            if all(b[k] == a for k, a in zip(S, aS)): continue
                            sub = T(tuple(sorted(list(fixed) + [(free[k], a) for k, a in zip(S, aS)])))
                            if not sub:
                                if require_sub: good = False
                                continue
                            rest = [k for k in range(len(free)) if k not in S]
                            liked = True
                            for y in sub:
                                c = [None] * len(free)
                                for k, a in zip(S, aS): c[k] = a
                                for k, a in zip(rest, y): c[k] = a
                                if not all(u[full(tuple(c))][free[k]] > ux[free[k]] for k in S): liked = False; break
                            if liked: good = False
                if good: res.append(b)
            memo[fixed] = res
            return res
        return T
    c = dict(trials=trials, map_nonempty=0, T0_nonempty=0, T1_nonempty=0, map_subset_T0=0, map_eq_T1=0, map_eq_T0=0,
             map_has_nonNash=0, map_smaller_than_T1=0, map_bigger_than_T1=0)
    for _ in range(trials):
        u = {x: tuple(random.random() for _ in range(n)) for x in X}
        m = solve(n, nact, u); t0 = set(make_T(u, False)(())); t1 = set(make_T(u, True)(()))
        nash = lambda x: all(u[x][i] >= u[x[:i] + (a,) + x[i + 1:]][i] for i in range(n) for a in range(nact))
        c['map_nonempty'] += bool(m); c['T0_nonempty'] += bool(t0); c['T1_nonempty'] += bool(t1)
        c['map_subset_T0'] += (m <= t0); c['map_eq_T1'] += (m == t1); c['map_eq_T0'] += (m == t0)
        c['map_has_nonNash'] += any(not nash(x) for x in m)
        c['map_smaller_than_T1'] += (m < t1); c['map_bigger_than_T1'] += (not m <= t1)
    print(c)
    json.dump(c, open(os.path.join(os.path.dirname(__file__), '..', 'runs', 'lve-deviation-map.json'), 'w'), indent=1)
