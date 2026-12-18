import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable def nearestIntegerDist (x : ℝ) : ℝ :=
  sInf (Set.range (fun k : ℤ => |x - (k : ℝ)|))

noncomputable abbrev answer (n : ℕ) : ℝ := (n : ℝ)

theorem statement (n : ℕ) (hn : 0 < n) :
    (∑ m ∈ Finset.Icc 1 (6 * n - 1),
      min (nearestIntegerDist ((m : ℝ) / (6 * (n : ℝ))))
          (nearestIntegerDist ((m : ℝ) / (3 * (n : ℝ))))) = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, by norm_num⟩

end PA
