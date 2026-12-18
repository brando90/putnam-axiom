import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable def theta (m : ℤ) : ℂ :=
  Complex.exp (2 * (Real.pi : ℂ) * Complex.I / (2 * (m : ℂ)))

noncomputable abbrev answer (m : ℤ) : Polynomial ℤ :=
  ∑ j ∈ Finset.range (((m - 1) / 2).toNat + 1),
    (Polynomial.X : Polynomial ℤ) ^ (2 * j)

theorem statement (m : ℤ) (hm : Odd m) (hm_gt : 1 < m) :
    (1 - theta m)⁻¹ =
      Polynomial.eval₂ (Int.castRingHom ℂ) (theta m) (answer m) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ m : ℤ, Odd m ∧ 1 < m := by
  refine ⟨3, ⟨1, ?_⟩, ?_⟩ <;> norm_num

end PA
