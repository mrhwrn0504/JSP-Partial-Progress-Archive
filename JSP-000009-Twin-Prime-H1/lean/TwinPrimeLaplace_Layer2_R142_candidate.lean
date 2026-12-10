/-
  TwinPrimeLaplace_Layer2_R142.lean — Layer-3 and Layer-4 pushforward interfaces.
  Preserves the complete R133 base and appends abstract pushforward and
  probability-preservation lemmas. Phi is not instantiated to PrimeGaps186.
  No PrimeGaps186 import, no Theorem B claim, and no twin-prime claim.
  Source basis: the actual round-129 Layer-1 file, preserved verbatim below.
  Mathlib API target: bbcd1968ee6950abe88b85dba6995da346c4b2a8.
  Repository review scope: public prime-gaps-lean commit 61340d0b.
  Layer-1 was locally compiled by Jett in round 129: exit code 0, 0 errors.
  This file carries forward Layer-1 and the Layer-2 P0–P3 development.
  Jett's R131 local compile reported exactly four errors; this round makes
  only the four corresponding repairs (kernel norm rewrite, BCF coercion
  closure, mapped-function image membership, and explicit universe level).
  Layer-1 was locally compiled in R129: exit code 0, 0 errors. Theorem B is
  still not claimed. R133 was locally compiled by Jett: exit code 0, 0 errors.
  R138 Layer-3 compiled in R139; R142 adds Layer-4 instance/direct-map repairs, pending Jett.
  Round-122 reconstruction: expMonomial_pointwise and
  expMonomial_integral_eq were newly written from the supplied round 75/76
  proof route and the recoverable round 79 candidate outline. They are NOT
  claimed to be historical round 79 or round 119 source text.
  Conditional interface in Layer-1: K(t,x) = exp(-sum_i t_i*x_i), with
  t : Fin n -> NNReal and x : Fin n -> NNReal. The original project
  Laplace definition has not been confirmed.
  No byte-for-byte identity between prime-gaps-lean vendor files and public
  commit 61340d0b is asserted.
-/
import Mathlib

open MeasureTheory
open scoped NNReal BoundedContinuousFunction

noncomputable section

namespace TwinPrimeLaplace

universe u

variable (n : ℕ)

abbrev E (n : ℕ) := Fin n → ℝ≥0

variable (P Q : Measure (E n))
variable [IsFiniteMeasure P] [IsFiniteMeasure Q]

def phiBCF (i : Fin n) : E n →ᵇ ℂ := by
  let f : ContinuousMap (E n) ℂ :=
    ⟨fun x => Complex.exp (-(x i : ℝ) : ℂ), by fun_prop⟩
  have hnorm (x : E n) : ‖Complex.exp (-(x i : ℝ) : ℂ)‖ ≤ 1 := by
    rw [Complex.norm_exp]
    simpa using (Real.exp_le_one_iff).2
      (show -(x i : ℝ) ≤ 0 by positivity)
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

/--
New Round-122 reconstruction (not recovered historical source text).
Pointwise exponential-monomial identity for the conditional standard Laplace
kernel. The finite-product step uses induction with `Complex.exp_add`; the
natural-power step uses induction on the exponent. Elaboration remains to be
checked by the local compiler.
-/
theorem expMonomial_pointwise (k : Fin n → ℕ) (x : E n) :
    Complex.exp (-(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ))) =
      ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i := by
  classical
  have harg :
      -(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ)) =
        ∑ i : Fin n, (k i : ℂ) * (-(x i : ℝ) : ℂ) := by
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i hi
    push_cast
    ring
  have hexp (s : Finset (Fin n)) :
      Complex.exp (∑ i ∈ s, (k i : ℂ) * (-(x i : ℝ) : ℂ)) =
        ∏ i ∈ s, Complex.exp ((k i : ℂ) * (-(x i : ℝ) : ℂ)) := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert a s ha ih =>
        simp only [Finset.sum_insert ha, Finset.prod_insert ha,
          Complex.exp_add, ih]
  have hpow (m : ℕ) (z : ℂ) :
      Complex.exp ((m : ℂ) * z) = Complex.exp z ^ m := by
    induction m with
    | zero => simp
    | succ m ih =>
        simp only [Nat.cast_succ, add_mul, Complex.exp_add, ih,
          one_mul, pow_succ]
  calc
    Complex.exp (-(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ)))
        = Complex.exp (∑ i : Fin n, (k i : ℂ) * (-(x i : ℝ) : ℂ)) := by
            rw [harg]
    _ = ∏ i : Fin n, Complex.exp ((k i : ℂ) * (-(x i : ℝ) : ℂ)) := by
          simpa using hexp (Finset.univ : Finset (Fin n))
    _ = ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i := by
          apply Finset.prod_congr rfl
          intro i hi
          exact hpow (k i) (-(x i : ℝ) : ℂ)

/--
New Round-122 reconstruction (not recovered historical source text).
The hypothesis is equality of the standard multivariate Laplace transforms
for every nonnegative parameter vector. It implies equality of all
integer-exponent exponential-monomial integrals.
-/
theorem expMonomial_integral_eq
    (hLaplace : ∀ t : Fin n → ℝ≥0,
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂P =
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂Q)
    (k : Fin n → ℕ) :
    ∫ x, ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i ∂P =
      ∫ x, ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i ∂Q := by
  classical
  have hLap := hLaplace (fun i => (k i : ℝ≥0))
  have hLap' := hLap
  push_cast at hLap'
  have hP :
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ))) ∂P =
      ∫ x, ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i ∂P := by
    apply MeasureTheory.integral_congr_ae
    filter_upwards with x
    exact expMonomial_pointwise n k x
  have hQ :
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ))) ∂Q =
      ∫ x, ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i ∂Q := by
    apply MeasureTheory.integral_congr_ae
    filter_upwards with x
    exact expMonomial_pointwise n k x
  calc
    ∫ x, ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i ∂P =
        ∫ x, Complex.exp
          (-(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ))) ∂P := hP.symm
    _ = ∫ x, Complex.exp
          (-(∑ i : Fin n, ((k i : ℝ) * (x i : ℝ) : ℂ))) ∂Q := hLap'
    _ = ∫ x, ∏ i : Fin n, Complex.exp (-(x i : ℝ) : ℂ) ^ k i ∂Q := hQ

theorem coe_expMonomial_eq (k : Fin n → ℕ) :
    (expMonomialBCF n k : E n → ℂ) = ordinaryExpMonomial n k := by
  classical
  unfold expMonomialBCF ordinaryExpMonomial
  rw [coe_bcf_prod (n := n) (k := k) (s := Finset.univ)]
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

