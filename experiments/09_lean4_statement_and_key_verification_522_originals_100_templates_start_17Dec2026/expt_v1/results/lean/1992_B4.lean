import Mathlib

open Polynomial

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 3984

def Admissible (p : Polynomial ℝ) : Prop :=
  p ≠ 0 ∧ p.natDegree < 1992 ∧ IsCoprime p (X ^ 3 - X)

def PossibleDegree (n : ℕ) : Prop :=
  ∃ p f g : Polynomial ℝ,
    Admissible p ∧ g ≠ 0 ∧ f.natDegree = n ∧
      ∀ x : ℝ, x ^ 3 - x ≠ 0 → g.eval x ≠ 0 →
        iteratedDeriv 1992 (fun t : ℝ => p.eval t / (t ^ 3 - t)) x =
          f.eval x / g.eval x

theorem statement : IsLeast {n : ℕ | PossibleDegree n} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : Polynomial ℝ, Admissible p := by
  refine ⟨1, ?_⟩
  norm_num [Admissible]
  exact isCoprime_one_left

example : True := trivial

end PA
