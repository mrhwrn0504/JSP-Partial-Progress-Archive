#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 42 supplement: two integral-zero 32-words + finite 3-adic lattice search.

Pure Python 3 standard library only.

Model:
  F = C2*C2*C2 -> D6, a|->t, b|->rt, c|->r^2 t.
  M = H_1(K_3, Z) = Z^4 in the cotree chord basis [4,5,7,8].
  R,T are the exact integral D6-action matrices computed from the quotient graph.

P1:
  Verify the two supplied words A,B, their commutator decompositions,
  their exact integer currents, all same-base prefix differences, and
  their pass/fail status on all 12 (R,T)-stable subspaces of F_3^4.

P2:
  A finite-index 3-adic kernel is a full-rank R,T-stable lattice L <= Z_3^4.
  Its column-HNF is upper triangular with positive diagonal and
      0 <= H[i,j] < H[i,i]  (i<j).
  The top kernel L1 is the F_3-span of the columns of H mod 3.
  Starting from the unique preimage lattice L0={x: x mod 3 in L1},
  every finite-index stable descendant is generated recursively by
  taking kernels of invariant hyperplanes in L/3L.  In characteristic 3,
  every simple D6-module is one-dimensional with R acting as +1 and T as
  +1 or -1; hence all invariant index-3 sublattices are found by the
  projective row vectors phi satisfying phi*R_L=phi and phi*T_L=+/-phi.

  For each enumerated lattice, search the actual finite voltage cover for
  simple cycles of lengths 4,8,16,32,64 by exact DFS.  Membership in L is
  tested by exact triangular back-substitution.  This is exhaustive for
  all stable lattices up to the requested index exponent, not a proof for
  unbounded exponent.

Usage:
  python EG_round42_ab_words_3adic.py --max-k 5 --output-dir .
  python EG_round42_ab_words_3adic.py --max-k 6 --node-cap 1500000 --output-dir .

Outputs:
  EG_round42_AB_12_lattice_table.csv
  EG_round42_AB_prefix_differences.json
  EG_round42_3adic_lattice_search.csv
  EG_round42_3adic_prefix_certificates.json
  EG_round42_3adic_summary.json
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import time
from collections import Counter, defaultdict
from pathlib import Path

A_WORD = "abababcababacbacbababacabcababac"
B_WORD = "abacbacabcacacabcababacacacbacab"

DECOMPOSITIONS = {
    "A": {"left": "ababab", "bridge": "cab", "right": "abac"},
    "B": {"left": "abac", "bridge": "baca", "right": "bcac"},
}

# The six unresolved top kernels after the four original arbitrary-depth
# classes and the additional fifth class supplied by A/B.
TOPS = {
    "L21": ((1, 0, 1, 0), (0, 1, 0, 1)),
    "L22": ((1, 0, 2, 1), (0, 1, 2, 0)),
    "L31": ((1, 0, 0, 0), (0, 1, 0, 2), (0, 0, 1, 2)),
    "L32": ((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)),
    "L33": ((1, 0, 0, 2), (0, 1, 0, 1), (0, 0, 1, 1)),
    "L34": ((1, 0, 2, 0), (0, 1, 2, 0), (0, 0, 0, 1)),
}


def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][h] * B[h][j] for h in range(k)) for j in range(m)]
            for i in range(n)]


def matvec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A)))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mpow(A, n):
    out = eye(len(A))
    for _ in range(n):
        out = matmul(out, A)
    return out


def transpose(A):
    return [list(row) for row in zip(*A)]


def quotient_prefixes(m, s, t, word):
    """Return (D_2m vertex, all 3m signed edge currents) at every prefix."""
    offsets = {"a": 0, "b": s, "c": t}
    q = (0, 1)
    current = [0] * (3 * m)
    path = [(q, tuple(current))]
    for letter in word:
        k, e = q
        off = offsets[letter]
        edge = (k if e == 1 else (k - off) % m) * 3 + "abc".index(letter)
        current[edge] += e
        q = ((k + e * off) % m, -e)
        path.append((q, tuple(current)))
    return path