variable {n : ℕ}

/-- The carrier of finite monomial ℂ-linear combinations. The witness index
    type is universe-polymorphic. Each closure theorem uses one common universe
    for its input witnesses, so products and sums remain in that universe. -/
def SCarrier (n : ℕ) : Set (E n →ᵇ ℂ) :=
  {f | ∃ (α : Type u) (_ : Fintype α) (s : Finset α) (c : α → ℂ)
      (k : α → Fin n → ℕ),
    f = ∑ a ∈ s, c a • expMonomialBCF n (k a)}

/-- Monomial multiplication: Mₖ * M_ℓ = M_{k+ℓ} (candidate proof). -/
theorem expMonomialBCF_mul (n : ℕ) (k l : Fin n → ℕ) :
    expMonomialBCF n k * expMonomialBCF n l = expMonomialBCF n (k + l) := by
  classical
  ext x
  simp [expMonomialBCF, Finset.prod_mul_distrib, pow_add]

/-- Multiplicative closure of SCarrier.{u} (candidate proof). -/
theorem S_mul_mem (n : ℕ) {f g : E n →ᵇ ℂ} (hf : f ∈ SCarrier.{u} n) (hg : g ∈ SCarrier.{u} n) :
    f * g ∈ SCarrier.{u} n := by
  classical
  rcases hf with ⟨α, instα, s, c, k, hf⟩
  rcases hg with ⟨β, instβ, t, d, l, hg⟩
  letI : Fintype α := instα
  letI : Fintype β := instβ
  letI : Fintype (α × β) := inferInstance
  let F : α × β → E n →ᵇ ℂ := fun p =>
    (c p.1 * d p.2) • expMonomialBCF n (k p.1 + l p.2)
  rw [hf, hg]
  refine ⟨α × β, inferInstance, s.product t,
    (fun p => c p.1 * d p.2), (fun p => k p.1 + l p.2), ?_⟩
  calc
    (∑ a ∈ s, c a • expMonomialBCF n (k a)) *
        (∑ b ∈ t, d b • expMonomialBCF n (l b))
      = ∑ a ∈ s, ∑ b ∈ t,
          (c a • expMonomialBCF n (k a)) * (d b • expMonomialBCF n (l b)) := by
            rw [Finset.sum_mul]
            apply Finset.sum_congr rfl
            intro a ha
            rw [Finset.mul_sum]
    _ = ∑ a ∈ s, ∑ b ∈ t,
          ((c a * d b) • expMonomialBCF n (k a + l b)) := by
            apply Finset.sum_congr rfl
            intro a ha
            apply Finset.sum_congr rfl
            intro b hb
            calc
              (c a • expMonomialBCF n (k a)) *
                  (d b • expMonomialBCF n (l b))
                = (c a * d b) •
                    (expMonomialBCF n (k a) * expMonomialBCF n (l b)) := by
                      ext x
                      simp [BoundedContinuousFunction.smul_apply,
                        BoundedContinuousFunction.mul_apply,
                        mul_assoc, mul_left_comm, mul_comm]
              _ = (c a * d b) • expMonomialBCF n (k a + l b) := by
                    rw [expMonomialBCF_mul]
    _ = ∑ p ∈ s.product t, F p := by
            change (∑ a ∈ s, ∑ b ∈ t, F (a, b)) =
              ∑ p ∈ s.product t, F p
            exact Eq.symm (Finset.sum_product s t F)

/-- Additive closure of SCarrier.{u}, using a disjoint Sum-indexed union. -/
theorem S_add_mem (n : ℕ) {f g : E n →ᵇ ℂ} (hf : f ∈ SCarrier.{u} n)
    (hg : g ∈ SCarrier.{u} n) : f + g ∈ SCarrier.{u} n := by
  classical
  rcases hf with ⟨α, hα, s, c, k, hf⟩
  rcases hg with ⟨β, hβ, t, d, l, hg⟩
  letI : Fintype α := hα
  letI : Fintype β := hβ
  let γ := α ⊕ β
  let eL : α ↪ γ := ⟨Sum.inl, Sum.inl_injective⟩
  let eR : β ↪ γ := ⟨Sum.inr, Sum.inr_injective⟩
  let C : γ → ℂ := fun p => match p with
    | Sum.inl a => c a
    | Sum.inr b => d b
  let K : γ → Fin n → ℕ := fun p => match p with
    | Sum.inl a => k a
    | Sum.inr b => l b
  let u : Finset γ := s.map eL ∪ t.map eR
  have hdisj : Disjoint (s.map eL) (t.map eR) := by
    refine Finset.disjoint_left.mpr ?_
    intro z hzL hzR
    rcases Finset.mem_map.mp hzL with ⟨a, ha, hza⟩
    rcases Finset.mem_map.mp hzR with ⟨b, hb, hzb⟩
    have hEq : eL a = eR b := hza.trans hzb.symm
    have hEq' : Sum.inl a = Sum.inr b := by simpa [eL, eR] using hEq
    cases hEq'
  have hleft :
      (∑ z ∈ s.map eL, C z • expMonomialBCF n (K z)) =
        ∑ a ∈ s, c a • expMonomialBCF n (k a) := by
    rw [Finset.sum_map]
    simp [C, K, eL]
  have hright :
      (∑ z ∈ t.map eR, C z • expMonomialBCF n (K z)) =
        ∑ b ∈ t, d b • expMonomialBCF n (l b) := by
    rw [Finset.sum_map]
    simp [C, K, eR]
  have hcombine :
      (∑ z ∈ u, C z • expMonomialBCF n (K z)) =
        (∑ a ∈ s, c a • expMonomialBCF n (k a)) +
        (∑ b ∈ t, d b • expMonomialBCF n (l b)) := by
    calc
      (∑ z ∈ u, C z • expMonomialBCF n (K z)) =
          (∑ z ∈ s.map eL, C z • expMonomialBCF n (K z)) +
          (∑ z ∈ t.map eR, C z • expMonomialBCF n (K z)) := by
            dsimp [u]
            exact Finset.sum_union hdisj
      _ = _ := by rw [hleft, hright]
  refine ⟨γ, inferInstance, u, C, K, ?_⟩
  rw [hf, hg]
  exact hcombine.symm

/-- The algebra map lands in SCarrier.{u}, represented by one PUnit-indexed term.
    The final singleton-sum simplification remains to be compile-checked. -/
