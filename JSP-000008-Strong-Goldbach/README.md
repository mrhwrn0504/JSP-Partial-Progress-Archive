# JSP-000008 · Strong Goldbach conjecture

- **Justin Sun Prize problem:** `JSP-000008`
- **Status:** Open; this is partial progress, not a proof of the conjecture or an official prize submission.

## What this contribution formalizes

`lean/StrongGoldbachRecent.lean` is a standalone Lean 4 file using only `Std`. It proves two exact auxiliary statements:

1. **Three-class parity detector.** If an integer-valued count `j` lies in `{1,2,3}`, the indicator of the `j = 1` class is the alternating-parity detector with the `j = 3` class subtracted.
2. **Common-square row vanishing.** Any function assumed to vanish on inputs divisible by a nonzero square also vanishes at `N - m*k` when that square divides both `N` and `m`.

These are elementary identities/transfer lemmas that can be reused in parity and Möbius-correlation arguments. The second theorem assumes the square-divisor vanishing property; it does not prove a Möbius cancellation estimate.

## Verification

From this directory, run:

```text
lean lean/StrongGoldbachRecent.lean
```

Checked locally with Lean 4.36.0. The file's `#print axioms` output reports only Lean's standard `propext` dependency for each theorem. There are no user-declared axioms, `sorry`, or `admit`.

## Main unresolved gap

The strong Goldbach statement still requires a pointwise argument for every sufficiently large even target. Average or density-one estimates and adjacent-target cancellation do not rule out an isolated exceptional even number. The needed fixed-target signed correlation/negative-error estimate has not been proved here. Thus no unconditional theorem asserting Strong Goldbach is claimed.
