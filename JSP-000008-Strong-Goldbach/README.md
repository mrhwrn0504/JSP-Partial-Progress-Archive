# JSP-000008 · Strong Goldbach conjecture

- **Justin Sun Prize problem:** `JSP-000008`
- **Status:** Open; this is partial research, not a proof of the conjecture or an official prize submission.

## Published materials

- `docs/initial-dossier/`: the complete 11-file initial dossier (`00`–`10`) and its SHA-256 manifest.
- `docs/research/`: the canonical research record `11` and all continuation notes `12`–`18`.
- `scripts/`: the December 9 Möbius matrix spectrum experiment.
- `lean/StrongGoldbachRecent.lean`: two standalone Lean auxiliary theorems.
- `docs/RELEASE_SCOPE.md`: the included files and excluded duplicate/recovery material.
- `docs/SOURCE_PROJECT.md`: provenance and link for the separate 297-module Lean project.

## Lean supplement

The Lean file uses only `Std` and compiles with Lean 4.36.0. It proves:

1. A three-class parity detector identity on the restricted support `1 ≤ j ≤ 3`.
2. An abstract common-square row-vanishing lemma.

These are exact auxiliary identities. The second assumes the square-divisor-zero property of its input function; it does not prove a Möbius cancellation estimate.

## Unresolved point

The unrestricted Strong Goldbach conjecture remains open in this work. The central missing step is a pointwise signed-correlation/negative-error estimate for each fixed even target. Average estimates, density-one statements, neighboring-target results, and finite verification do not close that gap.

The separate 297-module project is linked, not redistributed, because its upstream repository has no declared license and redistribution permission is unconfirmed.
