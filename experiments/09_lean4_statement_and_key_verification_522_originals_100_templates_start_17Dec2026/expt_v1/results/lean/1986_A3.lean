import Mathlib

namespace PA

-- @@core
noncomputable def arccot (t : ℝ) : ℝ := Real.pi / 2 - Real.arctan t

theorem arccot_spec (t : ℝ) (ht : 0 ≤ t) :
    0 < arccot t ∧ arccot t ≤ Real.pi / 2 ∧
      Real.cos (arccot t) / Real.sin (arccot t) = t := by
  refine ⟨sub_pos.mpr (Real.arctan_lt_pi_div_two t), ?_, ?_⟩
  · dsimp [arccot]
    linarith [Real.arctan_nonneg.mpr ht]
  · simp only [arccot, Real.cos_pi_div_two_sub, Real.sin_pi_div_two_sub,
      ← Real.tan_eq_sin_div_cos, Real.tan_arctan]

noncomputable abbrev answer : ℝ := Real.pi / 2

theorem statement :
    HasSum (fun n : ℕ => arccot ((n : ℝ) ^ 2 + (n : ℝ) + 1)) answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
