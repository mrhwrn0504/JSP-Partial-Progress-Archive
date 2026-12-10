/-
  TwinPrimeLaplace_Coercion.lean — CANDIDATE FILE, UNCOMPILED.
  File v4. Assembled from Twin Prime Rounds 87–99 (ChatGPT third dialog,
  2026-11-21). Local copy of the dialog's v4 text.
  Status: candidate text only. NOT compiled against Mathlib commit
  bbcd1968ee6950abe88b85dba6995da346c4b2a8. Do NOT claim it compiles.
  Known unverified items (see round log R94):
  - Complex.norm_real, Complex.dist_eq: names/directions unverified in-commit
    (norm_real's EXISTENCE is confirmed by in-commit usage at
    Exponential.lean:459, exact statement not yet read; usage in
    Analysis/Complex/Basic.lean:72,76,284,458 strongly indicates
    ‖(r : ℂ)‖ = ‖r‖ (real norm, not |r|) — line 284 uses it as the
    norm-preservation witness for the linear isometry ofRealLI, and line 458
    follows it with Real.norm_of_nonneg, which acts on ‖r‖. So the R95
    follow-up critique is confirmed: Real.norm_eq_abs must be kept after
    norm_real in the old chain. Moot in this file version, which uses
    norm_exp_ofReal for hnorm.)
  - dist_eq_norm VERIFIED (Jett, locked commit): Mathlib/Analysis/Normed/
    Group/Basic.lean line 761, `alias dist_eq_norm := dist_eq_norm_sub`.
  - dist_le_norm_add_norm VERIFIED (Jett, locked commit): same file lines
    163–164, `@[to_additive dist_le_norm_add_norm] theorem
    dist_le_norm_add_norm' (a b : E) : dist a b ≤ ‖a‖ + ‖b‖`. The hbound
    in this file now uses it, so no dist rewriting is needed at all.
  - hnorm now uses Complex.norm_exp_ofReal (verified: Exponential.lean:710,
    @[simp], theorem norm_exp_ofReal (x : ℝ) : ‖exp x‖ = Real.exp x),
    which bypasses the norm_real / Real.norm_eq_abs / abs_of_pos chain
    entirely. The R94 chain's `abs_of_pos (Real.exp_pos)` defect is moot
    in this version, but the old chain is recorded in the round log (R94/R95).
  - Q version of integral_coe_expMonomial_eq added (R95).
  - BCF pointwise-operation lemmas VERIFIED (Jett, locked commit):
    Mathlib/Topology/ContinuousMap/Bounded/Basic.lean (800 lines):
    mkOfBound_coe line 122 (`(mkOfBound f C h : α → β) = (f : α → β) := rfl`
    — this justifies phiBCF_coe's rfl and the whole rfl-based coercion
    approach); mul_apply lines 510–511 (`(f * g) x = f x * g x := rfl`,
    @[to_additive] → add_apply); pow_apply lines 533–534
    (`(f ^ n) x = f x ^ n := rfl`); prod_apply lines 572–574
    (`(∏ i ∈ s, f i) a = ∏ i ∈ s, f i a := by simp`, @[to_additive] →
    sum_apply); smul_apply line 713 (`(c • f) x = c • f x := rfl`).
    Consequence: coe_bcf_prod / coe_bcf_sum need NO Finset induction —
    prod_apply + pow_apply (resp. sum_apply) prove them directly; the
    local file now uses those short proofs (R98).
  - phiBCF_coe / coe_bcf_mul / coe_bcf_pow / coe_bcf_add / coe_bcf_smul
    use `rfl` after funext — definitional unfolding unverified.
  - coe_bcf_prod / coe_bcf_sum rewrite chains (prod_insert / sum_insert,
    conv positions) unverified.
  - integral_coe_expMonomial_eq: only P version given; Q version missing.
  Verified by Jett (direct source read at bbcd1968):
  - Complex.ofReal_exp exists (Analysis/Complex/Exponential.lean:191).
  - Real.exp_le_one_iff exists (same file:340).
-/

import Mathlib

noncomputable section

namespace TwinPrimeLaplace

variable (n : ℕ)

abbrev E (n : ℕ) := Fin n → ℝ≥0

variable (P Q : Measure (E n))
variable [IsFiniteMeasure P] [IsFiniteMeasure Q]

def phiBCF (i : Fin n) : E n →ᵇ ℂ := by
  let f : ContinuousMap (E n) ℂ :=
    ⟨fun x => Complex.exp (-(x i : ℝ) : ℂ), by fun_prop⟩
  have hnorm (x : E n) : ‖Complex.exp (-(x i : ℝ) : ℂ)‖ ≤ 1 := by
    rw [Complex.norm_exp_ofReal]
    exact (Real.exp_le_one_iff).2 (by positivity)
  refine BoundedContinuousFunction.mkOfBound f 2 ?_
  intro x y
  calc dist (f x) (f y) ≤ ‖f x‖ + ‖f y‖ := dist_le_norm_add_norm _ _
    _ ≤ 1 + 1 := add_le_add (hnorm x) (hnorm y)
    _ = 2 := by norm_num

