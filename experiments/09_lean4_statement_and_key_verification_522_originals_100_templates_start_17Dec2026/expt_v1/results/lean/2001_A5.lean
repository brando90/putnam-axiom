import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 26

def IsSolution (a n : ℕ) : Prop :=
  0 < a ∧ 0 < n ∧ (a : ℤ) ^ (n + 1) - ((a : ℤ) + 1) ^ n = 2001

theorem statement :
    (∃! p : ℕ × ℕ, IsSolution p.1 p.2) ∧
    {k : ℕ | ∃ a n : ℕ, IsSolution a n ∧ a * n = k} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a n : ℕ, IsSolution a n := by
  refine ⟨13, 2, ?_⟩
  norm_num [IsSolution]

example : True := trivial

end PA
