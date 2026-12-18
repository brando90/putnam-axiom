import Mathlib

open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 0

theorem statement :
    ∀ f : ℝ → ℝ, Continuous f →
      (∀ ε : ℝ, 0 < ε → Tendsto (fun n : ℕ => f ((n : ℝ) * ε)) atTop (𝓝 0)) →
      Tendsto f atTop (𝓝 answer) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ f : ℝ → ℝ, Continuous f ∧
      ∀ ε : ℝ, 0 < ε → Tendsto (fun n : ℕ => f ((n : ℝ) * ε)) atTop (𝓝 0) :=
  ⟨fun _ => 0, continuous_const, fun _ _ => tendsto_const_nhds⟩

end PA
