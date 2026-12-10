#!/usr/bin/env python3
"""Exact audit of Dahan arXiv:2608.24035v2, Proposition 3.13, Table 1.

Checks all 14 primes listed in Proposition 3.8 against the (u,a,s)
certificates in Proposition 3.13, reconstructs the corresponding Type II
unit-fraction triple using Theorems 3.9 and 2.3, and checks the exact integer
identity 4xyz = n(xy+xz+yz).

The printed Table 1 appears to contain 1742409 in place of 1724209. The latter
is the prime in Proposition 3.8 and is the one for which (u,a,s)=(1,2,39)
works. 1742409 = 9*193601 is composite and does not satisfy the table entry.
"""
from __future__ import annotations
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Proposition 3.8's 14 primes; Proposition 3.13's (u,a,s) entries.
ROWS = [
    (409, 1, 2, 7),
    (577, 1, 2, 7),
    (5569, 1, 2, 47),
    (9601, 1, 2, 111),
    (23929, 1, 2, 7),
    (83449, 3, 2, 791),
    (102001, 5, 3, 1319),
    (329617, 1, 2, 15),
    (712321, 1, 2, 23),
    (1134241, 1, 2, 7),
    (1724209, 1, 2, 39),
    (1726201, 1, 2, 1983),
    (5212561, 1, 2, 87),
    (8813281, 1, 5, 2099),
]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for d in range(3, math.isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def factor_small(n: int) -> list[int]:
    out = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def main() -> None:
    records = []
    for n, u, a, s in ROWS:
        assert is_prime(n), f"n not prime: {n}"
        assert n % 24 == 1, f"wrong residue class: {n}"
        assert math.gcd(u, a) == 1
        assert s > 0 and (a * n + u) % s == 0
        assert (s + 1) % (4 * u * a) == 0
        v = (a * n + u) // s
        assert (u + v) % a == 0
        c = (u + v) // a
        assert (n + c) % 4 == 0
        K = (n + c) // 4
        assert (u * v) > 0 and K % (u * v) == 0
        alpha = (n + c) // (4 * u * v)
        assert alpha > 0
        assert u <= 5 and a <= 5
        # Theorem 2.3: sigma = (K/u)*a, x=K, y=sigma*n,
        # z=n*sigma*K/(c*sigma-K).
        assert K % u == 0
        sigma = (K // u) * a
        x = K
        y = sigma * n
        numerator = n * sigma * K
        denominator = c * sigma - K
        assert denominator > 0 and numerator % denominator == 0
        z = numerator // denominator
        assert x > 0 and y > 0 and z > 0
        assert 4 * x * y * z == n * (x * y + x * z + y * z)
        records.append({
            "n": n, "u": u, "a": a, "s": s, "v": v, "c": c,
            "alpha": alpha, "K": K, "sigma": sigma,
            "x": x, "y": y, "z": z,
            "gcd_u_a": math.gcd(u, a),
            "divides_an_plus_u": True,
            "s_congruence": True,
            "unit_fraction_identity": True,
        })

    wrong = 1742409
    assert not is_prime(wrong)
    assert factor_small(wrong) == [3, 3, 193601]
    assert (2 * wrong + 1) % 39 != 0

    csv_path = ROOT / "dahan14_exact_typeII_witnesses.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    json_path = ROOT / "dahan14_exact_typeII_witnesses.json"
    json_path.write_text(json.dumps({
        "source": "Benjamin Dahan, arXiv:2608.24035v2, Proposition 3.8 and 3.13",
        "corrected_table_prime": 1724209,
        "printed_table_entry": 1742409,
        "printed_entry_factorization": "3^2 * 193601",
        "verified_count": len(records),
        "records": records,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("PASS: 14/14 Proposition 3.8 primes are prime and congruent to 1 mod 24")
    print("PASS: 14/14 (u,a,s) divisibility and residue conditions")
    print("PASS: 14/14 reconstructed positive integer triples satisfy 4xyz=n(xy+xz+yz)")
    print("CORRECTION: 1742409 is composite = 3^2 * 193601; 1724209 is the valid prime")
    print(f"CSV: {csv_path.name}")
    print(f"JSON: {json_path.name}")


if __name__ == "__main__":
    main()
