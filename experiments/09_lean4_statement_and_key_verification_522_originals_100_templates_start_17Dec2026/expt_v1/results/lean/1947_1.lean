import Mathlib
open Filter Topology
namespace PA
-- @@core
noncomputable abbrev answer : ℝ := 1

theorem statement (a : ℕ → ℝ) (h : ∀ n ≥ 1, (2 - a n) * a (n + 1) = 1) :
    Tendsto a atTop (𝓝 answer) := by sorry
-- @@nonvac
theorem nonvacuity : ∃ a : ℕ → ℝ, ∀ n ≥ 1, (2 - a n) * a (n + 1) = 1 :=
  ⟨fun _ => 1, fun _ _ => by norm_num⟩
end PA
