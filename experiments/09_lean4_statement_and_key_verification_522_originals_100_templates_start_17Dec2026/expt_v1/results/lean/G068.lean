import Mathlib

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable abbrev answer : ℕ → ℝ :=
  fun n =>
    (-1 : ℝ) ^ (n - 1) /
      ((Nat.cast (Nat.factorial (n - 1)) : ℝ) * (Nat.cast (Nat.factorial n) : ℝ))

theorem statement (h : Dom) (n : ℕ) (hn : 1 ≤ n)
    (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : ∀ i j : Fin n, A i j = (1 : ℝ) / (Nat.cast (min (i.val + 1) (j.val + 1)) : ℝ)) :
    A.det = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ),
      Dom ∧ 1 ≤ n ∧
      (∀ i j : Fin n, A i j = (1 : ℝ) / (Nat.cast (min (i.val + 1) (j.val + 1)) : ℝ)) := by
  refine ⟨1, Matrix.of (fun (i j : Fin 1) => (1 : ℝ) / (Nat.cast (min (i.val + 1) (j.val + 1)) : ℝ)),
    trivial, Nat.le_refl 1, ?_⟩
  intro i j
  rfl

end PA
