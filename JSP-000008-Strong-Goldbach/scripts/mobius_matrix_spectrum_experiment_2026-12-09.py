import math
import numpy as np


def mobius_sieve(limit: int) -> np.ndarray:
    """Return mu(n) for 0 <= n <= limit using a linear sign sieve."""
    mu = np.ones(limit + 1, dtype=np.int8)
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, limit + 1):
        if not prime[p]:
            continue
        prime[p * p :: p] = False
        mu[p :: p] *= -1
        if p * p <= limit:
            mu[p * p :: p * p] = 0
    mu[0] = 0
    return mu


def run() -> None:
    values = [20_000, 30_030, 36_000, 65_536, 72_072,
              100_000, 120_000, 180_180, 250_000, 500_000]
    for n in values:
        r = math.isqrt(n // 2)
        mu = mobius_sieve(n)
        m = np.arange(1, r + 1, dtype=np.int64)[:, None]
        k = np.arange(1, r + 1, dtype=np.int64)[None, :]
        matrix = mu[n - m * k].astype(np.float64)
        norm = float(np.linalg.svd(matrix, compute_uv=False)[0])
        scale = math.sqrt(2 * r)
        print(f"N={n:6d} R={r:4d} norm={norm:9.4f} "
              f"sqrt(2R)={scale:7.3f} ratio={norm/scale:7.3f} "
              f"frob2={int(np.sum(matrix * matrix)):8d}")


if __name__ == "__main__":
    run()