def homology_matrices(m=3, s=1, t=2):
    """Exact integral R,T action on the cotree-cycle lattice H_1."""
    offsets = (0, s, t)
    n_vertices, n_edges = 2 * m, 3 * m
    edges = [(k, m + (k + offsets[j]) % m)
             for k in range(m) for j in range(3)]
    parent = list(range(n_vertices))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        x, y = find(x), find(y)
        if x == y:
            return False
        parent[y] = x
        return True

    tree, chords, adj = [], [], [[] for _ in range(n_vertices)]
    for edge_id, (u, v) in enumerate(edges):
        if union(u, v):
            tree.append(edge_id)
            adj[u].append((v, edge_id, 1))
            adj[v].append((u, edge_id, -1))
        else:
            chords.append(edge_id)
    assert len(tree) == 2 * m - 1 and len(chords) == m + 1

    def tree_path(source, target):
        stack = [(source, [], {source})]
        while stack:
            u, path, seen = stack.pop()
            if u == target:
                return path
            for v, edge_id, direction in adj[u]:
                if v not in seen:
                    stack.append((v, path + [(edge_id, direction)], seen | {v}))
        raise AssertionError("spanning tree disconnected")

    basis = []
    for edge_id in chords:
        u, v = edges[edge_id]
        cyc = [0] * n_edges
        cyc[edge_id] += 1
        for tree_edge, sign in tree_path(v, u):
            cyc[tree_edge] += sign
        basis.append(cyc)

    def action(cyc, rotation):
        out = [0] * n_edges
        for k in range(m):
            for j in range(3):
                old = 3 * k + j
                if rotation:
                    new = 3 * ((k + 1) % m) + j
                    sign = 1
                else:
                    new = 3 * ((-k - offsets[j]) % m) + j
                    sign = -1
                out[new] += sign * cyc[old]
        return [out[e] for e in chords]

    R = transpose([action(cyc, True) for cyc in basis])
    T = transpose([action(cyc, False) for cyc in basis])
    assert mpow(R, m) == eye(m + 1)
    assert matmul(T, T) == eye(m + 1)
    assert matmul(T, matmul(R, T)) == mpow(R, m - 1)
    return R, T, chords


def diff_vectors(word, chords, m=3, s=1, t=2):
    path = quotient_prefixes(m, s, t, word)
    assert path[0][0] == path[-1][0], (word, path[-1][0])
    diffs = []
    for i, j in itertools.combinations(range(len(word)), 2):
        if path[i][0] == path[j][0]:
            delta = tuple(path[i][1][x] - path[j][1][x] for x in chords)
            diffs.append((i, j, delta))
    current = tuple(path[-1][1][x] for x in chords)
    return path, current, diffs


def reduce_free(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == letter:
            stack.pop()
        else:
            stack.append(letter)
    return "".join(stack)


def inverse_word(word):
    # All generators are involutions.
    return word[::-1]


def commutator_word(left, middle):
    return reduce_free(left + middle + inverse_word(left) + inverse_word(middle))


def decomposition_word(spec):
    left, bridge, right = spec["left"], spec["bridge"], spec["right"]
    conjugate = bridge + right + inverse_word(bridge)
    return commutator_word(left, conjugate), conjugate


def rref_mod3(rows, n=4):
    A = [[x % 3 for x in row] for row in rows]
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, len(A)) if A[i][col]), None)
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        inv = pow(A[rank][col], -1, 3)
        A[rank] = [(x * inv) % 3 for x in A[rank]]
        for i in range(len(A)):
            if i != rank:
                z = A[i][col]
                A[i] = [(x - z * y) % 3 for x, y in zip(A[i], A[rank])]
        rank += 1
        if rank == len(A):
            break
    return tuple(tuple(row) for row in A[:rank])