theorem S_algebraMap_mem (n : ℕ) (z : ℂ) : algebraMap ℂ (E n →ᵇ ℂ) z ∈ SCarrier.{u} n := by
  classical
  let k₀ : Fin n → ℕ := fun _ => 0
  let M₀ := expMonomialBCF n k₀
  have hM₀ : M₀ = 1 := by
    apply BoundedContinuousFunction.ext
    intro x
    simp [M₀, k₀, expMonomialBCF]
  have hconst : algebraMap ℂ (E n →ᵇ ℂ) z = z • M₀ := by
    apply BoundedContinuousFunction.ext
    intro x
    rw [BoundedContinuousFunction.smul_apply, hM₀]
    simp
  let α : Type u := PUnit
  let s : Finset α := {PUnit.unit}
  let c : α → ℂ := fun _ => z
  let k : α → Fin n → ℕ := fun _ => k₀
  refine ⟨α, inferInstance, s, c, k, ?_⟩
  rw [hconst]
  simp [s, c, k, M₀, hM₀]

/-- Generator star invariance, reducing the real exponential before conjugation. -/
theorem phiBCF_star (n : ℕ) (i : Fin n) : star (phiBCF n i) = phiBCF n i := by
  apply BoundedContinuousFunction.ext
  intro x
  change star (Complex.exp (-(x i : ℝ) : ℂ)) =
    Complex.exp (-(x i : ℝ) : ℂ)
  have hExp : Complex.exp (-(x i : ℝ) : ℂ) =
      (Real.exp (-(x i : ℝ)) : ℂ) := by
    rw [← Complex.ofReal_neg]
    exact (Complex.ofReal_exp (-(x i : ℝ))).symm
  calc
    star (Complex.exp (-(x i : ℝ) : ℂ))
        = star (Real.exp (-(x i : ℝ)) : ℂ) := congrArg star hExp
    _ = (Real.exp (-(x i : ℝ)) : ℂ) := by
      change (starRingEnd ℂ) (Real.exp (-(x i : ℝ)) : ℂ) =
        (Real.exp (-(x i : ℝ)) : ℂ)
      exact Complex.conj_ofReal _
    _ = Complex.exp (-(x i : ℝ) : ℂ) := hExp.symm

/-- Monomial star invariance, using the verified star big-operator lemmas. -/
theorem expMonomialBCF_star (n : ℕ) (k : Fin n → ℕ) :
    star (expMonomialBCF n k) = expMonomialBCF n k := by
  unfold expMonomialBCF
  rw [star_prod]
  apply Finset.prod_congr rfl
  intro i hi
  rw [star_pow, phiBCF_star]

/-- Star closure of SCarrier.{u} by conjugating coefficients and using monomial
    star invariance. The map/star simplification chain remains uncompiled. -/
theorem S_star_mem (n : ℕ) {f : E n →ᵇ ℂ} (hf : f ∈ SCarrier.{u} n) :
    star f ∈ SCarrier.{u} n := by
  classical
  rcases hf with ⟨α, hα, s, c, k, hf⟩
  letI : Fintype α := hα
  rw [hf]
  refine ⟨α, inferInstance, s, (fun a => star (c a)), k, ?_⟩
  rw [star_sum]
  apply Finset.sum_congr rfl
  intro a ha
  rw [star_smul, expMonomialBCF_star]

/-- BCF star pointwise equation, rewritten with the verified API (R109).
    BoundedContinuousFunction.star_apply, Star.lean:67, proved by rfl. -/
theorem BCF_star_apply (n : ℕ) (f : E n →ᵇ ℂ) (x : E n) :
    (star f) x = star (f x) := by
  exact BoundedContinuousFunction.star_apply f x

/-- Generator membership in SCarrier.{u} (candidate proof, R109–R110).
    k := Pi.single i 1; hk : expMonomialBCF n k = phiBCF n i, proved
    branch by branch with the verified Finset.prod_eq_single signature
    (Basic.lean:355–356: h₀ ∀ b ∈ s, b ≠ a → f b = 1; h₁ a ∉ s → f a = 1). -/
theorem phiBCF_mem_SCarrier (n : ℕ) (i : Fin n) : phiBCF n i ∈ SCarrier.{u} n := by
  classical
  let k : Fin n → ℕ := Pi.single i 1
  have hk_same : k i = 1 := by simp [k, Pi.single_eq_same]
  have hk_ne : ∀ j : Fin n, j ≠ i → k j = 0 := by
    intro j hji
    simp [k, Pi.single_eq_of_ne hji]
  have hmain : (phiBCF n i) ^ k i = phiBCF n i := by rw [hk_same, pow_one]
  have hzero : ∀ j ∈ Finset.univ, j ≠ i → (phiBCF n j) ^ k j = 1 := by
    intro j _ hji
    rw [hk_ne j hji, pow_zero]
  have hnot : i ∉ Finset.univ → (phiBCF n i) ^ k i = 1 := by
    intro hi
    exact (hi (Finset.mem_univ i)).elim
  have hk : expMonomialBCF n k = phiBCF n i := by
    change (∏ j : Fin n, (phiBCF n j) ^ k j) = phiBCF n i
    rw [Finset.prod_eq_single i hzero hnot]
    exact hmain
  let α : Type u := PUnit
  refine ⟨α, inferInstance, {PUnit.unit}, (fun _ => (1 : ℂ)), (fun _ => k), ?_⟩
  simp only [Finset.sum_singleton]
  simpa [hk]

/-- The StarSubalgebra of finite monomial linear combinations. -/
def S (n : ℕ) : StarSubalgebra ℂ (E n →ᵇ ℂ) where
  carrier := SCarrier.{u} n
  mul_mem' := S_mul_mem.{u} n
  add_mem' := S_add_mem.{u} n
  algebraMap_mem' := S_algebraMap_mem.{u} n
  star_mem' := S_star_mem.{u} n

/-- Extract the finite linear-combination representation from membership in S. -/
theorem S_representation (n : ℕ) {f : E n →ᵇ ℂ} (hf : f ∈ S.{u} n) :
    ∃ (α : Type u) (_ : Fintype α) (s : Finset α) (c : α → ℂ)
      (k : α → Fin n → ℕ),
      f = ∑ a ∈ s, c a • expMonomialBCF n (k a) := by
  change f ∈ SCarrier.{u} n at hf
  rcases hf with ⟨α, hα, s, c, k, hrepr⟩
  exact ⟨α, hα, s, c, k, hrepr⟩

