#!/usr/bin/env python3
"""Exact d=3 rescues among primes missed by d=1,2 Type-II channels.

Usage: python3 es_d3_rescue_exact.py X

For each prime p <= X with p == 1 (mod 4), this checks the exact divisor
criterion in channels h=1,2,3: for some u with u*(4*h*u-2) <= p,
N=p+4*h*u*u has a (not necessarily prime) divisor s == -1 (mod 4*h*u).
For each p missed by h=1 and h=2 but hit by h=3, it prints a witness and
verifies the resulting three-term identity using Fraction.

Primality/factorization are deterministic for the intended range X < 2^62;
the Miller-Rabin bases used are deterministic below 2^64.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import isqrt
from functools import lru_cache


def prime_flags(n: int) -> bytearray:
    f = bytearray(b"\x01") * (n + 1)
    f[0] = 0
    if n >= 1:
        f[1] = 0
    for q in range(2, isqrt(n) + 1):
        if f[q]:
            st = q * q
            f[st:n + 1:q] = b"\x00" * (((n - st) // q) + 1)
    return f


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


@lru_cache(maxsize=100_000)
def factor_powers(n: int) -> tuple[tuple[int, int], ...]:
    factors: list[int] = []

    def split(m: int) -> None:
        if m == 1:
            return
        if is_prime(m):
            factors.append(m)
            return
        q = pollard_rho(m)
        split(q)
        split(m // q)

    split(n)
    factors.sort()
    out: list[tuple[int, int]] = []
    for q in factors:
        if out and out[-1][0] == q:
            out[-1] = (q, out[-1][1] + 1)
        else:
            out.append((q, 1))
    return tuple(out)


def divisors_from_powers(pw: tuple[tuple[int, int], ...]):
    ds = [1]
    for q, e in pw:
        old = ds
        ds = []
        power = 1
        for _ in range(e + 1):
            ds.extend(d * power for d in old)
            power *= q
    return ds


def max_u(p: int, h: int) -> int:
    u = 0
    while (u + 1) * (4 * h * (u + 1) - 2) <= p:
        u += 1
    return u


def find_witness(p: int, h: int):
    for u in range(1, max_u(p, h) + 1):
        m = 4 * h * u
        n = p + 4 * h * u * u
        for s in divisors_from_powers(factor_powers(n)):
            if s > 1 and s % m == m - 1:
                r = n // s
                numerator = p + r
                if numerator % m:
                    raise AssertionError("divisor criterion failed to make v integral")
                v = numerator // m
                t = (s + 1) // m
                if min(t, r, v) <= 0:
                    raise AssertionError("nonpositive reconstructed parameter")
                return (u, s, t, r, v)
    return None


def local_residue_survivors(modulus: int = 840):
    """Residues not covered by witnesses s|modulus in h=1,2,3."""
    covered: set[int] = set()
    max_cutoff = 0
    for h in (1, 2, 3):
        for s in range(2, modulus + 1):
            if modulus % s:
                continue
            for u in range(1, (s + 1) // (4 * h) + 1):
                m = 4 * h * u
                if (s + 1) % m:
                    continue
                max_cutoff = max(max_cutoff, u * (m - 2))
                target = (-4 * h * u * u) % s
                for c in range(1, modulus + 1, 4):
                    if c % s == target:
                        covered.add(c % modulus)
    survivors = [c for c in range(1, modulus + 1, 4)
                 if c % modulus not in covered]
    return max_cutoff, survivors


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("X", type=int)
    args = ap.parse_args()
    x = args.X
    if x < 5 or x >= 2**62:
        ap.error("X must satisfy 5 <= X < 2^62")
    flags = prime_flags(x)
    prime_count = 0
    rescues = []
    remaining = []
    d12_miss_count = 0
    for p in range(5, x + 1, 4):
        if not flags[p]:
            continue
        prime_count += 1
        if find_witness(p, 1) is not None:
            continue
        if find_witness(p, 2) is not None:
            continue
        d12_miss_count += 1
        w3 = find_witness(p, 3)
        if w3 is None:
            remaining.append(p)
            continue
        u, s, t, r, v = w3
        lhs = Fraction(4, p)
        rhs = Fraction(1, 3 * u * v) + Fraction(1, 3 * t * u * p) + Fraction(1, 3 * t * v * p)
        if lhs != rhs:
            raise AssertionError(f"identity failed at p={p}")
        rescues.append((p, u, s, t, r, v))

    print(f"X={x}; primes p == 1 (mod 4): {prime_count}")
    print(f"miss d<=2 (exact divisor criterion): {d12_miss_count}")
    print(f"rescued by d=3: {len(rescues)}")
    for p, u, s, t, r, v in rescues:
        print(f"p={p}: u={u}, s={s}, t={t}, r={r}, v={v}; "
              f"p=12*u*v-r={12*u*v-r}, u+v=t*r={t*r}; identity=PASS")
    print(f"miss d<=3: {len(remaining)}")
    print("first 20 d<=3 misses:", " ".join(map(str, remaining[:20])))
    print("all d<=3 misses:", " ".join(map(str, remaining)))
    print("observed miss residues mod 840:",
          " ".join(map(str, sorted({p % 840 for p in remaining}))))
    cutoff, local_classes = local_residue_survivors(840)
    print(f"necessary local classes mod 840 for p >= {cutoff + 1}:")
    print(" ".join(map(str, local_classes)))


if __name__ == "__main__":
    main()