def all_mod3_stable_subspaces(R, T):
    """All RREF subspaces; uniqueness of RREF makes this exhaustive."""
    n = 4
    for dim in range(n + 1):
        for pivots in itertools.combinations(range(n), dim):
            cells = [(i, j) for i, pivot in enumerate(pivots)
                     for j in range(pivot + 1, n) if j not in pivots]
            for values in itertools.product(range(3), repeat=len(cells)):
                rows = [[int(j == pivot) for j in range(n)] for pivot in pivots]
                for (i, j), value in zip(cells, values):
                    rows[i][j] = value
                L = tuple(tuple(row) for row in rows)
                if all(rref_mod3(list(L) + [matvec(A, v)]) == L
                       for v in L for A in (R, T)):
                    yield L


def in_mod3_subspace(L, v):
    return rref_mod3(list(L) + [[x % 3 for x in v]]) == L


def word_mod3_pass(L, current, diffs):
    return in_mod3_subspace(L, current) and all(
        not in_mod3_subspace(L, delta) for _, _, delta in diffs)


def det_bareiss(M):
    n = len(M)
    if n == 0:
        return 1
    A = [list(map(int, row)) for row in M]
    sign, previous = 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if A[i][k]), None)
            if pivot is None:
                return 0
            A[k], A[pivot] = A[pivot], A[k]
            sign = -sign
        p = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = A[i][j] * p - A[i][k] * A[k][j]
                assert value % previous == 0
                A[i][j] = value // previous
        for i in range(k + 1, n):
            A[i][k] = 0
        previous = p
    return sign * A[-1][-1]


def gcd_many(values):
    out = 0
    for x in values:
        out = math.gcd(out, abs(int(x)))
    return out


