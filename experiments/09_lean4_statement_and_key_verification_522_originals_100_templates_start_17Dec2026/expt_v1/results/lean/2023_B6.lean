import Mathlib

namespace PA

-- @@core
noncomputable def s (n : ℕ) (i j : Fin n) : ℕ :=
  Nat.card {p : ℕ × ℕ //
    p.1 * (i.val + 1) + p.2 * (j.val + 1) = n}

noncomputable def S (n : ℕ) : Matrix (Fin n) (Fin n) ℤ :=
  fun i j => (s n i j : ℤ)

noncomputable abbrev answer (n : ℕ) : ℤ :=
  (-1 : ℤ) ^ ((n + 1) / 2 - 1) * 2 * (((n + 1) / 2 : ℕ) : ℤ)

theorem statement (n : ℕ) (hn : 0 < n) :
    Matrix.det (S n) = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, by decide⟩

end PA
