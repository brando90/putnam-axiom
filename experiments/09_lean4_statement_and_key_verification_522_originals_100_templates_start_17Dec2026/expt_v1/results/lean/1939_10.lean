import Mathlib

namespace PA

-- @@core
noncomputable def a (n : ℕ) : ℝ :=
  ((n : ℝ) ^ 2 + 1) * (3 : ℝ) ^ n

noncomputable abbrev answer : ℝ → ℝ :=
  fun x => (1 - 3 * x + 18 * x ^ 2) / (1 - 3 * x) ^ 3 - 19 / 27

theorem statement (x : ℝ) (hx : Summable (fun n : ℕ => a n * x ^ n)) :
    (∃ p q r : ℝ, ∀ n : ℕ, a n + p * a (n + 1) + q * a (n + 2) + r * a (n + 3) = 0) ∧
    ∀ p q r : ℝ,
      (∀ n : ℕ, a n + p * a (n + 1) + q * a (n + 2) + r * a (n + 3) = 0) →
      (∑' n : ℕ, a n * x ^ n) + p + q + r = answer x := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ x : ℝ, Summable (fun n : ℕ => a n * x ^ n) := by
  have h : HasSum (fun n : ℕ => a n * (0 : ℝ) ^ n) (a 0 * (0 : ℝ) ^ 0) :=
    hasSum_single 0 fun n hn => by
      cases n with
      | zero => exact False.elim (hn rfl)
      | succ k => simp
  exact ⟨0, h.summable⟩

end PA