theorem adjoin_subset_S (n : ℕ) :
    StarAlgebra.adjoin ℂ (Set.range (phiBCF n)) ≤ S.{u} n := by
  intro f hf
  exact StarAlgebra.adjoin_induction
    (R := ℂ)
    (s := Set.range (phiBCF n))
    (p := fun x _ => x ∈ S.{u} n)
    (mem := by
      intro x hx
      rcases hx with ⟨i, rfl⟩
      change phiBCF n i ∈ SCarrier.{u} n
      exact phiBCF_mem_SCarrier.{u} n i)
    (algebraMap := by
      intro z
      change algebraMap ℂ (E n →ᵇ ℂ) z ∈ SCarrier.{u} n
      exact S_algebraMap_mem.{u} n z)
    (add := by
      intro x y hx hy hfx hfy
      change x + y ∈ SCarrier.{u} n
      exact S_add_mem.{u} n hfx hfy)
    (mul := by
      intro x y hx hy hfx hfy
      change x * y ∈ SCarrier.{u} n
      exact S_mul_mem.{u} n hfx hfy)
    (star := by
      intro x hx hfx
      change star x ∈ SCarrier.{u} n
      exact S_star_mem.{u} n hfx)
    hf

/-- Monomial membership in the StarAlgebra.adjoin.
    Uses StarAlgebra.subset_adjoin, pow_mem, and prod_mem. -/
theorem expMonomialBCF_mem_adjoin (n : ℕ) (k : Fin n → ℕ) :
    expMonomialBCF n k ∈ StarAlgebra.adjoin ℂ (Set.range (phiBCF n)) := by
  classical
  change expMonomialBCF n k ∈
    (StarAlgebra.adjoin ℂ (Set.range (phiBCF n))).toSubalgebra
  unfold expMonomialBCF
  apply Subalgebra.prod_mem
  intro i hi
  have hgen : phiBCF n i ∈
      (StarAlgebra.adjoin ℂ (Set.range (phiBCF n))).toSubalgebra := by
    change phiBCF n i ∈ StarAlgebra.adjoin ℂ (Set.range (phiBCF n))
    exact StarAlgebra.subset_adjoin ℂ
      (Set.range (phiBCF n)) ⟨i, rfl⟩
  exact Subalgebra.pow_mem
    (StarAlgebra.adjoin ℂ (Set.range (phiBCF n))).toSubalgebra hgen (k i)

/-- The other direction of the two-way inclusion.
    Uses Subalgebra.sum_mem and Subalgebra.smul_mem after toSubalgebra. -/
theorem S_subset_adjoin (n : ℕ) :
    S.{u} n ≤ StarAlgebra.adjoin ℂ (Set.range (phiBCF n)) := by
  intro f hf
  change f ∈ SCarrier.{u} n at hf
  rcases hf with ⟨α, hα, s, c, k, rfl⟩
  letI : Fintype α := hα
  let A : Subalgebra ℂ (E n →ᵇ ℂ) :=
    (StarAlgebra.adjoin ℂ (Set.range (phiBCF n))).toSubalgebra
  change (∑ a ∈ s, c a • expMonomialBCF n (k a)) ∈ A
  apply Subalgebra.sum_mem
  intro a ha
  apply Subalgebra.smul_mem
  exact expMonomialBCF_mem_adjoin n (k a)


/-- Every bounded continuous complex-valued function is Bochner integrable
    against a finite measure. The three API ingredients were checked in the
    target source: `Integrable.of_bound`, `Continuous.aestronglyMeasurable`,
    and `BoundedContinuousFunction.norm_coe_le_norm`. -/
theorem integrable_bcf (n : ℕ) (μ : Measure (E n)) [IsFiniteMeasure μ]
    (g : E n →ᵇ ℂ) : Integrable (g : E n → ℂ) μ := by
  apply Integrable.of_bound g.continuous.aestronglyMeasurable ‖g‖
  filter_upwards with x
  exact BoundedContinuousFunction.norm_coe_le_norm g x

/-- Candidate finite-linear-combination extension. Integrability is now
    derived from finite measure and bounded continuity, not assumed separately.
    The finite-sum integral rewrite signatures still require compilation. -/
theorem expSubalgebra_integral_eq
    (n : ℕ) (P Q : Measure (E n))
    (hPfinite : IsFiniteMeasure P) (hQfinite : IsFiniteMeasure Q)
    (hLaplace : ∀ t : Fin n → ℝ≥0,
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂P =
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂Q) :
    ∀ f : E n →ᵇ ℂ, f ∈ S.{u} n →
      ∫ x, (f : E n → ℂ) x ∂P = ∫ x, (f : E n → ℂ) x ∂Q := by
  classical
  letI : IsFiniteMeasure P := hPfinite
  letI : IsFiniteMeasure Q := hQfinite
  have hmono : ∀ k : Fin n → ℕ,
      ∫ x, (expMonomialBCF n k : E n → ℂ) x ∂P =
        ∫ x, (expMonomialBCF n k : E n → ℂ) x ∂Q := by
    intro k
    rw [integral_coe_expMonomial_eq n P k,
        integral_coe_expMonomial_eq_Q n Q k]
    exact expMonomial_integral_eq n P Q hLaplace k
  have hPint (g : E n →ᵇ ℂ) : Integrable (g : E n → ℂ) P :=
    integrable_bcf n P g
  have hQint (g : E n →ᵇ ℂ) : Integrable (g : E n → ℂ) Q :=
    integrable_bcf n Q g
  intro f hf
  rcases S_representation.{u} n hf with ⟨α, hα, s, c, k, rfl⟩
  letI : Fintype α := hα
  have hPterms : ∀ a : α, a ∈ s →
      Integrable (fun x => c a * (expMonomialBCF n (k a) : E n → ℂ) x) P := by
    intro a ha
    simpa [BoundedContinuousFunction.smul_apply, smul_eq_mul] using
      hPint (c a • expMonomialBCF n (k a))
  have hQterms : ∀ a : α, a ∈ s →
      Integrable (fun x => c a * (expMonomialBCF n (k a) : E n → ℂ) x) Q := by
    intro a ha
    simpa [BoundedContinuousFunction.smul_apply, smul_eq_mul] using
      hQint (c a • expMonomialBCF n (k a))
  have hPsum :
      ∫ x, (∑ a ∈ s, c a • expMonomialBCF n (k a) : E n →ᵇ ℂ) x ∂P =
        ∑ a ∈ s, c a * ∫ x, (expMonomialBCF n (k a) : E n → ℂ) x ∂P := by
    change ∫ x,
      (((s.sum (fun a => c a • expMonomialBCF n (k a)) : E n →ᵇ ℂ) : E n → ℂ) x) ∂P = _
    rw [coe_bcf_sum]
    simp_rw [BoundedContinuousFunction.smul_apply]
    rw [MeasureTheory.integral_finsetSum s]
    · apply Finset.sum_congr rfl
      intro a ha
      rw [MeasureTheory.integral_smul]
      simp [smul_eq_mul]
    · intro a ha
      simpa [smul_eq_mul] using hPterms a ha
  have hQsum :
      ∫ x, (∑ a ∈ s, c a • expMonomialBCF n (k a) : E n →ᵇ ℂ) x ∂Q =
        ∑ a ∈ s, c a * ∫ x, (expMonomialBCF n (k a) : E n → ℂ) x ∂Q := by
    change ∫ x,
      (((s.sum (fun a => c a • expMonomialBCF n (k a)) : E n →ᵇ ℂ) : E n → ℂ) x) ∂Q = _
    rw [coe_bcf_sum]
    simp_rw [BoundedContinuousFunction.smul_apply]
    rw [MeasureTheory.integral_finsetSum s]
    · apply Finset.sum_congr rfl
      intro a ha
      rw [MeasureTheory.integral_smul]
      simp [smul_eq_mul]
    · intro a ha
      simpa [smul_eq_mul] using hQterms a ha
  rw [hPsum, hQsum]
  apply Finset.sum_congr rfl
  intro a ha
  rw [hmono (k a)]

