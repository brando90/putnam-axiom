import Mathlib

open Filter

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable abbrev answer : ℝ := 0

theorem statement
    (h : Dom)
    (x : ℕ → ℝ)
    (hx : Tendsto (fun n : ℕ => x n - x (n - 2)) atTop (nhds 0)) :
    Tendsto (fun n : ℕ => (x n - x (n - 1)) / (n : ℝ)) atTop (nhds answer) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ x : ℕ → ℝ, Dom ∧ Tendsto (fun n : ℕ => x n - x (n - 2)) atTop (nhds 0) := by
  refine ⟨fun _ => 0, True.intro, ?_⟩
  change Tendsto (fun _ : ℕ => (0 : ℝ) - 0) atTop (nhds 0)
  simp only [sub_self]
  exact tendsto_const_nhds

end PA
