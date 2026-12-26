"""Checks for Definability and reconstruction in random power magmas.
Python >=3.10, standard library. Run python3 check-power-magmas.py.
All counts are over labelled tables. No sampling, external files or CAS.
"""
from itertools import product
from fractions import Fraction
from collections import Counter
from math import perm


def test_table(t, n):
    full = (1 << n) - 1
    domain = range(1, full+1)
    pts = [1 << i for i in range(n)]
    members = [[i for i in range(n) if mask >> i & 1] for mask in range(full+1)]
    p = [[0]*(full+1) for _ in range(full+1)]
    for a in domain:
        for b in domain:
            for i in members[a]:
                for j in members[b]:
                    p[a][b] |= 1 << t[i*n+j]
    sq = [p[a][a] for a in range(full+1)]
    top = {z for z in domain if all(sq[p[z][u]] == sq[p[u][z]] == z for u in domain)}
    guard = {x for x in domain if x != sq[x] == sq[sq[x]] == p[sq[x]][x]}
    good_guard = guard == {x for x in domain if x != full and sq[x] == full}
    # Signatures list exactly the tests passed for each possible left input.
    # Inclusion of signatures evaluates the universal implication.
    passed = [set() for _ in range(full+1)]
    guarded = [set() for _ in range(full+1)]
    exceptional = set()
    for x in domain:
        diff = [a for a in domain if sq[p[a][x]] != sq[x]]
        if len(diff) == 1:
            exceptional.add(diff[0])
        for y in domain:
            xy = p[x][y]
            for a in domain:
                axy = p[p[a][x]][y]
                if axy in top:
                    passed[a].add((x, y))
                if xy in guard and axy == sq[xy]:
                    guarded[a].add((x, y))

    def exact(sig):
        return all((sig[a] <= sig[b]) == (a & b == a) for a in domain for b in domain)

    def separated(sig):
        return all(sig[a] - sig[full ^ a] for a in pts)

    if n >= 3:
        assert exceptional <= set(pts)
    if top == {full}:
        assert exact(passed) == separated(passed)
    if good_guard:
        assert exact(guarded) == separated(guarded)
    if 4 * sq.count(full) > 3 * (1 << n):
        assert sq[full] == full
    hits = []
    for d in (1, 2, 3):
        recog = set()
        for a in domain:
            def F(x):
                u = a
                for _ in range(d):
                    x = p[u][x]
                    u = sq[u]
                return x
            mark = all(F(x) != x and F(sq[x]) != sq[x] for x in guard)
            if mark:
                recog.add(a)
            if good_guard and guard:
                k = full
                while True:
                    h = F(k)
                    if h == k:
                        break
                    assert h & k == h
                    k = h
                assert mark == (sq[k] != full)
        hits.append(recog == set(pts))
    return [top == {full}, exact(passed), exact(guarded), exceptional == set(pts), *hits]


def test_tail(n, d):
    """Exhaust maps conditional on a fixed distinct diagonal history."""
    branches = [list(product(*[
        [i+1] if j == i and i < d-1 else range(n) for j in range(n)
    ])) for i in range(d)]
    hist = Counter()
    for layers in product(*branches):
        image = set(range(n))
        while True:
            old = image
            for f in layers:
                image = {f[x] for x in image}
            if old == image:
                break
            assert image < old
        hist[len(image)] += 1
    total = sum(hist.values())
    assert total == n ** (d*n - (d-1))
    for k in range(1, n + 1):
        actual = Fraction(sum(hist[j] for j in range(k, n+1)), total)
        assert actual == Fraction(perm(n, k), n**k) ** d, (n, d, k)
    print("n, d, completions, cyclic-size histogram:", n, d, total, sorted(hist.items()))


def test_example():
    # Section 2, using ordinary sets independently of the signature method.
    t = [(0,0,1), (2,1,1), (2,0,2)]
    S = {0, 1, 2}
    def mul(A,B):
        return {t[i][j] for i in A for j in B}
    for a, X in enumerate([{0,2}, {0,1}, {1,2}]):
        assert mul(X,X) == S
        assert mul(mul({a},X),X) == S
        assert mul(mul(S-{a},X),X) == S-{a}
        for D in (mul(S,{a}),mul({a},S)):
            assert len(D) == 2 and mul(D,D) == S
    assert test_table(tuple(v for r in t for v in r),3)[:2] == [True,True]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O.")
    test_example()
    print("n tables Top Inc3 Inc2 phi psi1 psi2 psi3")
    for n in (2, 3):
        sums = [0]*7
        for t in product(range(n), repeat=n*n):
            for i, ok in enumerate(test_table(t, n)):
                sums[i] += ok
        print(n, n**(n*n), *sums, flush=True)
    for n, d in [(3, 1), (3, 2), (3, 3), (4, 2), (4, 3)]:
        test_tail(n, d)
