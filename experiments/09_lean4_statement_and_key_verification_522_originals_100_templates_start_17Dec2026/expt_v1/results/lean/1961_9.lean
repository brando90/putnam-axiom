import Mathlib

open MeasureTheory Set

namespace PA

-- @@core

/-- Stored reference key: (1 - α/β)^2 as a function of the inputs α, β. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ := fun α β => (1 - α / β) ^ 2

/-- Two points x, y are chosen independently and uniformly on [0, β]. So (x, y) is uniform on the
square [0, β]², and the probability that |x - y| ≥ α is the area of the favourable region
divided by β². -/
theorem statement (α β : ℝ) (hα : 0 < α) (hαβ : α < β) :
    (volume {p : ℝ × ℝ | p ∈ Icc (0 : ℝ) β ×ˢ Icc (0 : ℝ) β ∧ α ≤ |p.1 - p.2|}).toReal / β ^ 2
      = answer α β := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ α β : ℝ, 0 < α ∧ α < β :=
  ⟨1, 2, by norm_num, by norm_num⟩

end PA
