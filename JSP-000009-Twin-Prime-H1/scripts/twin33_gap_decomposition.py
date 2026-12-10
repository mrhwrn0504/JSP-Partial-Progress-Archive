#!/usr/bin/env python3
"""Round 33: exact source-loss and analytic-guard decomposition.

No network access. All rational constants below are copied from the frozen
prime-gaps-lean TrialData182.lean / SourceData182.lean snapshot.

What this certifies:
  * the exact 39D source-restoration penalty arithmetic;
  * the four additive penalty components and percentages;
  * three tight analytic guard margins from the 98 old/new source rows;
  * the coarse-cell profile-shape comparison and simplex-volume proxy.

What it does NOT certify:
  * any 38D full 726-coefficient quotient;
  * a bound on the 38D source-loss penalty;
  * LocalFourierHypothesis or IncidenceSecondaryFamily182;
  * DHL[38,2] or H1 <= 176.

Run: python twin33_gap_decomposition.py
"""
from fractions import Fraction as F

# Exact aggregate sums extracted from SourceData182.lean:
INNER = F(
    834562670240123240871529954241880142343099801215057225567101302894624451282862700614175206514407033,
    31253750512459219175270651861729160601887339851705437715955482267696895098880000000000000000000000000000,
)
GAMMA_UP = F(18050908830821417467758340579, 16875000000000000000000000000)
GAMMA_LO = F(16542766919178582532241659421, 16875000000000000000000000000)
COMMON_T = F(11, 10)
SUM_NORMALIZED_A = F(
    161628817049565628541515318536261339434722917266661781187590512053743145074294768878003142445244226334174962772477299431977078661553629559909021893852585589817181360250554437121863112407331956567149321928334761051133319320418951,
    5581651286026779594015208166637997955206174083286896347999572753906250000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
)
SUM_SQRT_UPPER = F(
    77671347598882599745210115901840301054469352984055678571,
    1000000000000000000000000000000000000000000000000000000000000,
)
CAP_SURPLUS = F(9968877639291, 36028797018963968)

# Exact 39D penalty formula from SourceRestorationData182.lean.
P_INNER = INNER
P_GAMMA = GAMMA_UP * INNER / COMMON_T
P_OUTER_CROSS = 2 * SUM_SQRT_UPPER
P_OUTER_MASS = (COMMON_T - GAMMA_LO) * SUM_NORMALIZED_A
P_TOTAL = P_INNER + P_GAMMA + P_OUTER_CROSS + P_OUTER_MASS
MARGIN = CAP_SURPLUS - P_TOTAL

# Tight rows in TrialData182.lean, with tau=10^-12 and sigma=1/2-41361/100000+2tau.
TAU = F(1, 10**12)
SIGMA = F(1, 2) - F(41361, 100000) + 2 * TAU
GAMMA_LOW = F(1, 2) - SIGMA
GAMMA_HIGH = F(9, 20)

# New ladder, first order-1 row (index 0): 54u+15v+5sigma<1.
O1_W = F(745751395251011, 283498812000000000)
O1_D = F(745496910019, 26249890000000)
MARGIN_ORDER1 = 1 - (54 * (O1_W + TAU) + 15 * (O1_D + TAU) + 5 * SIGMA)

# New ladder, first order-2 row (index 12): 56u+16v+4sigma<1.
O2_W = F(2164475801517014617345404953, 311377259145843957780000000000)
O2_D = F(18430042469260661640520199, 1112061639806585563500000000)
MARGIN_ORDER2 = 1 - (56 * (O2_W + TAU) + 16 * (O2_D + TAU) + 4 * SIGMA)

# New ladder, order-3 row (index 24): 3/2+40u+16v<5 gamma_lo.
O3_W = F(23413159363639731136753855832158147129, 2462778326684474380093427642160000000000)
O3_D = F(722579550391897761938549998924563809, 61569458167111859502335691054000000000)
MARGIN_ORDER3 = 5 * GAMMA_LOW - (F(3, 2) + 40 * (O3_W + TAU) + 16 * (O3_D + TAU))

# New ladder last row: omega=71/5000, delta=96799/32000000000.
LAST_W = F(71, 5000)
LAST_D = F(96799, 32000000000)
MARGIN_SMOOTH_A = F(34941, 100000) - TAU - (
    F(1, 4) + 7 * (LAST_W + TAU) + 2 * (LAST_D + TAU)
)
MARGIN_SMOOTH_B = F(2159, 25000) - 2 * TAU - (
    F(1, 30) + F(56, 15) * max(LAST_W + TAU, F(1, 100)) + F(4, 15) * (LAST_D + TAU)
)

