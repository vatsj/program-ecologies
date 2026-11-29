"""Recursive description of leader-value equilibrium outcomes E(G), checked against exhaustive search (n = 3).
E(G): x such that (i) E of every subgame fixing a coalition's actions is nonempty, (ii) x restricted lies in
E(G with x_S fixed) for every proper nonempty S, (iii) for every S and a_S some y in E(G with a_S fixed) is not
strictly preferred to x by all of S, (iv) nothing is strictly better for everyone."""
import itertools, random, json, os
import lve_exact as X

def make_E(n, nact, u):
    memo = {}
    def E(fixed):
        if fixed in memo: return memo[fixed]
        fd = dict(fixed); free = [i for i in range(n) if i not in fd]
        def full(assign):
            x = [None] * n
            for i, a in fd.items(): x[i] = a
            for i, a in zip(free, assign): x[i] = a
            return tuple(x)
        if not free:
            memo[fixed] = [()]; return memo[fixed]
        subs = {}
        alive = True
        for r in range(1, len(free)):
            for S in itertools.combinations(range(len(free)), r):
                for aS in itertools.product(range(nact), repeat=r):
                    nf = tuple(sorted(list(fixed) + [(free[k], a) for k, a in zip(S, aS)]))
                    subs[(S, aS)] = E(nf)
                    if not subs[(S, aS)]: alive = False
        res = []
        if alive:
            profs = list(itertools.product(range(nact), repeat=len(free)))
            for b in profs:
                ux = u[full(b)]; good = True
                if any(all(u[full(c)][free[k]] > ux[free[k]] for k in range(len(free))) for c in profs): good = False
                for (S, aS), sub in subs.items():
                    if not good: break
                    rest = [k for k in range(len(free)) if k not in S]
                    if all(b[k] == a for k, a in zip(S, aS)):
                        if tuple(b[k] for k in rest) not in [tuple(y) for y in sub]: good = False
                        continue
                    liked_all = True
                    for y in sub:
                        c = [None] * len(free)
                        for k, a in zip(S, aS): c[k] = a
                        for k, a in zip(rest, y): c[k] = a
                        if not all(u[full(tuple(c))][free[k]] > ux[free[k]] for k in S): liked_all = False; break
                    if liked_all: good = False
                if good: res.append(b)
        memo[fixed] = res
        return res
    return E

if __name__ == '__main__':
    random.seed(20261202); n, nact, trials = 3, 2, 4000
    P = list(itertools.product(range(nact), repeat=n))
    agree = dis = ex = nash_ok = 0
    for _ in range(trials):
        u = {x: tuple(random.random() for _ in range(n)) for x in P}
        e = X.lve_exists(n, nact, u); r = bool(make_E(n, nact, u)(()))
        agree += (e == r); dis += (e != r); ex += e
        if r:
            for b in make_E(n, nact, u)(()):
                x = tuple(b)
                nash_ok += all(u[x][i] >= u[x[:i] + (a,) + x[i+1:]][i] for i in range(n) for a in range(nact))
                break
    out = dict(trials=trials, exists=ex, recursive_agrees=agree, disagrees=dis, first_outcome_is_nash=nash_ok)
    print(out)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'runs', 'lve-recursive-check.json'), 'w'), indent=1)
