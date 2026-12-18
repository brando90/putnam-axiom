import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- The stored reference key. -/
noncomputable abbrev answer : ℝ := 0

/-- `u k` (indexed from `k = 0`, equivalent to the problem's `k = 1, 2, …`) is a sequence of
positive integers with `∑ 1/u_k < ∞`; `V n` is the number of indices `k` with `u k ≤ n`.
Then `V n / n → answer`. -/
theorem statement (u : ℕ → ℕ) (hpos : ∀ k, 0 < u k)
    (hsum : Summable (fun k => (1 : ℝ) / (u k : ℝ))) :
    Tendsto (fun n : ℕ => (Nat.card {k : ℕ | u k ≤ n} : ℝ) / (n : ℝ)) atTop (𝓝 answer) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ u : ℕ → ℕ, (∀ k, 0 < u k) ∧
    Summable (fun k => (1 : ℝ) / (u k : ℝ)) := by
  refine ⟨fun k => 2 ^ k, fun k => by positivity, ?_⟩
  have h := summable_geometric_two
  convert h using 1
  funext k
  simp [Nat.cast_pow, one_div, inv_pow]

end PA
