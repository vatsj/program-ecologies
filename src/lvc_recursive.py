"""Recursive leader-value core: after a commitment the followers play the leader-value core of the induced game.
Compared with the sink version of src/lvc_forces.py.  notes/2026-11-27-forces-existence.md."""
import itertools, random, json, sys
import lvc_forces as F

def make_L(n, nact, u):
    memo = {}; stats = {'empty_follower': 0, 'commitments': 0}
    def L(fixed):                       # fixed: tuple of (player, action), sorted
        if fixed in memo: return memo[fixed]
        fd = dict(fixed); free = [i for i in range(n) if i not in fd]
        def full(assign):
            x = [None] * n
            for i, a in fd.items(): x[i] = a
            for i, a in zip(free, assign): x[i] = a
            return tuple(x)
        if not free:
            memo[fixed] = [()]; return memo[fixed]
        profs = list(itertools.product(range(nact), repeat=len(free)))
        res = []
        for b in profs:
            ux = u[full(b)]; blocked = False
            for r in range(1, len(free) + 1):
                for S in itertools.combinations(range(len(free)), r):
                    for aS in itertools.product(range(nact), repeat=r):
                        nf = tuple(sorted(list(fixed) + [(free[k], a) for k, a in zip(S, aS)]))
                        sub = L(nf)
                        if not sub: continue
                        rest = [k for k in range(len(free)) if k not in S]
                        ok = True
                        for y in sub:
                            c = [None] * len(free)
                            for k, a in zip(S, aS): c[k] = a
                            for k, a in zip(rest, y): c[k] = a
                            uy = u[full(tuple(c))]
                            if not all(uy[free[k]] > ux[free[k]] for k in S): ok = False; break
                        if ok: blocked = True; break
                    if blocked: break
                if blocked: break
            if not blocked: res.append(b)
        memo[fixed] = res
        return res
    return L, memo

if __name__ == '__main__':
    random.seed(20261129); out = {}
    for n, nact, trials in ((2, 3, 5000), (3, 2, 20000), (3, 3, 2000), (4, 2, 2000)):
        X = list(itertools.product(range(nact), repeat=n))
        c = dict(trials=trials, rec_nonempty=0, sink_nonempty=0, same_set_emptiness=0, games_with_empty_follower_core=0, both=0)
        for _ in range(trials):
            u = {x: tuple(random.random() for _ in range(n)) for x in X}
            L, memo = make_L(n, nact, u); core = L(())
            c['rec_nonempty'] += bool(core)
            c['games_with_empty_follower_core'] += any((len(k) > 0 and len(k) < n and not v) for k, v in memo.items())
            if n <= 3:
                s = F.analyse(n, nact, u, leader_picks=False)[0]
                c['sink_nonempty'] += s; c['same_set_emptiness'] += (s == bool(core)); c['both'] += (s and bool(core))
        out[f'n{n}_a{nact}'] = c; print(n, nact, c, flush=True)
    json.dump(out, open(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'runs', 'lvc-recursive.json'), 'w'), indent=1)
