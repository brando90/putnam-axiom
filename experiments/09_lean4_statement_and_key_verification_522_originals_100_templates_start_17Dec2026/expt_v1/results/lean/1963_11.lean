import Mathlib

open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 0

theorem statement (a : ℕ → ℝ)
    (hineq : ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ, n ≤ k → k ≤ 2 * n → 0 ≤ a k ∧ a k ≤ 100 * a n)
    (hsum : Summable a) :
    Tendsto (fun n : ℕ => (n : ℝ) * a n) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℕ → ℝ,
    (∀ n : ℕ, 1 ≤ n → ∀ k : ℕ, n ≤ k → k ≤ 2 * n → 0 ≤ a k ∧ a k ≤ 100 * a n) ∧
    Summable a :=
  ⟨fun _ => 0, fun _ _ _ _ _ => by simp, summable_zero⟩

end PA
