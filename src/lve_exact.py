"""Exact existence of a leader-value equilibrium (a response map) by exhaustive search, small games, compared with
the recursive core.  notes/2026-11-27-forces-existence.md."""
import itertools, random, json, os
import lvc_recursive as R

def subprofiles(n, nact):
    return list(itertools.product([None] + list(range(nact)), repeat=n))

def lve_exists(n, nact, u):
    Q = sorted(subprofiles(n, nact), key=lambda q: sum(a is None for a in q))
    blanks = lambda q: [i for i in range(n) if q[i] is None]
    def ext(q, S, a):
        p = list(q)
        for i, x in zip(S, a): p[i] = x
        return tuple(p)
    order = Q
    rho = {}
    def ok(q, x):
        B = blanks(q)
        # consistency with every p between q and x (already assigned: fewer blanks)
        for r in range(1, len(B) + 1):
            for S in itertools.combinations(B, r):
                p = ext(q, S, [x[i] for i in S])
                if rho[p] != x: return False
        # rationality at q
        for r in range(1, len(B) + 1):
            for S in itertools.combinations(B, r):
                for a in itertools.product(range(nact), repeat=r):
                    y = rho[ext(q, S, a)]
                    if all(u[y][i] > u[x][i] for i in S): return False
        return True
    def rec(k):
        if k == len(order): return True
        q = order[k]; B = blanks(q)
        if not B:
            rho[q] = q; return rec(k + 1)
        for a in itertools.product(range(nact), repeat=len(B)):
            x = ext(q, B, a)
            if ok(q, x):
                rho[q] = x
                if rec(k + 1): return True
        rho.pop(q, None)
        return False
    return rec(0)

if __name__ == '__main__':
    random.seed(20261201); n, nact, trials = 3, 2, 4000
    X = list(itertools.product(range(nact), repeat=n))
    c = dict(trials=trials, lve=0, L_nonempty=0, all_sub_nonempty=0, N1_both=0, N1_both_but_no_lve=0,
             lve_but_L_empty=0, lve_but_sub_empty=0, char=0, char_disagree=0)
    for _ in range(trials):
        u = {x: tuple(random.random() for _ in range(n)) for x in X}
        e = lve_exists(n, nact, u)
        L, memo = R.make_L(n, nact, u); core = L(())
        sub_ok = all(v for k, v in memo.items() if 0 < len(k) < n)
        # make sure every subgame core was computed
        for r in range(1, n):
            for S in itertools.combinations(range(n), r):
                for a in itertools.product(range(nact), repeat=r):
                    if not L(tuple(sorted(zip(S, a)))): sub_ok = False
        def free_part(x, fixed):
            return tuple(x[i] for i in range(n) if i not in fixed)
        hered = False
        for b in core:
            x = tuple(b)
            if all(free_part(x, {i}) in [tuple(y) for y in L(((i, x[i]),))] for i in range(n)): hered = True
        ch = sub_ok and hered
        c['lve'] += e; c['L_nonempty'] += bool(core); c['all_sub_nonempty'] += sub_ok
        c['N1_both'] += (bool(core) and sub_ok); c['N1_both_but_no_lve'] += (bool(core) and sub_ok and not e)
        c['lve_but_L_empty'] += (e and not core); c['lve_but_sub_empty'] += (e and not sub_ok)
        c['char'] += ch; c['char_disagree'] += (ch != e)
    print(c)
    json.dump(c, open(os.path.join(os.path.dirname(__file__), '..', 'runs', 'lve-exact.json'), 'w'), indent=1)
