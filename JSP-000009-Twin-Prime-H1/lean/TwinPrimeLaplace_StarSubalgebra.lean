/-
  TwinPrimeLaplace_StarSubalgebra.lean — CANDIDATE FILE, UNCOMPILED.
  Assembled from Twin Prime Round 105 (ChatGPT third dialog, 2026-11-21).
  Local copy of the dialog's R105 text: the carrier definition SCarrier and
  the multiplicative-closure candidate proof S_mul_mem only. NOT a complete
  StarSubalgebra construction (add_mem', algebraMap_mem', star_mem',
  adjoin two-way inclusion and the membership representation theorem are
  still missing). Does NOT claim to compile or to prove Theorem B.

  Depends on TwinPrimeLaplace_Coercion.lean (v4): E, phiBCF, expMonomialBCF.

  Unverified API names used below (need #check in the locked environment):
  - Finset.prod_mul_distrib (used in expMonomialBCF_mul's simp call;
    Jett verified it exists at Algebra/BigOperators/Group/Finset/Basic.lean:310
    in the locked commit, R88 — but its exact applicable form/direction in
    this simp call is uncompiled).
  - smul_mul_smul_comm (used in S_mul_mem's termwise step; signature and
    BCF instance applicability uncompiled).
  - Finset.sum_product (used in the final calc step; direction: it rewrites
    the RHS product-sum into the double sum, closing by rfl — uncompiled).
  - Finset.sum_mul, Finset.mul_sum (first calc step; post-rewrite target
    shape uncompiled).
-/

import Mathlib

noncomputable section

namespace TwinPrimeLaplace

variable {n : ℕ}

/-- The carrier of the finite monomial ℂ-linear-combination set S.
    Keeps an arbitrary finite index type α (no Finset.image dedup). -/
def SCarrier (n : ℕ) : Set (E n →ᵇ ℂ) :=
  {f | ∃ (α : Type*) (_ : Fintype α) (s : Finset α) (c : α → ℂ) (k : α → Fin n → ℕ),
    f = ∑ a ∈ s, c a • expMonomialBCF n (k a)}

/-- Monomial multiplication: Mₖ * M_ℓ = M_{k+ℓ} (candidate proof). -/
theorem expMonomialBCF_mul (n : ℕ) (k l : Fin n → ℕ) :
    expMonomialBCF n k * expMonomialBCF n l = expMonomialBCF n (k + l) := by
  classical
  ext x
  simp [expMonomialBCF, Finset.prod_mul_distrib, pow_add]

/-- Multiplicative closure of SCarrier (candidate proof). -/
theorem S_mul_mem (n : ℕ) {f g : E n →ᵇ ℂ} (hf : f ∈ SCarrier n) (hg : g ∈ SCarrier n) :
    f * g ∈ SCarrier n := by
  classical
  rcases hf with ⟨α, instα, s, c, k, hf⟩
  rcases hg with ⟨β, instβ, t, d, l, hg⟩
  letI := instα
  letI := instβ
  subst f
  subst g
  refine ⟨α × β, inferInstance, s.product t, (fun p => c p.1 * d p.2),
    (fun p => k p.1 + l p.2), ?_⟩
  calc (∑ a ∈ s, c a • expMonomialBCF n (k a)) * (∑ b ∈ t, d b • expMonomialBCF n (l b))
      = ∑ a ∈ s, ∑ b ∈ t, ((c a • expMonomialBCF n (k a)) * (d b • expMonomialBCF n (l b))) := by
        simp only [Finset.sum_mul, Finset.mul_sum]
    _ = ∑ a ∈ s, ∑ b ∈ t, ((c a * d b) • expMonomialBCF n (k a + l b)) := by
        apply Finset.sum_congr rfl
        intro a ha
        apply Finset.sum_congr rfl
        intro b hb
        rw [smul_mul_smul_comm, expMonomialBCF_mul]
    _ = ∑ p ∈ s.product t, ((c p.1 * d p.2) • expMonomialBCF n (k p.1 + l p.2)) := by
        rw [Finset.sum_product]

/-- Additive closure of SCarrier (candidate proof, R106). -/
theorem S_add_mem (n : ℕ) {f g : E n →ᵇ ℂ} (hf : f ∈ SCarrier n) (hg : g ∈ SCarrier n) :
    f + g ∈ SCarrier n := by
  classical
  rcases hf with ⟨α, hα, s, c, k, hf⟩
  rcases hg with ⟨β, hβ, t, d, l, hg⟩
  letI := hα
  letI := hβ
  let γ := Sum α β
  let C : γ → ℂ := fun p => match p with
    | Sum.inl a => c a
    | Sum.inr b => d b
  let K : γ → Fin n → ℕ := fun p => match p with
    | Sum.inl a => k a
    | Sum.inr b => l b
  let u : Finset γ := s.map (Embedding.inl : α ↪ γ) ∪ t.map (Embedding.inr : β ↪ γ)
  refine ⟨γ, inferInstance, u, C, K, ?_⟩
  -- Target: f + g = ∑ p ∈ u, C p • expMonomialBCF n (K p).
  -- Route (uncompiled): Finset.disjoint_left for disjointness of the two
  -- mapped finsets, Finset.sum_union to split, Finset.sum_map to restore.
  sorry

/-- The algebra map lands in SCarrier (candidate proof, R106). -/
theorem S_algebraMap_mem (n : ℕ) (z : ℂ) : algebraMap ℂ (E n →ᵇ ℂ) z ∈ SCarrier n := by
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
    rw [smul_apply]
    rw [hM₀]
    simp
  let α := PUnit
  let s : Finset α := {PUnit.unit}
  let c : α → ℂ := fun _ => z
  let k : α → Fin n → ℕ := fun _ => k₀
  refine ⟨α, inferInstance, s, c, k, ?_⟩
  -- Target: algebraMap ℂ (E n →ᵇ ℂ) z = ∑ a ∈ {PUnit.unit}, c a • expMonomialBCF n (k a).
  -- Route (uncompiled): hconst, Finset.sum_singleton, hM₀.
  sorry

/-- Generator star invariance (candidate proof, R107).
    NOTE: the `change` step needs the BCF star pointwise unfolding
    (star f) x = star (f x), which is NOT in Bounded/Basic.lean
    (grep: no "star" in that file) — locate the Star instance / star_apply
    lemma for BCF first. Complex.conj_ofReal IS verified:
    Data/Complex/Basic.lean:474, `theorem conj_ofReal (r : ℝ) : conj (r : ℂ) = r`. -/
theorem phiBCF_star (n : ℕ) (i : Fin n) : star (phiBCF n i) = phiBCF n i := by
  apply BoundedContinuousFunction.ext
  intro x
  change star (Complex.exp (-(x i : ℝ) : ℂ)) = _
  rw [← Complex.ofReal_exp]
  rw [Complex.conj_ofReal]
  rw [Complex.ofReal_exp]

/-- Monomial star invariance (candidate proof, R107; deliberately avoids
    unverified star_prod / star_pow names, proves pointwise). -/
theorem expMonomialBCF_star (n : ℕ) (k : Fin n → ℕ) :
    star (expMonomialBCF n k) = expMonomialBCF n k := by
  apply BoundedContinuousFunction.ext
  intro x
  simp only [expMonomialBCF, prod_apply, pow_apply]
  simp_rw [phiBCF_star]
  simp

/-- Star closure of SCarrier (candidate proof, R107).
    map_sum / star_smul exact forms on BCF unverified; final rfl depends
    on the two finite-sum expressions being definitionally identical. -/
theorem S_star_mem (n : ℕ) {f : E n →ᵇ ℂ} (hf : f ∈ SCarrier n) :
    star f ∈ SCarrier n := by
  classical
  rcases hf with ⟨α, hα, s, c, k, hf⟩
  letI := hα
  subst f
  refine ⟨α, inferInstance, s, (fun a => star (c a)), k, ?_⟩
  simp only [map_sum]
  simp only [star_smul]
  simp_rw [expMonomialBCF_star]
  rfl

/-- BCF star pointwise equation, rewritten with the verified API (R109).
    BoundedContinuousFunction.star_apply, Star.lean:67, proved by rfl. -/
theorem BCF_star_apply (n : ℕ) (f : E n →ᵇ ℂ) (x : E n) :
    (star f) x = star (f x) := by
  exact BoundedContinuousFunction.star_apply f x

/-- Generator membership in SCarrier (candidate proof, R109–R110).
    k := Pi.single i 1; hk : expMonomialBCF n k = phiBCF n i, proved
    branch by branch with the verified Finset.prod_eq_single signature
    (Basic.lean:355–356: h₀ ∀ b ∈ s, b ≠ a → f b = 1; h₁ a ∉ s → f a = 1). -/
theorem phiBCF_mem_SCarrier (n : ℕ) (i : Fin n) : phiBCF n i ∈ SCarrier n := by
  classical
  let k : Fin n → ℕ := Pi.single i 1
  have hk_same : k i = 1 := by simp [k, Pi.single_eq_same]
  have hk_ne : ∀ j : Fin n, j ≠ i → k j = 0 := by
    intro j hji
    simp [k, Pi.single_eq_of_ne (Ne.symm hji)]
  have hmain : (phiBCF n i) ^ k i = phiBCF n i := by rw [hk_same, pow_one]
  have hzero : ∀ j ∈ Finset.univ, j ≠ i → (phiBCF n j) ^ k j = 1 := by
    intro j _ hji
    rw [hk_ne j hji, pow_zero]
  have hnot : i ∉ Finset.univ → (phiBCF n i) ^ k i = 1 := by
    intro hi
    exact (hi (Finset.mem_univ i)).elim
  have hk : expMonomialBCF n k = phiBCF n i := by
    calc expMonomialBCF n k
        = ∏ j : Fin n, (phiBCF n j) ^ k j := by unfold expMonomialBCF
      _ = (phiBCF n i) ^ k i := Finset.prod_eq_single i hzero hnot
      _ = phiBCF n i := hmain
  refine ⟨PUnit, inferInstance, {PUnit.unit}, (fun _ => (1 : ℂ)), (fun _ => k), ?_⟩
  simp [hk]

/-- One direction of the two-way inclusion (candidate proof, R110).
    Branch structure matches the verified adjoin_induction (:513–520). -/
theorem adjoin_subset_S (n : ℕ) :
    StarSubalgebra.adjoin ℂ (Set.range (phiBCF n)) ≤ S n := by
  intro f hf
  induction hf using StarSubalgebra.adjoin_induction with
  | mem x hx =>
      rcases hx with ⟨i, rfl⟩
      exact phiBCF_mem_SCarrier n i
  | algebraMap z => exact S_algebraMap_mem n z
  | add x y hx hy => exact S_add_mem n hx hy
  | mul x y hx hy => exact S_mul_mem n hx hy
  | star x hx => exact S_star_mem n hx

/-- Monomial membership in the generated subalgebra (candidate proof, R111).
    subset_adjoin / Finset.prod_mem / pow_mem namespaces and signatures
    NOT individually verified in the locked commit. -/
theorem expMonomialBCF_mem_adjoin (n : ℕ) (k : Fin n → ℕ) :
    expMonomialBCF n k ∈ StarSubalgebra.adjoin ℂ (Set.range (phiBCF n)) := by
  classical
  unfold expMonomialBCF
  apply Finset.prod_mem
  intro i _
  have hgen : phiBCF n i ∈ StarSubalgebra.adjoin ℂ (Set.range (phiBCF n)) := by
    apply subset_adjoin
    exact ⟨i, rfl⟩
  exact pow_mem hgen (k i)

/-- The other direction of the two-way inclusion (candidate proof, R111).
    Finset.sum_mem / smul_mem applicable signatures need compile confirmation. -/
theorem S_subset_adjoin (n : ℕ) :
    S n ≤ StarSubalgebra.adjoin ℂ (Set.range (phiBCF n)) := by
  intro f hf
  change f ∈ SCarrier n at hf
  rcases hf with ⟨α, hα, s, c, k, rfl⟩
  letI := hα
  apply Finset.sum_mem
  intro a _
  apply smul_mem
  exact expMonomialBCF_mem_adjoin n (k a)

end TwinPrimeLaplace

end
