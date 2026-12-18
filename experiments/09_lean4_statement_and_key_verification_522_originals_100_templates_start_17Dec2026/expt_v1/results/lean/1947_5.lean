import Mathlib

open Filter

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 3

theorem statement
    (a b c : ℕ → ℝ)
    (ha : 0 < a 1) (hb : 0 < b 1) (hc : 0 < c 1)
    (hsum : a 1 + b 1 + c 1 = 1)
    (ha_rec : ∀ n : ℕ, 1 ≤ n → a (n + 1) = a n ^ 2 + 2 * b n * c n)
    (hb_rec : ∀ n : ℕ, 1 ≤ n → b (n + 1) = b n ^ 2 + 2 * c n * a n)
    (hc_rec : ∀ n : ℕ, 1 ≤ n → c (n + 1) = c n ^ 2 + 2 * a n * b n) :
    Tendsto a atTop (nhds answer) ∧
    Tendsto b atTop (nhds answer) ∧
    Tendsto c atTop (nhds answer) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ a b c : ℕ → ℝ,
      0 < a 1 ∧ 0 < b 1 ∧ 0 < c 1 ∧
      a 1 + b 1 + c 1 = 1 ∧
      (∀ n : ℕ, 1 ≤ n → a (n + 1) = a n ^ 2 + 2 * b n * c n) ∧
      (∀ n : ℕ, 1 ≤ n → b (n + 1) = b n ^ 2 + 2 * c n * a n) ∧
      (∀ n : ℕ, 1 ≤ n → c (n + 1) = c n ^ 2 + 2 * a n * b n) := by
  refine ⟨fun _ => 1 / 3, fun _ => 1 / 3, fun _ => 1 / 3,
    ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · change 0 < (1 / 3 : ℝ)
    norm_num
  · change 0 < (1 / 3 : ℝ)
    norm_num
  · change 0 < (1 / 3 : ℝ)
    norm_num
  · change (1 / 3 : ℝ) + 1 / 3 + 1 / 3 = 1
    norm_num
  · intro n _
    change (1 / 3 : ℝ) = (1 / 3) ^ 2 + 2 * (1 / 3) * (1 / 3)
    norm_num
  · intro n _
    change (1 / 3 : ℝ) = (1 / 3) ^ 2 + 2 * (1 / 3) * (1 / 3)
    norm_num
  · intro n _
    change (1 / 3 : ℝ) = (1 / 3) ^ 2 + 2 * (1 / 3) * (1 / 3)
    norm_num

end PA