/-
  Final uniqueness-call target (not yet a checked theorem application):
  The generated star subalgebra is StarAlgebra.adjoin ℂ (Set.range (phiBCF n));
  its generators are star-invariant, and S is a StarSubalgebra.
  Required separation hypothesis: A.SeparatesPoints.
  The exact explicit binder/argument order of
  MeasureTheory.ext_of_forall_mem_subalgebra_integral_eq_of_polish, and the
  PolishSpace/BorelSpace instances on E n, must be checked with #check/#print
  and #synth in the repaired local checkout. No synthesis result is claimed.
-/
/-! ================================================================
  Layer-2, Round 131: formal Laplace kernel and finite-measure uniqueness.
  Layer-1 above is retained verbatim. Theorem B is not asserted here.
================================================================ -/

/-- The standard multivariate Laplace kernel on `E n`. -/
def laplaceKernel (n : ℕ) (t x : E n) : ℂ :=
  Complex.exp (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ)))

/-- Continuity of the Laplace kernel in its space variable. -/
theorem laplaceKernel_continuous (n : ℕ) (t : E n) :
    Continuous (fun x => laplaceKernel n t x) := by
  unfold laplaceKernel
  fun_prop

/-- The real sum underlying the complex exponent is nonnegative. -/
theorem laplaceKernel_real_sum_nonneg (n : ℕ) (t x : E n) :
    0 ≤ ∑ i : Fin n, ((t i : ℝ) * (x i : ℝ)) := by
  apply Finset.sum_nonneg
  intro i hi
  exact mul_nonneg (NNReal.coe_nonneg (t i)) (NNReal.coe_nonneg (x i))

/-- The complex finite sum is the cast of the corresponding real sum. -/
theorem laplaceKernel_sum_cast (n : ℕ) (t x : E n) :
    (∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ)) =
      ((∑ i : Fin n, ((t i : ℝ) * (x i : ℝ))) : ℂ) := by
  simp

/-- The norm of the complex kernel is the real exponential of its real
nonpositive exponent. -/
theorem laplaceKernel_norm_eq_exp (n : ℕ) (t : E n) (x : E n) :
    ‖laplaceKernel n t x‖ =
      Real.exp (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ))) : ℝ) := by
  rw [laplaceKernel, Complex.norm_exp, laplaceKernel_sum_cast]
  simp

/-- The standard Laplace kernel has norm at most one. -/
theorem laplaceKernel_norm_le_one (n : ℕ) (t : E n) (x : E n) :
    ‖laplaceKernel n t x‖ ≤ 1 := by
  rw [laplaceKernel_norm_eq_exp]
  apply (Real.exp_le_one_iff).2
  exact neg_nonpos.mpr (laplaceKernel_real_sum_nonneg n t x)

/-- The kernel, as a bounded continuous function. The constant `2` is a uniform pairwise-distance bound obtained
from the pointwise norm bound `1`. -/
noncomputable def laplaceKernelBCF (n : ℕ) (t : E n) : E n →ᵇ ℂ := by
  let f : ContinuousMap (E n) ℂ :=
    ⟨fun x => laplaceKernel n t x, laplaceKernel_continuous n t⟩
  refine BoundedContinuousFunction.mkOfBound f 2 ?_
  intro x y
  calc
    dist (f x) (f y) ≤ ‖f x‖ + ‖f y‖ := dist_le_norm_add_norm _ _
    _ ≤ 1 + 1 := by
      apply add_le_add
      · simpa [f] using laplaceKernel_norm_le_one n t x
      · simpa [f] using laplaceKernel_norm_le_one n t y
    _ = 2 := by norm_num

/-- Coercing the bounded-continuous kernel to a function recovers the kernel. -/
theorem laplaceKernelBCF_coe (n : ℕ) (t : E n) :
    (laplaceKernelBCF n t : E n → ℂ) =
      fun x => laplaceKernel n t x := by
  unfold laplaceKernelBCF
  rw [BoundedContinuousFunction.mkOfBound_coe]
  rfl

/-- The BCF version of the Laplace kernel is integrable for every finite measure. -/
theorem laplaceKernelBCF_integrable (n : ℕ) (μ : Measure (E n))
    [IsFiniteMeasure μ] (t : E n) :
    Integrable (laplaceKernelBCF n t : E n → ℂ) μ :=
  integrable_bcf n μ (laplaceKernelBCF n t)

/-- The pointwise Laplace kernel is integrable, by transport across the
coercion equality with its bounded-continuous-function representation. -/
theorem laplaceKernel_integrable (n : ℕ) (μ : Measure (E n))
    [IsFiniteMeasure μ] (t : E n) :
    Integrable (fun x => laplaceKernel n t x) μ := by
  simpa only [laplaceKernelBCF_coe] using laplaceKernelBCF_integrable n μ t

/-- The complex-valued Laplace transform of a finite measure on `E n`. -/
def laplaceTransform (n : ℕ) (μ : Measure (E n))
    [IsFiniteMeasure μ] (t : E n) : ℂ :=
  ∫ x, laplaceKernel n t x ∂μ