theorem phiBCF_coe (i : Fin n) :
    (phiBCF n i : E n → ℂ) = fun x => Complex.exp (-(x i : ℝ) : ℂ) := by
  funext x
  rfl

theorem coe_bcf_mul (a b : E n →ᵇ ℂ) :
    ((a * b : E n →ᵇ ℂ) : E n → ℂ) =
      fun x => (a : E n → ℂ) x * (b : E n → ℂ) x := by
  funext x
  exact BoundedContinuousFunction.mul_apply a b x

theorem coe_bcf_pow (a : E n →ᵇ ℂ) (m : ℕ) :
    ((a ^ m : E n →ᵇ ℂ) : E n → ℂ) = fun x => (a : E n → ℂ) x ^ m := by
  funext x
  exact BoundedContinuousFunction.pow_apply m a x

theorem coe_bcf_prod (k : Fin n → ℕ) (s : Finset (Fin n)) :
    ((s.prod (fun i => (phiBCF n i) ^ k i) : E n →ᵇ ℂ) : E n → ℂ) =
      fun x => s.prod (fun i => (phiBCF n i x) ^ k i) := by
  -- No Finset induction needed: BoundedContinuousFunction.prod_apply
  -- (Basic.lean:572) + pow_apply (Basic.lean:533) do it directly.
  funext x
  rw [BoundedContinuousFunction.prod_apply]
  apply Finset.prod_congr rfl
  intro i _
  exact BoundedContinuousFunction.pow_apply (k i) (phiBCF n i) x

theorem coe_bcf_add (a b : E n →ᵇ ℂ) :
    ((a + b : E n →ᵇ ℂ) : E n → ℂ) =
      fun x => (a : E n → ℂ) x + (b : E n → ℂ) x := by
  funext x
  exact BoundedContinuousFunction.add_apply a b x

theorem coe_bcf_smul (z : ℂ) (g : E n →ᵇ ℂ) :
    ((z • g : E n →ᵇ ℂ) : E n → ℂ) = fun x => z * (g : E n → ℂ) x := by
  funext x
  rw [BoundedContinuousFunction.smul_apply]
  rfl

theorem coe_bcf_sum {α : Type*} (s : Finset α) (g : α → E n →ᵇ ℂ) :
    ((s.sum g : E n →ᵇ ℂ) : E n → ℂ) =
      fun x => s.sum (fun a => (g a : E n → ℂ) x) := by
  -- No Finset induction needed: BoundedContinuousFunction.sum_apply
  -- (to_additive twin of prod_apply, Basic.lean:572) does it directly.
  classical
  funext x
  exact BoundedContinuousFunction.sum_apply s g x

def expMonomialBCF (k : Fin n → ℕ) : E n →ᵇ ℂ :=
  (Finset.univ : Finset (Fin n)).prod (fun i => (phiBCF n i) ^ k i)

def ordinaryExpMonomial (k : Fin n → ℕ) : E n → ℂ :=
  fun x => ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i

theorem coe_expMonomial_eq (k : Fin n → ℕ) :
    (expMonomialBCF n k : E n → ℂ) = ordinaryExpMonomial n k := by
  classical
  unfold expMonomialBCF ordinaryExpMonomial
  rw [coe_bcf_prod (n := n) (k := k) (s := Finset.univ)]
  congr 1
  funext x
  apply Finset.prod_congr rfl
  intro i _
  rw [phiBCF_coe]

def bcfLinearCombination {α : Type*} (s : Finset α) (c : α → ℂ)
    (k : α → Fin n → ℕ) : E n →ᵇ ℂ :=
  s.sum (fun a => c a • expMonomialBCF n (k a))

def ordinaryLinearCombination {α : Type*} (s : Finset α) (c : α → ℂ)
    (k : α → Fin n → ℕ) : E n → ℂ :=
  fun x => s.sum (fun a => c a * ordinaryExpMonomial n (k a) x)

theorem coe_bcf_linear_combination {α : Type*} (s : Finset α) (c : α → ℂ)
    (k : α → Fin n → ℕ) :
    (bcfLinearCombination n s c k : E n → ℂ) =
      ordinaryLinearCombination n s c k := by
  classical
  unfold bcfLinearCombination ordinaryLinearCombination
  rw [coe_bcf_sum]
  funext x
  apply Finset.sum_congr rfl
  intro a _
  rw [coe_bcf_smul, coe_expMonomial_eq]

theorem integral_coe_expMonomial_eq (k : Fin n → ℕ) :
    ∫ x, (expMonomialBCF n k : E n → ℂ) x ∂P =
      ∫ x, ordinaryExpMonomial n k x ∂P := by
  apply MeasureTheory.integral_congr_ae
  filter_upwards with x
  exact congrFun (coe_expMonomial_eq n k) x

theorem integral_coe_expMonomial_eq_Q (k : Fin n → ℕ) :
    ∫ x, (expMonomialBCF n k : E n → ℂ) x ∂Q =
      ∫ x, ordinaryExpMonomial n k x ∂Q := by
  apply MeasureTheory.integral_congr_ae
  filter_upwards with x
  exact congrFun (coe_expMonomial_eq n k) x

end TwinPrimeLaplace

end
