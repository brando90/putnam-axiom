import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (2019 : ℝ) ^ (-(1 : ℝ) / 2019)

def Admissible (b : Fin 2020 → ℝ) : Prop :=
  1 ≤ b 0 ∧ StrictMono b ∧ b 2019 ≤ 2019 ∧ b 2019 ≠ 0

noncomputable def polynomial (b : Fin 2020 → ℝ) : Polynomial ℂ :=
  ∑ k : Fin 2020, Polynomial.C (b k : ℂ) * Polynomial.X ^ k.val

noncomputable def meanRootDistance (b : Fin 2020 → ℝ) : ℝ :=
  ((polynomial b).roots.map (fun z : ℂ => ‖z‖)).sum / 2019

theorem statement :
    IsGreatest {M : ℝ | ∀ b : Fin 2020 → ℝ,
      Admissible b → M ≤ meanRootDistance b} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ b : Fin 2020 → ℝ, Admissible b := by
  refine ⟨fun k => 1 + (k.val : ℝ) / 2, ?_⟩
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num
  · intro i j hij
    have h : (i.val : ℝ) < (j.val : ℝ) := by exact_mod_cast hij
    dsimp
    linarith
  · norm_num
  · norm_num

end PA
