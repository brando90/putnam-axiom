import Mathlib
open Polynomial

namespace PA
-- @@core
noncomputable def target (x : ℝ) : ℝ :=
  if x < -1 then -1 else if x ≤ 0 then 3 * x + 2 else -2 * x + 2

def Admissible (f g h : Polynomial ℝ) : Prop :=
  0 < f.leadingCoeff ∧ 0 < g.leadingCoeff ∧
  ∀ x : ℝ, |f.eval x| - |g.eval x| + h.eval x = target x

noncomputable abbrev answer : Polynomial ℝ := C 3 * X + C 2

theorem statement :
    {p : Polynomial ℝ | ∃ f g h : Polynomial ℝ,
      Admissible f g h ∧ p = f + g + h} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f g h : Polynomial ℝ, Admissible f g h := by
  refine ⟨C (3 / 2) * X + C (3 / 2), C (5 / 2) * X,
    -X + C (1 / 2), ?_⟩
  refine ⟨?_, ?_, ?_⟩
  · norm_num
  · norm_num
  · intro x
    simp only [eval_add, eval_mul, eval_C, eval_X, eval_neg]
    unfold target
    split_ifs with h₁ h₂
    · rw [abs_of_nonpos (by linarith : (3 : ℝ) / 2 * x + 3 / 2 ≤ 0),
        abs_of_nonpos (by linarith : (5 : ℝ) / 2 * x ≤ 0)]
      ring
    · rw [abs_of_nonneg (by linarith : 0 ≤ (3 : ℝ) / 2 * x + 3 / 2),
        abs_of_nonpos (by linarith : (5 : ℝ) / 2 * x ≤ 0)]
      ring
    · rw [abs_of_nonneg (by linarith : 0 ≤ (3 : ℝ) / 2 * x + 3 / 2),
        abs_of_nonneg (by linarith : 0 ≤ (5 : ℝ) / 2 * x)]
      ring

end PA
