import Mathlib
open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 0

/-- `a` is a strictly increasing sequence of positive integers (indexed from 0),
`∑ 1/a_n` converges, and `k(x) = #{n | a_n ≤ x}`. Then `k(x)/x → answer` as `x → ∞`. -/
theorem statement (a : ℕ → ℕ) (ha_mono : StrictMono a) (ha_pos : ∀ n, 0 < a n)
    (ha_sum : Summable (fun n => (1 : ℝ) / (a n : ℝ))) :
    Tendsto (fun x : ℝ => (Nat.card {n : ℕ | (a n : ℝ) ≤ x} : ℝ) / x) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℕ → ℕ, StrictMono a ∧ (∀ n, 0 < a n) ∧
    Summable (fun n => (1 : ℝ) / (a n : ℝ)) := by
  refine ⟨fun n => 2 ^ n, ?_, ?_, ?_⟩
  · intro m n h; exact Nat.pow_lt_pow_right (by norm_num) h
  · intro n; positivity
  · refine summable_geometric_two.congr ?_
    intro n
    push_cast
    exact one_div_pow (2 : ℝ) n

end PA