# Original source component caps and the safe total-mass cutoff used in rounds 30-32.
CAPS = [
    F(1629040064527, 4300781977600),
    F(10203225535399, 21503909888000),
    F(21229937030597, 32255864832000),
]
RADIUS = F(1379373467, 1312494500)
SAFE_TOTAL_CAP = F(140306, 393216) * RADIUS

# The custom round-32 coordinate weight has psi_0=7332 and psi_181=188.
CUSTOM_ENDPOINT_RATIO = F(188, 7332)


def original_profile_at_fine_cell(j: int) -> F:
    mesh = RADIUS / 393216
    t = (F(j) + F(1, 2)) * mesh
    return F(21, 200) / (1 + t / 100) + F(179, 200) / (1 + F(907, 5) * t)


def original_coarse_average(j: int) -> F:
    # Average the original fine-grid profile over one 768-cell coarse bin.
    q = 768
    return sum((original_profile_at_fine_cell(q * j + u) for u in range(q)), F(0)) / q


def main() -> None:
    assert P_TOTAL == P_INNER + P_GAMMA + P_OUTER_CROSS + P_OUTER_MASS
    assert F(65213759, 10**12) < MARGIN
    assert MARGIN_ORDER1 == F(1500421, 10**12)
    assert MARGIN_ORDER2 == F(5001, 3125000000)
    assert MARGIN_ORDER3 == F(800217, 500000000000)
    assert MARGIN_SMOOTH_A == F(1580021, 400000000000)
    assert MARGIN_SMOOTH_B == F(12526669, 10**12)

    print("39D source-restoration penalty (exact rational arithmetic)")
    for label, value in [
        ("inner 137-certificate total", P_INNER),
        ("gamma/common-T correction", P_GAMMA),
        ("outer 60 cross term", P_OUTER_CROSS),
        ("outer 60 mass/residual term", P_OUTER_MASS),
    ]:
        print(f"  {label:34s} {float(value):.15g}  ({float(value/P_TOTAL*100):.6f}%)")
    print(f"  {'TOTAL P39':34s} {float(P_TOTAL):.15g}")
    print(f"  {'cap surplus Q39-1':34s} {float(CAP_SURPLUS):.15g}")
    print(f"  {'remaining margin':34s} {float(MARGIN):.15g}")
    print()

    print("Tight analytic guard slacks in the 98 old/new source rows")
    print(f"  order-1 guard: {float(MARGIN_ORDER1):.12g}")
    print(f"  order-2 guard: {float(MARGIN_ORDER2):.12g}")
    print(f"  order-3 Type-III guard: {float(MARGIN_ORDER3):.12g}")
    print(f"  last-row smooth-A guard: {float(MARGIN_SMOOTH_A):.12g}")
    print(f"  last-row smooth-B guard: {float(MARGIN_SMOOTH_B):.12g}")
    print("  counts from TrialData182: 43 old = 12/12/19; 55 new = 12/12/31")
    print("  combined order counts: 24/24/50 (orders 1/2/3)")
    print()

    print("Profile/support mismatch in rounds 30-32")
    a0 = original_coarse_average(0)
    a181 = original_coarse_average(181)
    original_ratio = a181 / a0
    print(f"  original profile coarse avg at j=0:   {float(a0):.12g}")
    print(f"  original profile coarse avg at j=181: {float(a181):.12g}")
    print(f"  original profile endpoint ratio:      {float(original_ratio):.12g}")
    print(f"  custom psi endpoint ratio:             {float(CUSTOM_ENDPOINT_RATIO):.12g}")
    print(f"  relative flattening factor:            {float(original_ratio/CUSTOM_ENDPOINT_RATIO):.6g}x")
    print(f"  safe total-mass cutoff a*:             {float(SAFE_TOTAL_CAP):.12g}")
    print("  component fragment caps:", ", ".join(f"{float(x):.12g}" for x in CAPS))
    proxy = 38 * (1 - F(140306, 393216))**38
    print(f"  flat-simplex union-volume proxy:        {float(proxy):.12g}")
    print("  NOTE: this volume proxy is not an operator-norm bound.")
    print()

    print("Decision thresholds (P39 reused only as a benchmark)")
    print(f"  for positive margin under P39: Q38 > {1+P_TOTAL:.12g}")
    print(f"  for 39D-sized cap surplus:     Q38 > {1+CAP_SURPLUS:.12g}")
    print("PASS: exact source penalty and guard arithmetic")


if __name__ == "__main__":
    main()
