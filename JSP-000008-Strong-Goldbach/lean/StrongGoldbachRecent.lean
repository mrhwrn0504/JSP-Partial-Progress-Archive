import Std

namespace StrongGoldbachRecent

/-- The three-class parity detector used on a support where Ω ∈ {1,2,3}. -/
theorem omega_three_class_detector (j : Nat) (hLower : 1 ≤ j) (hUpper : j ≤ 3) :
    (if j = 1 then (1 : Int) else 0) =
      ((1 - (-1 : Int) ^ j) / 2) - (if j = 3 then (1 : Int) else 0) := by
  cases j with
  | zero => simp at hLower
  | succ j =>
    cases j with
    | zero => decide
    | succ j =>
      cases j with
      | zero => decide
      | succ j =>
        cases j with
        | zero => decide
        | succ j => simp_all

/-- An abstract square-divisor-zero function vanishes on a row whose two
parameters share the same square divisor. -/
theorem row_vanishes_from_common_square
    (mu : Int → Int)
    (hSquareZero : ∀ x p : Int, p ≠ 0 → p ^ 2 ∣ x → mu x = 0)
    (N m k p : Int) (hp : p ≠ 0)
    (hN : p ^ 2 ∣ N) (hm : p ^ 2 ∣ m) :
    mu (N - m * k) = 0 := by
  apply hSquareZero (N - m * k) p hp
  rcases hN with ⟨a, ha⟩
  rcases hm with ⟨b, hb⟩
  refine ⟨a - b * k, ?_⟩
  rw [ha, hb]
  simp [Int.mul_sub, Int.mul_assoc]

#print axioms omega_three_class_detector
#print axioms row_vanishes_from_common_square

end StrongGoldbachRecent
