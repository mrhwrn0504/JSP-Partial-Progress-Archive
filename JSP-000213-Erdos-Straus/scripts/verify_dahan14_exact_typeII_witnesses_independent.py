#!/usr/bin/env python3
"""Independent replay of the 14 Dahan Type II witness triples.

Uses deterministic Miller-Rabin for 32-bit integers (bases 2,3,5,7,11),
then checks the divisor congruences and the final Egyptian-fraction identity.
This does not import audit_dahan14_table.py.
"""
from __future__ import annotations
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV = HERE / "dahan14_exact_typeII_witnesses.csv"


def is_prime_32(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def main() -> None:
    with CSV.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 14
    for r in rows:
        n, u, a, s = (int(r[k]) for k in ("n", "u", "a", "s"))
        v, c, alpha = (int(r[k]) for k in ("v", "c", "alpha"))
        K, sigma = (int(r[k]) for k in ("K", "sigma"))
        x, y, z = (int(r[k]) for k in ("x", "y", "z"))
        assert is_prime_32(n) and n % 24 == 1
        assert math.gcd(u, a) == 1
        assert (a * n + u) % s == 0
        assert (s + 1) % (4 * u * a) == 0
        assert v == (a * n + u) // s
        assert u + v == a * c
        assert n + c == 4 * K
        assert K == alpha * u * v
        assert sigma == (K // u) * a and K % u == 0
        assert x == K and y == sigma * n
        assert (c * sigma - K) > 0
        assert n * sigma * K == z * (c * sigma - K)
        assert 4 * x * y * z == n * (x * y + x * z + y * z)
    # The misprinted table value is composite and does not satisfy s=39.
    bad = 1742409
    assert not is_prime_32(bad)
    assert bad == 9 * 193601
    assert (2 * bad + 1) % 39 == 13
    print("PASS: independent Miller-Rabin primality checks for 14/14 primes")
    print("PASS: 14/14 (u,a,s) congruence/divisibility conditions")
    print("PASS: 14/14 exact reconstructed unit-fraction identities")
    print("PASS: misprinted 1742409 is composite and fails the s=39 divisibility")


if __name__ == "__main__":
    main()
