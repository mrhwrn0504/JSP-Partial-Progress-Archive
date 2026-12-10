"""Exact small sunflower numbers, v2: branch-and-bound with a disjoint-triple
matching upper bound (each fully-remaining conflict triple forces >=1
exclusion, and disjoint triples force distinct exclusions).

Same definitions as v1: k-uniform family on universe [m], 3-sunflower =
three distinct sets with equal pairwise intersections.
"""
import itertools
import sys
import time

def sunflower_triples(ksets):
    conf = []
    for a, b, c in itertools.combinations(range(len(ksets)), 3):
        A, B, C = ksets[a], ksets[b], ksets[c]
        if (A & B) == (B & C) == (A & C):
            conf.append((a, b, c))
    return conf

def max_independent_set(n, conf, time_limit=100.0):
    by_vertex = [[] for _ in range(n)]
    for t in conf:
        for v in t:
            by_vertex[v].append(t)
    best = [0, None]
    start = time.time()
    full = (1 << n) - 1

    def popcnt(x):
        return bin(x).count("1")

    def greedy(mask):
        chosen = []
        m = mask
        while m:
            v = (m & -m).bit_length() - 1
            s = set(chosen) | {v}
            if not any(all(x in s for x in t) for t in by_vertex[v]):
                chosen.append(v)
            m &= ~(1 << v)
        return chosen

    g = greedy(full)
    best[0] = len(g)
    best[1] = tuple(sorted(g))

    def matching_bound(mask):
        # greedy maximal set of pairwise-disjoint conflict triples in mask
        used = 0
        cnt = 0
        for (a, b, c) in conf:
            bits = (1 << a) | (1 << b) | (1 << c)
            if (mask & bits) == bits and not (used & bits):
                used |= bits
                cnt += 1
        return cnt

    def find_conflict(mask):
        for t in conf:
            if (mask >> t[0]) & 1 and (mask >> t[1]) & 1 and (mask >> t[2]) & 1:
                return t
        return None

    sys.setrecursionlimit(10000)

    def search(mask, chosen_count, chosen):
        if time.time() - start > time_limit:
            raise TimeoutError("time limit")
        ub = chosen_count + popcnt(mask) - matching_bound(mask)
        if ub <= best[0]:
            return
        t = find_conflict(mask)
        if t is None:
            tot = chosen_count + popcnt(mask)
            if tot > best[0]:
                best[0] = tot
                best[1] = tuple(sorted(chosen + [v for v in range(n) if (mask >> v) & 1]))
            return
        for v in t:
            search(mask & ~(1 << v), chosen_count, chosen)

    search(full, 0, [])
    return best[0], best[1]

def run(k, m, time_limit=100.0):
    ksets = []
    for comb in itertools.combinations(range(m), k):
        bits = 0
        for x in comb:
            bits |= 1 << x
        ksets.append(bits)
    conf = sunflower_triples(ksets)
    t0 = time.time()
    try:
        size, example = max_independent_set(len(ksets), conf, time_limit)
        status = "exact"
    except TimeoutError:
        size, example = None, None
        status = "TIMEOUT"
    dt = time.time() - t0
    print(f"k={k} m={m}: Nsets={len(ksets)} conflicts={len(conf)} "
          f"f={size} status={status} time={dt:.1f}s", flush=True)
    if example is not None:
        fam = [tuple(i for i in range(m) if (ksets[v] >> i) & 1) for v in example]
        print(f"   achieving family (0-based): {fam}", flush=True)
    return size

if __name__ == "__main__":
    print("Sunflower small-case exact computation v2, 2026-11-21", flush=True)
    run(2, 6)
    run(2, 7)
    run(3, 6)
    run(3, 7)
    run(3, 8)
