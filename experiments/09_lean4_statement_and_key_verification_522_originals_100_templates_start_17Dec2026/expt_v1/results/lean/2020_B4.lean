import Mathlib
open scoped BigOperators

namespace PA

-- @@core
def V (n : ℕ) : Set (Fin (2 * n + 1) → ℤ) :=
  {v | v 0 = 0 ∧ v (Fin.last (2 * n)) = 0 ∧
    ∀ j : Fin (2 * n), |v j.succ - v j.castSucc| = 1}

noncomputable def q (n : ℕ) (v : Fin (2 * n + 1) → ℤ) : ℝ :=
  1 + ∑ j ∈ (Finset.univ.filter
    (fun j : Fin (2 * n + 1) => 0 < j.val ∧ j.val < 2 * n)),
      (3 : ℝ) ^ (v j)

noncomputable def M (n : ℕ) : ℝ :=
  (∑ᶠ v : {v // v ∈ V n}, (q n v.val)⁻¹) /
    (Nat.card {v // v ∈ V n} : ℝ)

noncomputable abbrev answer : ℝ := 1 / 4040

theorem statement :
    (V 2020).Finite ∧ (V 2020).Nonempty ∧ M 2020 = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
