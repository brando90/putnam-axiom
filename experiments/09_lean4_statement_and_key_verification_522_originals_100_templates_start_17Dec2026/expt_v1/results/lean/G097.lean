import Mathlib

namespace PA

-- @@core
/-- Initial configuration: coins on all squares (i,j) with 1 ≤ i ≤ m-1, 1 ≤ j ≤ n-1. -/
def init (m n : ℕ) : Finset (ℕ × ℕ) :=
  Finset.Icc 1 (m - 1) ×ˢ Finset.Icc 1 (n - 1)

/-- A legal move from configuration `C` to configuration `D`. -/
def legalMove (m n : ℕ) (C D : Finset (ℕ × ℕ)) : Prop :=
  ∃ i j : ℕ, (i, j) ∈ C ∧ 1 ≤ i ∧ i ≤ m - 1 ∧ 1 ≤ j ∧ j ≤ n - 1 ∧
    (i + 1, j) ∉ C ∧ (i, j + 1) ∉ C ∧ (i + 1, j + 1) ∉ C ∧
    D = insert (i + 1, j + 1) (C.erase (i, j))

/-- Configurations reachable by a (possibly empty) sequence of legal moves. -/
def reachable (m n : ℕ) : Set (Finset (ℕ × ℕ)) :=
  {C | Relation.ReflTransGen (legalMove m n) (init m n) C}

noncomputable abbrev answer (m n : ℕ) : ℕ := Nat.choose (m + n - 2) (m - 1)

/-- All template parameters are variable letters (rename-only); the problem's inputs
are the grid sizes, positive integers. -/
def Dom (m n : ℕ) : Prop := 1 ≤ m ∧ 1 ≤ n

theorem statement (m n : ℕ) (h : Dom m n) :
    (reachable m n).Finite ∧ (reachable m n).ncard = answer m n := by sorry

-- @@nonvac
theorem nonvacuity : ∃ m n : ℕ, Dom m n := ⟨1, 1, by norm_num [Dom]⟩

end PA
