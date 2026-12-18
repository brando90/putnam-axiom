import Mathlib

open Filter Topology
open scoped BigOperators

namespace PA

-- @@core

noncomputable abbrev answer (a : ℝ) : ℝ :=
  Real.exp (a + 1) / (Real.exp 1 - 1)

theorem statement (a : ℝ) (ha : 0 < a) :
    Tendsto
      (fun n : ℕ =>
        ∑ s ∈ Finset.Icc (1 : ℕ) n,
          ((a + (s : ℝ)) / (n : ℝ)) ^ n)
      atTop (𝓝 (answer a)) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a : ℝ, 0 < a := ⟨1, one_pos⟩

end PA