def smith_invariants(H):
    """Smith factors from gcds of all minors (dimension four)."""
    deltas = [1]
    for k in range(1, 5):
        minors = []
        for rows in itertools.combinations(range(4), k):
            for cols in itertools.combinations(range(4), k):
                minors.append(det_bareiss([[H[i][j] for j in cols] for i in rows]))
        deltas.append(gcd_many(minors))
    return tuple(deltas[i] // deltas[i - 1] for i in range(1, 5))


def extended_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def hnf_upper(A):
    """Unique upper column-HNF, via unimodular column operations."""
    A = [list(map(int, row)) for row in A]
    n = len(A)
    for i in range(n - 1, -1, -1):
        for j in range(i):
            x, y = A[i][j], A[i][i]
            if x == 0:
                continue
            g, s, t = extended_gcd(x, y)
            if g == 0:
                continue
            col_j = [A[r][j] for r in range(n)]
            col_i = [A[r][i] for r in range(n)]
            for r in range(n):
                A[r][j] = (-y // g) * col_j[r] + (x // g) * col_i[r]
                A[r][i] = s * col_j[r] + t * col_i[r]
        if A[i][i] < 0:
            for r in range(n):
                A[r][i] = -A[r][i]
        assert A[i][i] > 0, (i, A)
    for i in range(n - 1, -1, -1):
        d = A[i][i]
        for j in range(i + 1, n):
            q = A[i][j] // d
            if q:
                for r in range(n):
                    A[r][j] -= q * A[r][i]
            assert 0 <= A[i][j] < d
    return tuple(tuple(row) for row in A)


def solve_hnf(H, v):
    """Solve H z=v over Z for upper-triangular column-HNF H."""
    z = [0] * 4
    for i in range(3, -1, -1):
        residual = v[i] - sum(H[i][j] * z[j] for j in range(i + 1, 4))
        d = H[i][i]
        if residual % d:
            return None
        z[i] = residual // d
    return tuple(z)


def lattice_member(H, v):
    return solve_hnf(H, v) is not None


def hnf_membership_certificate(H, v):
    """Exact membership witness or the first failed divisibility in H z=v."""
    z = [0] * 4
    for i in range(3, -1, -1):
        residual = v[i] - sum(H[i][j] * z[j] for j in range(i + 1, 4))
        diagonal = H[i][i]
        if residual % diagonal:
            return {"member": False, "pivot_row": i, "residual": residual,
                    "diagonal": diagonal, "remainder": residual % diagonal}
        z[i] = residual // diagonal
    return {"member": True, "coordinates_in_H_basis": z}


def lattice_image_mod3(H):
    # Columns of H generate L; their reductions span L1.
    return rref_mod3([tuple(H[i][j] % 3 for i in range(4)) for j in range(4)])


def action_in_lattice_basis(H, A):
    """Return H^{-1} A H, or None if A does not preserve H Z^4."""
    columns = []
    for j in range(4):
        col = tuple(H[i][j] for i in range(4))
        image = matvec(A, col)
        coords = solve_hnf(H, image)
        if coords is None:
            return None
        columns.append(coords)
    return tuple(tuple(columns[j][i] for j in range(4)) for i in range(4))


def lattice_stable(H, R, T):
    return (action_in_lattice_basis(H, R) is not None and
            action_in_lattice_basis(H, T) is not None)


def compositions(total, n=4, prefix=()):
    if n == 1:
        yield prefix + (total,)
        return
    for x in range(total + 1):
        yield from compositions(total - x, n - 1, prefix + (x,))


def hnf_level(k):
    """Enumerate every upper column-HNF of determinant 3^k."""
    for exponents in compositions(k):
        diagonal = [3 ** e for e in exponents]
        cells = [(i, j) for i in range(3) for j in range(i + 1, 4)]
        ranges = [range(diagonal[i]) for i, _ in cells]
        for values in itertools.product(*ranges):
            H = [[0] * 4 for _ in range(4)]
            for i in range(4):
                H[i][i] = diagonal[i]
            for (i, j), value in zip(cells, values):
                H[i][j] = value
            yield tuple(tuple(row) for row in H)


def preimage_lattice(L1, R, T):
    """Unique L0={x in Z^4: x mod 3 lies in L1}, by minimal HNF scan."""
    k = 4 - len(L1)
    found = []
    for H in hnf_level(k):
        if lattice_image_mod3(H) == L1 and lattice_stable(H, R, T):
            found.append(H)
    assert len(found) == 1, (L1, len(found))
    return found[0]


PROJECTIVE_ROWS = []
for row in itertools.product(range(3), repeat=4):
    if not any(row):
        continue
    first = next(i for i, x in enumerate(row) if x)
    inv = pow(row[first], -1, 3)
    normalized = tuple(x * inv % 3 for x in row)
    if normalized not in PROJECTIVE_ROWS:
        PROJECTIVE_ROWS.append(normalized)
assert len(PROJECTIVE_ROWS) == 40


def index3_children(H, L1, R, T):
    """All stable index-3 sublattices H'<=H with the same top L1."""
    AR = action_in_lattice_basis(H, R)
    AT = action_in_lattice_basis(H, T)
    assert AR is not None and AT is not None
    children = set()
    for phi in PROJECTIVE_ROWS:
        # The C3 generator has only eigenvalue 1 in F3^*.
        if any((sum(phi[i] * AR[i][j] for i in range(4)) - phi[j]) % 3
               for j in range(4)):
            continue
        tphi = tuple(sum(phi[i] * AT[i][j] for i in range(4)) % 3
                     for j in range(4))
        if tphi != phi and tphi != tuple((-x) % 3 for x in phi):
            continue
        pivot = next(i for i, x in enumerate(phi) if x)
        inv = pow(phi[pivot], -1, 3)
        cols = []
        for i in range(4):
            if i == pivot:
                continue
            col = [0] * 4
            col[i] = 1
            col[pivot] = (-phi[i] * inv) % 3
            cols.append(col)
        col = [0] * 4
        col[pivot] = 3
        cols.append(col)
        K = tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))
        H2 = hnf_upper(matmul(H, K))
        if lattice_image_mod3(H2) == L1 and lattice_stable(H2, R, T):
            children.add(H2)
    return children


def canonical_residue(H, vector):
    """Canonical representative of Z^4/HZ^4 in [0,d_i) coordinates."""
    v = list(vector)
    for i in range(3, -1, -1):
        q, _ = divmod(v[i], H[i][i])
        if q:
            for r in range(i + 1):
                v[r] -= q * H[r][i]
    return tuple(v)


