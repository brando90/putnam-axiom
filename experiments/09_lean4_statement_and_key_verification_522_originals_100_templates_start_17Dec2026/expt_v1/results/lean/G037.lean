import Mathlib
open Filter Topology

namespace PA

-- @@core
/-- The key: the limit of k(x)/x. All template parameters are rename-only letters. -/
noncomputable abbrev answer : ℝ := 0

/-- No numeric parameters: every generator parameter only renames a letter. -/
def Dom : Prop := True

/-- k(x) = number of indices n with a n ≤ x (sequence indexed from 0; the shift is irrelevant). -/
theorem statement (h : Dom) :
    ∀ a : ℕ → ℕ, StrictMono a → (∀ n, 0 < a n) →
      Summable (fun n => (1 : ℝ) / (a n : ℝ)) →
      Tendsto (fun x : ℝ => (Set.ncard {n : ℕ | (a n : ℝ) ≤ x} : ℝ) / x) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom ∧ ∃ a : ℕ → ℕ, StrictMono a ∧ (∀ n, 0 < a n) ∧
    Summable (fun n => (1 : ℝ) / (a n : ℝ)) := by
  refine ⟨trivial, fun n => 2 ^ n, fun i j hij => Nat.pow_lt_pow_right (by norm_num) hij, fun n => by positivity, ?_⟩
  have := summable_geometric_two
  convert this using 1
  funext n
  push_cast
  rw [one_div_pow]

end PA
