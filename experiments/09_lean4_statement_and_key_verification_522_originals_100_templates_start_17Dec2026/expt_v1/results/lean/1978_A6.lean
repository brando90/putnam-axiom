import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℝ :=
  2 * (n : ℝ) ^ (3 / 2 : ℝ)

noncomputable def unitPairs {n : ℕ} (p : Fin n → ℝ × ℝ) : ℕ := by
  classical
  exact (Finset.univ.filter (fun ij : Fin n × Fin n =>
    ij.1 < ij.2 ∧
      ((p ij.1).1 - (p ij.2).1) ^ 2 +
      ((p ij.1).2 - (p ij.2).2) ^ 2 = 1)).card

theorem statement :
    ∀ (n : ℕ) (p : Fin n → ℝ × ℝ), Function.Injective p →
      (unitPairs p : ℝ) ≤ answer n := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n : ℕ) (p : Fin n → ℝ × ℝ), Function.Injective p := by
  refine ⟨2, fun i => ((i.val : ℝ), 0), ?_⟩
  intro i j h
  apply Fin.ext
  have h' : (i.val : ℝ) = (j.val : ℝ) := congrArg Prod.fst h
  exact_mod_cast h'

end PA