/-- The transform can equivalently be integrated using its BCF kernel. -/
theorem laplaceTransform_eq_integral_BCF
    (n : ℕ) (μ : Measure (E n)) [IsFiniteMeasure μ] (t : E n) :
    laplaceTransform n μ t =
      ∫ x, (laplaceKernelBCF n t : E n → ℂ) x ∂μ := by
  unfold laplaceTransform
  apply MeasureTheory.integral_congr_ae
  filter_upwards with x
  exact (congrFun (laplaceKernelBCF_coe n t) x).symm

/-- The BCF integral equals the original pointwise Laplace-kernel integral. -/
theorem laplaceKernelBCF_integral_eq_kernel
    (n : ℕ) (μ : Measure (E n)) [IsFiniteMeasure μ] (t : E n) :
    (∫ x, (laplaceKernelBCF n t : E n → ℂ) x ∂μ) =
      ∫ x, laplaceKernel n t x ∂μ := by
  apply MeasureTheory.integral_congr_ae
  filter_upwards with x
  exact congrFun (laplaceKernelBCF_coe n t) x

/-- The transform is exactly the integral of the R129 kernel expression. -/
theorem laplaceTransform_eq_R129_integrand
    (n : ℕ) (μ : Measure (E n)) [IsFiniteMeasure μ] (t : E n) :
    laplaceTransform n μ t =
      ∫ x, Complex.exp
        (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂μ := by
  calc
    laplaceTransform n μ t =
        ∫ x, (laplaceKernelBCF n t : E n → ℂ) x ∂μ :=
      laplaceTransform_eq_integral_BCF n μ t
    _ = ∫ x, laplaceKernel n t x ∂μ :=
      laplaceKernelBCF_integral_eq_kernel n μ t
    _ = ∫ x, Complex.exp
        (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂μ := rfl

/-- Equality of the formal transform is equivalent to the exact R129
Laplace-hypothesis interface. -/
theorem laplaceTransform_eq_R129
    (n : ℕ) (P Q : Measure (E n))
    [IsFiniteMeasure P] [IsFiniteMeasure Q] :
    (∀ t : E n, laplaceTransform n P t = laplaceTransform n Q t) ↔
      (∀ t : Fin n → ℝ≥0,
        ∫ x, Complex.exp
          (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂P =
        ∫ x, Complex.exp
          (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂Q) := by
  constructor
  · intro h t
    calc
      ∫ x, Complex.exp
          (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂P =
          laplaceTransform n P t :=
        (laplaceTransform_eq_R129_integrand n P t).symm
      _ = laplaceTransform n Q t := h t
      _ = ∫ x, Complex.exp
          (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂Q :=
        laplaceTransform_eq_R129_integrand n Q t
  · intro h t
    calc
      laplaceTransform n P t =
          ∫ x, Complex.exp
            (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂P :=
        laplaceTransform_eq_R129_integrand n P t
      _ = ∫ x, Complex.exp
            (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂Q := h t
      _ = laplaceTransform n Q t :=
        (laplaceTransform_eq_R129_integrand n Q t).symm

/-- The coordinate generators separate points after mapping the Layer-1
star subalgebra into ordinary continuous functions. -/
theorem S_separatesPoints (n : ℕ) :
    (StarSubalgebra.map
      (BoundedContinuousFunction.toContinuousMapStarₐ ℂ)
      (S.{u} n)).SeparatesPoints := by
  classical
  intro x y hxy
  have hcoord : ∃ i : Fin n, x i ≠ y i := by
    by_contra h
    push_neg at h
    apply hxy
    funext i
    exact h i
  obtain ⟨i, hi⟩ := hcoord
  let F : (E n →ᵇ ℂ) →⋆ₐ[ℂ] C(E n, ℂ) :=
    BoundedContinuousFunction.toContinuousMapStarₐ ℂ
  let g : E n →ᵇ ℂ := phiBCF n i
  have hg : g ∈ S.{u} n := by
    change g ∈ SCarrier.{u} n
    exact phiBCF_mem_SCarrier.{u} n i
  have hmap : F g ∈ (S.{u} n).map F := by
    rw [StarSubalgebra.mem_map]
    exact ⟨g, hg, rfl⟩
  have hmapFun : (F g : E n → ℂ) ∈
      (fun f : C(E n, ℂ) => (f : E n → ℂ)) ''
        ↑((S.{u} n).map F).toSubalgebra := by
    exact ⟨F g, hmap, rfl⟩
  refine ⟨F g, hmapFun, ?_⟩
  intro hxyg
  have hval : (g : E n → ℂ) x = (g : E n → ℂ) y := by
    simpa only [F, BoundedContinuousFunction.coe_toContinuousMapStarₐ] using hxyg
  have hexp :
      Complex.exp (-(x i : ℝ) : ℂ) =
        Complex.exp (-(y i : ℝ) : ℂ) := by
    simpa [g, phiBCF_coe] using hval
  have hx :
      Complex.exp (-(x i : ℝ) : ℂ) =
        (Real.exp (-(x i : ℝ)) : ℂ) := by
    rw [← Complex.ofReal_neg]
    exact (Complex.ofReal_exp (-(x i : ℝ))).symm
  have hy :
      Complex.exp (-(y i : ℝ) : ℂ) =
        (Real.exp (-(y i : ℝ)) : ℂ) := by
    rw [← Complex.ofReal_neg]
    exact (Complex.ofReal_exp (-(y i : ℝ))).symm
  have hreal_cast :
      (Real.exp (-(x i : ℝ)) : ℂ) =
        (Real.exp (-(y i : ℝ)) : ℂ) :=
    hx.symm.trans (hexp.trans hy)
  have hreal :
      Real.exp (-(x i : ℝ)) = Real.exp (-(y i : ℝ)) :=
    Complex.ofReal_injective hreal_cast
  have hneg : -(x i : ℝ) = -(y i : ℝ) :=
    Real.exp_injective hreal
  have hcoord_real : (x i : ℝ) = (y i : ℝ) :=
    neg_injective hneg
  have hcoord_nn : x i = y i :=
    NNReal.coe_injective hcoord_real
  exact hi hcoord_nn

/-- Laplace-transform equality implies equality of finite measures on `E n`.
This is a Layer-2 uniqueness theorem, not the project's Theorem B. -/
theorem laplaceTransform_ext
    (n : ℕ) (P Q : Measure (E n))
    [IsFiniteMeasure P] [IsFiniteMeasure Q]
    (hLaplace : ∀ t : E n,
      laplaceTransform n P t = laplaceTransform n Q t) :
    P = Q := by
  letI : PolishSpace (E n) := inferInstance
  letI : BorelSpace (E n) := inferInstance
  have hLaplace_R129 :
      ∀ t : Fin n → ℝ≥0,
        ∫ x, Complex.exp
          (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂P =
        ∫ x, Complex.exp
          (-(∑ i : Fin n, ((t i : ℝ) * (x i : ℝ) : ℂ))) ∂Q :=
    (laplaceTransform_eq_R129 n P Q).mp hLaplace
  have hS_integrals :
      ∀ g : E n →ᵇ ℂ, g ∈ S.{0} n →
        ∫ x, (g : E n → ℂ) x ∂P =
        ∫ x, (g : E n → ℂ) x ∂Q :=
    expSubalgebra_integral_eq n P Q inferInstance inferInstance hLaplace_R129
  exact MeasureTheory.ext_of_forall_mem_subalgebra_integral_eq_of_polish
    (E := E n) (P := P) (P' := Q) (A := S.{0} n)
    (S_separatesPoints n) hS_integrals

/-! ================================================================
  Layer-3, Round 138: abstract pushforward Laplace interface.

  The source space is arbitrary and only carries a measurable space.
  The map Phi is abstract; this section does not import PrimeGaps186 and
  does not instantiate Phi with fragmentBandMasses.
================================================================ -/

section Layer3Pushforward

variable {α : Type*} [MeasurableSpace α]

/-- The Laplace kernel is measurable in its space variable. -/
theorem laplaceKernel_measurable (n : ℕ) (t : E n) :
    Measurable (fun y : E n => laplaceKernel n t y) :=
  (laplaceKernel_continuous n t).measurable

/-- The pulled-back kernel is measurable, and hence almost-everywhere
measurable, on the source measurable space. -/
theorem laplaceKernel_comp_measurable
    (n : ℕ) (Phi : α → E n) (hPhi : Measurable Phi) (t : E n) :
    Measurable (fun x => laplaceKernel n t (Phi x)) :=
  (laplaceKernel_measurable n t).comp hPhi

theorem laplaceKernel_comp_aemeasurable
    (n : ℕ) (P : Measure α) (Phi : α → E n)
    (hPhi : Measurable Phi) (t : E n) :
    AEMeasurable (fun x => laplaceKernel n t (Phi x)) P :=
  (laplaceKernel_comp_measurable n Phi hPhi t).aemeasurable

/-- Pulling the pointwise Laplace kernel back along a measurable map preserves
integrability. The finite-measure instance on `Measure.map Phi P` is supplied
by `Measure.isFiniteMeasure_map`; the change-of-variables integrability theorem
is `integrable_map_measure`. -/
theorem laplaceKernel_comp_integrable
    (n : ℕ) (P : Measure α) [IsFiniteMeasure P]
    (Phi : α → E n) (hPhi : Measurable Phi) (t : E n) :
    Integrable (fun x => laplaceKernel n t (Phi x)) P := by
  letI : IsFiniteMeasure (Measure.map Phi P) := inferInstance
  have hKernel :
      Integrable (fun y : E n => laplaceKernel n t y) (Measure.map Phi P) :=
    laplaceKernel_integrable n (Measure.map Phi P) t
  exact (integrable_map_measure hKernel.aestronglyMeasurable
    hPhi.aemeasurable).mp hKernel

/-- The norm of the pulled-back kernel has integral at most the finite mass
of the source measure. This makes the `L¹` bound explicit rather than merely
relying on the existence of an integrability instance. -/
theorem laplaceKernel_comp_integral_norm_le
    (n : ℕ) (P : Measure α) [IsFiniteMeasure P]
    (Phi : α → E n) (hPhi : Measurable Phi) (t : E n) :
    (∫ x, ‖laplaceKernel n t (Phi x)‖ ∂P) ≤ P.real Set.univ := by
  have hcomp := laplaceKernel_comp_integrable n P Phi hPhi t
  calc
    (∫ x, ‖laplaceKernel n t (Phi x)‖ ∂P) ≤
        ∫ x, (1 : ℝ) ∂P := by
      apply integral_mono_ae hcomp.norm (integrable_const 1)
      filter_upwards with x
      exact laplaceKernel_norm_le_one n t (Phi x)
    _ = P.real Set.univ := by
      rw [integral_const, smul_eq_mul, mul_one]

/-- Laplace transform commutes with measurable pushforward. This is the
Layer-3 change-of-variables formula for an arbitrary measurable map into `E n`.
The target integrand is AEStronglyMeasurable because it is integrable against
the finite mapped measure; the source composition is integrable by
`laplaceKernel_comp_integrable`. -/
theorem laplaceTransform_map
    (n : ℕ) (P : Measure α) [IsFiniteMeasure P]
    (Phi : α → E n) (hPhi : Measurable Phi) (t : E n) :
    laplaceTransform n (Measure.map Phi P) t =
      ∫ x, laplaceKernel n t (Phi x) ∂P := by
  unfold laplaceTransform
  exact MeasureTheory.integral_map hPhi.aemeasurable
    (laplaceKernel_integrable n (Measure.map Phi P) t).aestronglyMeasurable

/-- The total mass of a measurable pushforward is the source mass of the
preimage of the target set. In particular, the preimage of `univ` is `univ`. -/
theorem map_measure_univ
    (P : Measure α) (Phi : α → E n) (hPhi : Measurable Phi) :
    (Measure.map Phi P) Set.univ = P (Phi ⁻¹' Set.univ) := by
  exact Measure.map_apply hPhi MeasurableSet.univ

/-- A measurable pushforward of a probability measure is a probability
measure. No injectivity, surjectivity, or special property of Phi is needed. -/
theorem isProbabilityMeasure_map
    (P : Measure α) [IsProbabilityMeasure P]
    (Phi : α → E n) (hPhi : Measurable Phi) :
    IsProbabilityMeasure (Measure.map Phi P) := by
  rw [MeasureTheory.isProbabilityMeasure_iff]
  rw [Measure.map_apply hPhi MeasurableSet.univ]
  simpa using (MeasureTheory.measure_univ (μ := P))

/-- At zero, the Laplace transform of a probability measure is one. -/
theorem laplaceTransform_zero_eq_one
    (n : ℕ) (μ : Measure (E n)) [IsProbabilityMeasure μ] :
    laplaceTransform n μ 0 = 1 := by
  unfold laplaceTransform
  apply MeasureTheory.integral_eq_const
  filter_upwards with x
  simp [laplaceKernel]

/-- For a finite measure, being a probability measure is equivalent to its
Laplace transform at the zero vector being one. The reverse implication uses
`integral_const`, `measureReal_def`, and `ENNReal.toReal_eq_one_iff`. -/
theorem isProbabilityMeasure_iff_laplaceTransform_zero_eq_one
    (n : ℕ) (μ : Measure (E n)) [IsFiniteMeasure μ] :
    IsProbabilityMeasure μ ↔ laplaceTransform n μ 0 = 1 := by
  constructor
  · intro hμ
    letI : IsProbabilityMeasure μ := hμ
    exact laplaceTransform_zero_eq_one n μ
  · intro hLaplace
    rw [MeasureTheory.isProbabilityMeasure_iff]
    have hComplex : (μ.real Set.univ : ℂ) = 1 := by
      simpa [laplaceTransform, laplaceKernel, integral_const] using hLaplace
    have hReal : μ.real Set.univ = 1 := Complex.ofReal_injective hComplex
    rw [measureReal_def] at hReal
    exact (ENNReal.toReal_eq_one_iff (μ Set.univ)).mp hReal

end Layer3Pushforward
end TwinPrimeLaplace

end



/-! ================================================================
  Layer-4, Round 140: the band-mass pushforward interface.

  This section keeps the PrimeGaps186 source measure abstract.  The source
  project supplies the measurability theorem for the real-valued band map
  and the probability theorem for fragmentLaw.  Those facts enter here as
  explicit hypotheses because PrimeGaps186.lean is intentionally not imported.

  The NNReal-valued map uses the underlying nonnegative restricted mass,
  before the coercion to Real used by the source definition.
================================================================ -/

namespace TwinPrimeLaplace

section Layer4BandMasses

variable {m : ℕ}
variable (a : Fin (m + 2) → ℝ)

/-- The real-valued band-mass map, copied from PrimeGaps186.lean at
lines 1121--1123 (commit 61340d0b). -/
noncomputable def fragmentBandMasses (c : FiniteMeasure ℝ) :
    Fin (m + 1) → ℝ :=
  fun j => ((c.restrict (Set.Ioc (a j.castSucc) (a j.succ))).mass : ℝ)

/-- The same band masses before coercion to `Real`; this is the map into
`E (m + 1)` required by the Round-139 Laplace interface. -/
noncomputable def fragmentBandMassesPhi (c : FiniteMeasure ℝ) : E (m + 1) :=
  fun j => (c.restrict (Set.Ioc (a j.castSucc) (a j.succ))).mass

/-- Coercing each coordinate of the NNReal-valued map to `Real` recovers
exactly the real-valued source map. -/
theorem fragmentBandMassesPhi_coe (c : FiniteMeasure ℝ) :
    (fun j : Fin (m + 1) => (fragmentBandMassesPhi a c j : ℝ)) =
      fragmentBandMasses a c := by
  funext j
  rfl

/-- Measurability of the NNReal-valued band map follows from the source
measurability theorem for its Real-valued version.  The source theorem is
passed explicitly as `hBand`; this avoids importing the 210,637-line
PrimeGaps186 development or silently assuming its declaration is in scope. -/
theorem measurable_fragmentBandMassesPhi
    (hBand : Measurable (fragmentBandMasses a)) :
    Measurable (fragmentBandMassesPhi a) := by
  apply measurable_pi_iff.mpr
  intro j
  have hcoord :
      Measurable (fun c : FiniteMeasure ℝ => fragmentBandMasses a c j) :=
    (measurable_pi_iff.mp hBand) j
  have hnonneg :
      ∀ c : FiniteMeasure ℝ, 0 ≤ fragmentBandMasses a c j := by
    intro c
    change 0 ≤
      (((c.restrict (Set.Ioc (a j.castSucc) (a j.succ))).mass : ℝ))
    exact NNReal.coe_nonneg _
  exact hcoord.subtype_mk (h := hnonneg)

-- The actual source law is supplied abstractly at this interface boundary.
-- In the PrimeGaps186 project, `fragmentLaw_isProbabilityMeasure` is the
-- source theorem that discharges this hypothesis.
variable (fragmentLaw : ℝ → Measure (FiniteMeasure ℝ))
variable (hFragmentLaw : ∀ ζ : ℝ, IsProbabilityMeasure (fragmentLaw ζ))

/-- Push the fragment probability law forward to the vector of consecutive
band masses. -/
noncomputable def muZeta (ζ : ℝ) : Measure (E (m + 1)) :=
  Measure.map (fragmentBandMassesPhi a) (fragmentLaw ζ)

/-- The named pushforward measure is definitionally the corresponding
`Measure.map`; this equality is available by reflexivity. -/
theorem muZeta_eq (ζ : ℝ) :
    muZeta a fragmentLaw ζ =
      Measure.map (fragmentBandMassesPhi a) (fragmentLaw ζ) := rfl

/-- The band-mass pushforward is a probability measure, provided the source
fragment law is a probability measure and the source real band map is
measurable. -/
theorem isProbabilityMeasure_muZeta
    (ζ : ℝ)
    [IsProbabilityMeasure (fragmentLaw ζ)]
    (hBand : Measurable (fragmentBandMasses a)) :
    IsProbabilityMeasure (muZeta a fragmentLaw ζ) := by
  exact isProbabilityMeasure_map (n := m + 1) (P := fragmentLaw ζ)
    (Phi := fragmentBandMassesPhi a)
    (measurable_fragmentBandMassesPhi a hBand)

/-- The Laplace transform of the band-mass pushforward is the integral of
its kernel evaluated at the original fragment's band-mass vector. -/
theorem laplaceTransform_muZeta
    (ζ : ℝ) (t : E (m + 1))
    [IsProbabilityMeasure (fragmentLaw ζ)]
    (hBand : Measurable (fragmentBandMasses a)) :
    laplaceTransform (m + 1)
      (Measure.map (fragmentBandMassesPhi a) (fragmentLaw ζ)) t =
      ∫ c, laplaceKernel (m + 1) t (fragmentBandMassesPhi a c)
        ∂(fragmentLaw ζ) := by
  exact laplaceTransform_map (n := m + 1) (P := fragmentLaw ζ)
    (Phi := fragmentBandMassesPhi a)
    (measurable_fragmentBandMassesPhi a hBand) t

end Layer4BandMasses

end TwinPrimeLaplace
