"""Independent check of src/cpne_divide.py: coalition-proof Nash straight from the Bernheim-Peleg-Whinston recursion,
memoized, for single vote profiles of five-voter divide-the-dollar.  Usage: cpne_check.py U tie."""
import sys, itertools, functools, json
sys.setrecursionlimit(100000)
import cpne_divide as C

def make(U, tie):
    n = 5
    opts = [c for c in itertools.product(range(U + 1), repeat=n) if sum(c) == U]
    if tie == 'equal':  opts.sort(key=lambda c: (max(c), c))
    if tie == 'greedy': opts.sort(key=lambda c: (-max(c), c))
    K = len(opts)
    def outcome(p):
        cnt = {}
        for v in p: cnt[v] = cnt.get(v, 0) + 1
        m = max(cnt.values()); top = sorted(o for o, c in cnt.items() if c == m)
        if len(top) > 1 and tie == 'zero': return (0,) * n
        return opts[top[0]]
    @functools.lru_cache(maxsize=None)
    def cp(p, S):
        """p (tuple of option indices) is coalition-proof for coalition S (tuple of players), the others fixed."""
        if not se(p, S): return False
        u = outcome(p)
        for dev in itertools.product(range(K), repeat=len(S)):
            q = list(p)
            for i, d in zip(S, dev): q[i] = d
            q = tuple(q)
            if q == p: continue
            v = outcome(q)
            if all(v[i] > u[i] for i in S) and se(q, S): return False
        return True
    @functools.lru_cache(maxsize=None)
    def se(p, S):
        return all(cp(p, T) for r in range(1, len(S)) for T in itertools.combinations(S, r))
    return opts, outcome, cp

if __name__ == '__main__':
    U, tie = int(sys.argv[1]), sys.argv[2]
    summary, opts_v, out, cpne = C.run(U, tie, want_arrays=True)
    opts, outcome, cp = make(U, tie)
    assert opts == opts_v
    idx = {o: k for k, o in enumerate(opts)}
    ok = bad = 0; N = tuple(range(5))
    if U == 1:                                    # every profile
        for p in itertools.product(range(len(opts)), repeat=5):
            a = cp(p, N); b = bool(cpne[p]); ok += (a == b); bad += (a != b)
        print('all profiles: agree', ok, 'disagree', bad)
    else:                                         # the solver's witnesses, and their one-vote neighbours
        import random; random.seed(1)
        items = sorted(summary['witness'].items(), key=lambda kv: -max(max(x) for x in [eval(kv[0])]) if kv[0] != 'zero' else 0)
        if len(sys.argv) > 3: items = items[:int(sys.argv[3])]
        for name, w in items:
            p = tuple(idx[tuple(x)] for x in w)
            a = cp(p, N); ok += (a is True); bad += (a is not True)
            print(name, 'witness', w, 'brute force says CPNE:', a, flush=True)
        print('witnesses confirmed', ok, 'refuted', bad)
