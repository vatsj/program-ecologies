"""Coalition-proof Nash, strong Nash and Nash in five-voter divide-the-dollar by plurality vote.
Each of 5 players votes for a split of U units; the split with the most votes is the outcome.
Tie rules: 'zero' (a tie gives everyone nothing); 'low' (the tied split first in lexicographic order wins);
'equal' / 'greedy' (the tied split with the smallest / largest top share wins, then lexicographic).
notes/2026-11-28-cpne-divide.md."""
import sys, itertools, json, time
import numpy as np

def run(U, tie, want_arrays=False):
    n = 5
    opts = [c for c in itertools.product(range(U + 1), repeat=n) if sum(c) == U]
    if tie == 'equal':  opts.sort(key=lambda c: (max(c), c))        # ties go to the most equal split
    if tie == 'greedy': opts.sort(key=lambda c: (-max(c), c))       # ties go to the most concentrated split
    K = len(opts); ZERO = K
    pay = np.array(opts + [(0,) * n], dtype=np.int8)           # key K = disagreement
    shape = (K,) * n
    dig = [np.arange(K, dtype=np.int8).reshape([K if a == i else 1 for a in range(n)]) for i in range(n)]
    best = np.zeros(shape, np.int8); arg = np.zeros(shape, np.int8); tied = np.zeros(shape, bool)
    for o in range(K):
        cnt = sum((d == o).astype(np.int8) for d in dig)
        cnt = np.broadcast_to(cnt, shape)
        gt = cnt > best; eq = (cnt == best) & (cnt > 0)
        tied = np.where(gt, False, tied | eq)
        arg = np.where(gt, np.int8(o), arg); best = np.where(gt, cnt, best)
    out = np.where(tied, np.int8(ZERO), arg) if tie == 'zero' else arg     # 'low': first max kept
    del best, arg, tied, cnt
    keys = range(K + 1) if tie == 'zero' else range(K)
    onehot = {k: (out == k) for k in keys}
    flags = np.zeros(shape, np.uint32)                         # bit (mask-1) set: profile is CPNE for coalition mask
    sne_bad = np.zeros(shape, bool)
    coalitions = sorted(range(1, 2 ** n), key=lambda m: bin(m).count('1'))
    for m in coalitions:
        S = [i for i in range(n) if m >> i & 1]; ax = tuple(S)
        req = 0
        for t in range(1, m):
            if t & m == t: req |= 1 << (t - 1)
        SE = (flags & np.uint32(req)) == np.uint32(req)
        avail = {k: (SE & onehot[k]).any(axis=ax, keepdims=True) for k in keys}
        avail_all = {k: onehot[k].any(axis=ax, keepdims=True) for k in keys}
        cp = SE.copy()
        for k in keys:
            doms = [k2 for k2 in keys if all(pay[k2][i] > pay[k][i] for i in S)]
            if not doms: continue
            d = np.zeros_like(avail[k]); da = np.zeros_like(avail[k])
            for k2 in doms: d |= avail[k2]; da |= avail_all[k2]
            cp &= ~(onehot[k] & d)
            sne_bad |= onehot[k] & da
        flags |= cp.astype(np.uint32) << np.uint32(m - 1)
    full = 2 ** n - 1
    cpne = (flags >> np.uint32(full - 1) & 1).astype(bool)
    nash = np.ones(shape, bool)
    for i in range(n): nash &= (flags >> np.uint32((1 << i) - 1) & 1).astype(bool)
    sne = ~sne_bad
    def outs(mask):
        ks, cs = np.unique(out[mask], return_counts=True)
        return {('tie/zero' if k == ZERO else str(opts[k])): int(c) for k, c in zip(ks, cs)}
    def shapes(mask):
        res = {}
        for k in np.unique(out[mask]):
            key = 'zero' if k == ZERO else str(tuple(sorted(opts[k], reverse=True)))
            res[key] = res.get(key, 0) + 1
        return res
    all_shapes = {}
    for o in opts:
        key = str(tuple(sorted(o, reverse=True))); all_shapes[key] = all_shapes.get(key, 0) + 1
    summary = {'U': U, 'tie': tie, 'options': K, 'profiles': int(K ** n),
            'nash_profiles': int(nash.sum()), 'cpne_profiles': int(cpne.sum()), 'sne_profiles': int(sne.sum()),
            'splits_by_shape': all_shapes,
            'nash_outcome_shapes': shapes(nash), 'cpne_outcome_shapes': shapes(cpne), 'sne_outcome_shapes': shapes(sne),
            'cpne_distinct_outcomes': int(len(np.unique(out[cpne]))), 'nash_distinct_outcomes': int(len(np.unique(out[nash])))}
    wit = {}
    for k in np.unique(out[cpne]):
        idx = np.argwhere(cpne & (out == k))[0]
        wit[str(opts[k]) if k != ZERO else 'zero'] = [list(opts[j]) for j in idx]
    summary['witness'] = wit
    return (summary, opts, out, cpne) if want_arrays else summary

if __name__ == '__main__':
    res = []
    for U, tie in [(int(a.split(':')[0]), a.split(':')[1]) for a in sys.argv[1:]]:
        t = time.time(); r = run(U, tie); r['seconds'] = round(time.time() - t, 1); res.append(r)
        print(json.dumps(r), flush=True)
    json.dump(res, open('runs/cpne-divide-' + '-'.join(sys.argv[1:]).replace(':', '') + '.json', 'w'), indent=1)
