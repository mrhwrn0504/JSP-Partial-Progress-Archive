# TwinPrimeLaplace v4 — Compile Checklist (Twin Round 100, 2026-11-21)

Status: PLAN ONLY. No target Mathlib compile environment exists yet
(Mathlib tarball decision pending with Zhao). This checklist is NOT a
compile result. v4 remains an UNCOMPILED candidate file.

Source file: `TwinPrimeLaplace_Coercion.lean` (v4).
Target Mathlib commit: `bbcd1968ee6950abe88b85dba6995da346c4b2a8`.
Lean toolchain: `leanprover/lean4:v4.34.0-rc2`, Lake 5.0.0.

## 1. Generated-name confirmation

```lean
#check @BoundedContinuousFunction.sum_apply
#check @BoundedContinuousFunction.add_apply
```

Expected (from to_additive's standard naming; mul_apply and prod_apply
carry a bare `#[to_additive]` attribute, Basic.lean lines 509 and 571):
`sum_apply` generated from `prod_apply` (Basic.lean:572-574),
`add_apply` generated from `mul_apply` (Basic.lean:510-511).
Confirm actual names, namespaces, and full parameter signatures.

## 2. Typeclass instance synthesis

```lean
#synth BoundedMul ℂ
#synth ContinuousMul ℂ
#synth NormedAddCommGroup ℂ
```

Save complete output, including failures. Also check the full instance
combination BCF products need (not just the base complex types).

## 3. Compile order (corrected, R100 follow-up critique)

IMPORTANT: `hnorm` and `hbound` are local `have`s INSIDE the `phiBCF`
definition, not standalone theorems — they cannot be compiled by name.
Test them in a temporary test file by copying the local proofs, or
compile the whole `phiBCF` definition.

1. Test `hnorm` separately (in a temp file): `rw [Complex.norm_exp_ofReal]`;
   `exact (Real.exp_le_one_iff).2 (by positivity)`.
2. Test `hbound` separately (in a temp file): `dist_le_norm_add_norm` calc chain.
3. Compile the complete `phiBCF` definition.
4. Compile `phiBCF_coe` (funext x; rfl, per `mkOfBound_coe`, Basic.lean:122).
5. Compile the BCF pointwise-operation bridge lemmas:
   `coe_bcf_prod` (prod_apply + pow_apply), `coe_bcf_sum` (sum_apply),
   `coe_bcf_mul` (mul_apply), `coe_bcf_pow` (pow_apply),
   `coe_bcf_add` (add_apply), `coe_bcf_smul` (smul_apply + rfl).
6. Compile the monomial and linear-combination bridges:
   `coe_expMonomial_eq` (explicit `Finset.univ`, congr 1, funext,
   `Finset.prod_congr`, `phiBCF_coe`), `coe_bcf_linear_combination`.
7. Compile the P and Q integral bridges
   (`integral_congr_ae` + `filter_upwards` + `congrFun`; confirm the
   Q version's measure is `∂Q`).
8. Compile the complete file from a clean environment.

This order distinguishes local-proof errors from definition errors in
the formal file.

## 4. Log management

Every compilation must preserve: the complete original input file,
the Mathlib commit identifier, the Lean version and toolchain info,
the complete compile output, the success/failure status, and the diffs
before/after fixes. Rules: do not skip failed steps; do not guess APIs
from error messages; fix only located problems each time; after a fix,
re-run the related lemma(s) AND the full-file compilation; finally save
the complete success log.

## 5. Current status (2026-11-21, R100)

- v4 file text: organized.
- Specified API source verification: partly done (see the file's
  verification table: 14 directly-verified APIs, 1 evidence-inferred
  item `Complex.norm_real`, 10 remaining compile checks).
- Typeclass instance synthesis: NOT executed.
- Monomial coercion compilation: NOT executed.
- Linear-combination coercion compilation: NOT executed.
- P/Q integral lemma compilation: NOT executed.
- Full-file compilation: NOT executed.