def finite_voltage_cycle(H, R, T, node_cap=1_500_000):
    """Find shortest simple dyadic cycle in the finite extension M/L ⋊ D6."""
    chords = [4, 5, 7, 8]
    edge_position = {edge: i for i, edge in enumerate(chords)}
    offsets = (0, 1, 2)
    transitions = {}
    for k in range(3):
        for e in (-1, 1):
            q = (k, e)
            for j, off in enumerate(offsets):
                edge = 3 * (k if e == 1 else (k - off) % 3) + j
                delta = [0] * 4
                if edge in edge_position:
                    delta[edge_position[edge]] = e
                q_next = ((k + e * off) % 3, -e)
                transitions[q, j] = (q_next, tuple(delta))

    root = ((0, 1), (0, 0, 0, 0))
    nodes = 0
    for length in (4, 8, 16, 32, 64):
        visited = {root}
        letters = []

        def dfs(q, voltage, previous, depth):
            nonlocal nodes
            nodes += 1
            if nodes > node_cap:
                raise OverflowError
            for j in range(3):
                if j == previous:
                    continue
                q2, delta = transitions[q, j]
                v2 = canonical_residue(H, tuple(voltage[i] + delta[i]
                                                for i in range(4)))
                state = (q2, v2)
                if depth + 1 == length:
                    if state == root:
                        return "".join(letters) + "abc"[j]
                elif state not in visited:
                    visited.add(state)
                    letters.append("abc"[j])
                    answer = dfs(q2, v2, j, depth + 1)
                    if answer:
                        return answer
                    letters.pop()
                    visited.remove(state)
            return None

        try:
            word = dfs(root[0], root[1], -1, 0)
        except OverflowError:
            return None, nodes, "node-cap"
        if word:
            assert word[0] != word[-1]
            return word, nodes, "found"
    return None, nodes, "not-found-through-64"


def certify_lattice_word(H, word, chords, R, T):
    path, current, diffs = diff_vectors(word, chords)
    assert path[0][0] == path[-1][0]
    assert word[0] != word[-1]
    assert all(word[i] != word[i + 1] for i in range(len(word) - 1))
    current_membership = hnf_membership_certificate(H, current)
    assert current_membership["member"], ("endpoint current not in L", current, H)
    difference_certificates = []
    for i, j, delta in diffs:
        rejection = hnf_membership_certificate(H, delta)
        assert not rejection["member"], ("prefix collision", i, j, delta, H)
        difference_certificates.append({"i": i, "j": j, "delta": list(delta),
                                        "nonmembership": rejection})
    # Independently verify uniqueness in the finite quotient state space.
    q = (0, 1)
    voltage = (0, 0, 0, 0)
    states = [(q, canonical_residue(H, voltage))]
    edge_position = {edge: i for i, edge in enumerate(chords)}
    offsets = (0, 1, 2)
    for letter in word:
        k, e = q
        j = "abc".index(letter)
        off = offsets[j]
        edge = 3 * (k if e == 1 else (k - off) % 3) + j
        delta = [0] * 4
        if edge in edge_position:
            delta[edge_position[edge]] = e
        voltage = tuple(voltage[i] + delta[i] for i in range(4))
        q = ((k + e * off) % 3, -e)
        states.append((q, canonical_residue(H, voltage)))
    assert states[0] == states[-1]
    assert len(set(states[:-1])) == len(word)
    return {
        "word": word,
        "length": len(word),
        "HNF": [list(row) for row in H],
        "SNF": list(smith_invariants(H)),
        "current": list(current),
        "current_membership": current_membership,
        "same_base_pair_count": len(diffs),
        "same_base_differences": difference_certificates,
    }


