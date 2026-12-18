import Mathlib

namespace PA

-- @@core
def T : Set (ℕ × ℕ × ℕ) :=
  {t | 0 < t.1 ∧ 0 < t.2.1 ∧ 0 < t.2.2 ∧
    t.1 < t.2.1 + t.2.2 ∧
    t.2.1 < t.1 + t.2.2 ∧
    t.2.2 < t.1 + t.2.1}

noncomputable def weight (t : ℕ × ℕ × ℕ) : ℝ :=
  (2 : ℝ) ^ t.1 / ((3 : ℝ) ^ t.2.1 * (5 : ℝ) ^ t.2.2)

noncomputable abbrev answer : ℝ := 17 / 21

theorem statement :
    Summable (fun t : T => weight t.val) ∧
      (∑' t : T, weight t.val) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ t : ℕ × ℕ × ℕ, t ∈ T := by
  exact ⟨(1, 1, 1), by norm_num [T]⟩

example : True := trivial

end PA
