import Mathlib

open MeasureTheory

namespace PrimeGap186

theorem infinitePi_lintegral_firstN_sum52
    (ν : Measure ℝ)
    [IsProbabilityMeasure ν]
    (n : ℕ) :
    ∫⁻ x : ℕ → ℝ,
      ∑ i : Fin n, (x i.val).toNNReal
      ∂Measure.infinitePi (fun _ : ℕ => ν)
    =
    (n : ℝ≥0∞) *
      ∫⁻ u : ℝ, (u.toNNReal : ℝ≥0∞) ∂ν := by

  classical

  let f : ℝ → ℝ≥0∞ :=
    fun u => (u.toNNReal : ℝ≥0∞)

  have hf : Measurable f := by
    dsimp [f]
    fun_prop

  have hcoord (i : Fin n) :
      MeasurePreserving
        (fun x : ℕ → ℝ => x i.val)
        (Measure.infinitePi (fun _ : ℕ => ν))
        ν := by
    exact measurePreserving_eval_infinitePi
      (fun _ : ℕ => ν) i.val

  have hsum :
      ∫⁻ x : ℕ → ℝ,
        ∑ i : Fin n, f (x i.val)
        ∂Measure.infinitePi (fun _ : ℕ => ν)
      =
      ∑ i : Fin n,
        ∫⁻ x : ℕ → ℝ,
          f (x i.val)
          ∂Measure.infinitePi (fun _ : ℕ => ν) := by
    simpa using
      (lintegral_finsetSum
        (μ := Measure.infinitePi (fun _ : ℕ => ν))
        (s := (Finset.univ : Finset (Fin n)))
        (f := fun i x => f (x i.val))
        (by
          intro i hi
          exact hf.comp (measurable_pi_apply i.val)))

  have hcoordinate_integral (i : Fin n) :
      ∫⁻ x : ℕ → ℝ,
        f (x i.val)
        ∂Measure.infinitePi (fun _ : ℕ => ν)
      =
      ∫⁻ u : ℝ, f u ∂ν := by
    exact (hcoord i).lintegral_comp hf

  have hresult :
      ∫⁻ x : ℕ → ℝ,
        ∑ i : Fin n, f (x i.val)
        ∂Measure.infinitePi (fun _ : ℕ => ν)
      =
      (n : ℝ≥0∞) * ∫⁻ u : ℝ, f u ∂ν := by
    calc
      _ =
        ∑ i : Fin n,
          ∫⁻ x : ℕ → ℝ,
            f (x i.val)
            ∂Measure.infinitePi (fun _ : ℕ => ν) := hsum
      _ =
        ∑ i : Fin n, ∫⁻ u : ℝ, f u ∂ν := by
          apply Finset.sum_congr rfl
          intro i hi
          exact hcoordinate_integral i
      _ = (n : ℝ≥0∞) * ∫⁻ u : ℝ, f u ∂ν := by
        simp [Finset.card_univ, nsmul_eq_mul]

  simpa [f] using hresult

end PrimeGap186
