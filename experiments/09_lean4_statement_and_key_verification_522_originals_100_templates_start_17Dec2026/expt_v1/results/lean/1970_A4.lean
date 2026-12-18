import Mathlib

open Filter Topology

namespace PA

-- @@core

noncomputable abbrev answer : ℝ := 0

-- x n represents the source term x_{n+1}.
theorem statement (x : ℕ → ℝ)
    (h : Tendsto (fun n : ℕ => x (n + 2) - x n) atTop (𝓝 0)) :
    Tendsto
      (fun n : ℕ => (x (n + 1) - x n) / ((n : ℝ) + 2))
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ x : ℕ → ℝ,
      Tendsto (fun n : ℕ => x (n + 2) - x n) atTop (𝓝 0) := by
  refine ⟨fun _ => 0, ?_⟩
  simp only [sub_self]
  exact tendsto_const_nhds

end PA
