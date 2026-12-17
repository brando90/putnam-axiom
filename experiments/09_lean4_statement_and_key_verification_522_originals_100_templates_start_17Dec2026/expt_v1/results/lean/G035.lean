import Mathlib

namespace PA

-- @@core
def Dom : Prop := True

noncomputable abbrev answer : ℕ → ℝ :=
  fun (n : ℕ) => (-1 : ℝ) ^ ((n : ℤ) - 1) * ((n : ℝ) - 1) * (2 : ℝ) ^ ((n : ℤ) - 2)

noncomputable def D_mat (n : ℕ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.of (fun i j : Fin n => |((i.val + 1 : ℕ) : ℝ) - ((j.val + 1 : ℕ) : ℝ)|)

noncomputable def D (n : ℕ) : ℝ :=
  Matrix.det (D_mat n)

theorem statement (h : Dom) (n : ℕ) (hn : 1 ≤ n) :
    D n = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom ∧ 1 ≤ n :=
  ⟨2, ⟨trivial, Nat.le_succ 1⟩⟩

end PA
