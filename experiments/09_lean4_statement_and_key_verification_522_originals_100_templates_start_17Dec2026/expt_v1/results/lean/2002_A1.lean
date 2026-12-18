import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (k n : ℕ) : ℝ :=
  (-(k : ℝ)) ^ n * (Nat.factorial n : ℝ)

def IsNumerator (k n : ℕ) (P : Polynomial ℝ) : Prop :=
  ∀ x : ℝ, x ^ k - 1 ≠ 0 →
    iteratedDeriv n (fun t : ℝ => 1 / (t ^ k - 1)) x =
      P.eval x / (x ^ k - 1) ^ (n + 1)

theorem statement (k n : ℕ) (hk : 0 < k) (P : Polynomial ℝ)
    (hP : IsNumerator k n P) :
    P.eval 1 = answer k n := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (k n : ℕ) (P : Polynomial ℝ), 0 < k ∧ IsNumerator k n P := by
  refine ⟨1, 0, 1, by norm_num, ?_⟩
  intro x hx
  simp [iteratedDeriv_zero]

end PA