def run_ab(R, T, chords):
    stable = sorted(all_mod3_stable_subspaces(R, T), key=lambda L: (len(L), L))
    assert len(stable) == 12
    assert [sum(len(L) == d for L in stable) for d in range(5)] == [1, 4, 2, 4, 1]
    specs = {"A": A_WORD, "B": B_WORD}
    words_data = {}
    for name, word in specs.items():
        assert len(word) == 32
        assert word[0] != word[-1]
        assert all(word[i] != word[i + 1] for i in range(31))
        path, current, diffs = diff_vectors(word, chords)
        assert path[0][0] == path[-1][0]
        assert current == (0, 0, 0, 0)
        words_data[name] = {"word": word, "current": current, "diffs": diffs}

    # Check the explicit commutator factorizations letter-for-letter.
    for name, spec in DECOMPOSITIONS.items():
        rebuilt, conjugate = decomposition_word(spec)
        assert rebuilt == specs[name], (name, rebuilt, specs[name])
        assert len(conjugate) == 2 * len(spec["bridge"]) + len(spec["right"])

    table = []
    for L in stable:
        row = {"dimension": len(L), "basis": [list(v) for v in L]}
        for name, data in words_data.items():
            passed = word_mod3_pass(L, data["current"], data["diffs"])
            row[name] = "PASS" if passed else "FAIL"
            if passed:
                assert all(not in_mod3_subspace(L, delta)
                           for _, _, delta in data["diffs"])
        table.append(row)

    A_pass = {tuple(tuple(v) for v in row["basis"])
              for row in table if row["A"] == "PASS"}
    B_pass = {tuple(tuple(v) for v in row["basis"])
              for row in table if row["B"] == "PASS"}
    union = A_pass | B_pass
    assert len(A_pass) == 4 and len(B_pass) == 4 and len(union) == 5
    return table, words_data


def run_3adic(R, T, chords, max_k=5, search_max_k=5, node_cap=1_500_000):
    if max_k < 1:
        raise ValueError("max_k must be >=1")
    records, certificates, summary = [], [], []
    for name, generators in TOPS.items():
        L1 = rref_mod3(generators)
        H0 = preimage_lattice(L1, R, T)
        first_k = 4 - len(L1)
        assert math.prod(H0[i][i] for i in range(4)) == 3 ** first_k
        level = {H0}
        for k in range(first_k, max_k + 1):
            hist = Counter()
            next_level = set()
            for H in sorted(level):
                if k <= search_max_k:
                    word, nodes, status = finite_voltage_cycle(H, R, T, node_cap)
                else:
                    word, nodes, status = None, 0, "not-searched-by-request"
                record = {
                    "top_kernel": name,
                    "dimension_L1": len(L1),
                    "index_exponent_k": k,
                    "index": 3 ** k,
                    "HNF": [list(row) for row in H],
                    "SNF": list(smith_invariants(H)),
                    "word": word or "",
                    "length": len(word) if word else 0,
                    "nodes": nodes,
                    "status": status,
                }
                if word:
                    cert = certify_lattice_word(H, word, chords, R, T)
                    cert["top_kernel"] = name
                    cert["index_exponent_k"] = k
                    certificates.append(cert)
                    hist[len(word)] += 1
                    record["same_base_pair_count"] = cert["same_base_pair_count"]
                    record["current"] = cert["current"]
                else:
                    hist[status] += 1
                    record["same_base_pair_count"] = ""
                    record["current"] = ""
                records.append(record)
                if k < max_k:
                    next_level.update(index3_children(H, L1, R, T))
            summary.append({
                "top_kernel": name,
                "index_exponent_k": k,
                "number_of_stable_lattices": len(level),
                "cycle_length_histogram": {str(key): value for key, value in sorted(hist.items(), key=lambda z: str(z[0]))},
                "searched": k <= search_max_k,
                "all_found": (sum(hist.values()) == len(level) and not any(isinstance(x, str) for x in hist)) if k <= search_max_k else None,
            })
            level = next_level
    return records, certificates, summary


