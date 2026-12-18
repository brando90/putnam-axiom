import Mathlib

namespace PA

-- @@core
noncomputable abbrev varA (n : ℕ) (i : Fin n) : MvPolynomial (Option (Fin n)) ℝ :=
  MvPolynomial.X (some i)

noncomputable abbrev varK (n : ℕ) : MvPolynomial (Option (Fin n)) ℝ :=
  MvPolynomial.X (none : Option (Fin n))

noncomputable def probMatrix (n : ℕ) :
    Matrix (Fin n) (Fin n) (MvPolynomial (Option (Fin n)) ℝ) :=
  Matrix.of fun (i j : Fin n) =>
    if i = j then (varA n i) ^ 2 + varK n else varA n i * varA n j

noncomputable abbrev answer : (n : ℕ) → MvPolynomial (Option (Fin n)) ℝ :=
  fun (n : ℕ) => varK n + (∑ i : Fin n, (varA n i) ^ 2)

theorem statement (n : ℕ) (hn : 1 ≤ n) :
    ((varK n) ^ (n - 1) ∣ (probMatrix n).det) ∧
    (∀ q : MvPolynomial (Option (Fin n)) ℝ,
      (probMatrix n).det = (varK n) ^ (n - 1) * q ↔ q = answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 1 ≤ n :=
  ⟨1, Nat.le_refl 1⟩

end PA
