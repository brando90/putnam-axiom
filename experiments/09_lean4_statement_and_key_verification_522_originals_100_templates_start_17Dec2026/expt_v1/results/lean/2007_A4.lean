import Mathlib
open Polynomial

namespace PA

-- @@core
-- Positive decimal repunits, embedded in the real numbers.
def IsRepunit (x : ℝ) : Prop :=
  ∃ m : ℕ, 0 < m ∧ 9 * x + 1 = (10 : ℝ) ^ m

noncomputable abbrev answer : Polynomial ℝ := C 10 * X + C 1

def Qualifies (f : Polynomial ℝ) : Prop :=
  (∀ x : ℝ, IsRepunit x → IsRepunit (f.eval x)) ∧
  f.eval 1 = 11 ∧ f.eval 11 = 111

theorem statement : ∀ f : Polynomial ℝ, Qualifies f ↔ f = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : Polynomial ℝ, Qualifies f := by
  refine ⟨C 10 * X + C 1, ?_⟩
  refine ⟨?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨m, hm, hx⟩ := hx
    refine ⟨m + 1, by omega, ?_⟩
    simp only [eval_add, eval_mul, eval_C, eval_X]
    rw [pow_succ]
    nlinarith [hx]
  · norm_num
  · norm_num

end PA