def main():
    parser = argparse.ArgumentParser(description="Round42 A/B + exact 3-adic stable-lattice search")
    parser.add_argument("--max-k", type=int, default=5,
                        help="enumerate all stable lattices with index 3^k up to this exponent")
    parser.add_argument("--search-max-k", type=int, default=5,
                        help="run the exact cycle DFS only through this index exponent")
    parser.add_argument("--node-cap", type=int, default=1_500_000,
                        help="DFS node cap per lattice and per run")
    parser.add_argument("--output-dir", default=".")
    args = parser.parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    start = time.time()

    R, T, chords = homology_matrices(3, 1, 2)
    assert chords == [4, 5, 7, 8]
    assert R == [[1, 1, 0, -1], [-1, 0, 1, 1], [1, 0, 0, 0], [0, 1, 0, 0]]
    assert T == [[-1, 0, 0, 0], [1, 0, -1, -1], [-1, -1, 0, 1], [0, 0, 0, -1]]
    assert mpow(R, 3) == eye(4) and matmul(T, T) == eye(4)
    assert matmul(T, matmul(R, T)) == mpow(R, 2)

    table, words_data = run_ab(R, T, chords)
    with (out / "EG_round42_AB_12_lattice_table.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["dimension", "basis", "A", "B"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in table:
            writer.writerow({"dimension": row["dimension"],
                             "basis": json.dumps(row["basis"], separators=(",", ":")),
                             "A": row["A"], "B": row["B"]})

    ab_diffs = {}
    for name, data in words_data.items():
        ab_diffs[name] = {
            "word": data["word"],
            "current": list(data["current"]),
            "same_base_pair_count": len(data["diffs"]),
            "same_base_differences": [
                {"i": i, "j": j, "delta": list(delta)}
                for i, j, delta in data["diffs"]
            ],
            "commutator_decomposition": DECOMPOSITIONS[name],
        }
    (out / "EG_round42_AB_prefix_differences.json").write_text(
        json.dumps(ab_diffs, indent=2), encoding="utf-8")

    records, certificates, summary = run_3adic(R, T, chords, args.max_k, args.search_max_k, args.node_cap)
    with (out / "EG_round42_3adic_lattice_search.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["top_kernel", "dimension_L1", "index_exponent_k", "index", "HNF", "SNF",
                  "word", "length", "nodes", "status", "same_base_pair_count", "current"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in records:
            row2 = dict(row)
            row2["HNF"] = json.dumps(row2["HNF"], separators=(",", ":"))
            row2["SNF"] = json.dumps(row2["SNF"], separators=(",", ":"))
            row2["current"] = json.dumps(row2["current"], separators=(",", ":")) if row2["current"] != "" else ""
            writer.writerow(row2)
    (out / "EG_round42_3adic_prefix_certificates.json").write_text(
        json.dumps(certificates, indent=2), encoding="utf-8")
    (out / "EG_round42_3adic_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8")
    top_data = {}
    for name, generators in TOPS.items():
        L1 = rref_mod3(generators)
        H0 = preimage_lattice(L1, R, T)
        top_data[name] = {
            "L1_generators": [list(v) for v in generators],
            "L1_RREF_basis": [list(v) for v in L1],
            "dimension_L1": len(L1),
            "minimum_index_exponent": 4 - len(L1),
            "preimage_HNF": [list(row) for row in H0],
            "preimage_SNF": list(smith_invariants(H0)),
        }
    (out / "EG_round42_3adic_top_kernels.json").write_text(
        json.dumps(top_data, indent=2), encoding="utf-8")

    print("P1: A/B exact word verification")
    for name, data in words_data.items():
        spec = DECOMPOSITIONS[name]
        print(f"  {name}: len=32, C={data['current']}, same-base-differences={len(data['diffs'])}, "
              f"commutator=PASS ({spec['left']}, {spec['bridge']}, {spec['right']})")
    print("  stable-subspace dimensions: 1,4,2,4,1; A passes 4/12; B passes 4/12; union 5/12")
    for row in table:
        print(f"  dim {row['dimension']} {row['basis']}: A={row['A']} B={row['B']}")

    print("P2: exhaustive stable 3-adic lattice search (finite index range)")
    for row in summary:
        print(f"  {row['top_kernel']} k={row['index_exponent_k']}: "
              f"lattices={row['number_of_stable_lattices']}, "
              f"cycle lengths={row['cycle_length_histogram']}, searched={row['searched']}, all_found={row['all_found']}")
    print(f"  searched lattices={len(records)}, certified words={len(certificates)}, "
          f"elapsed={time.time()-start:.3f}s")
    print("  NOTE: finite index search is not an unbounded-exponent proof.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
