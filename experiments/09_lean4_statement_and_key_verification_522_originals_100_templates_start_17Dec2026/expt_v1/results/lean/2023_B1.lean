import Mathlib

namespace PA

-- @@core
abbrev Configuration (m n : ℕ) := Finset (Fin m × Fin n)

-- Fin coordinates (i,j) represent the source squares (i+1,j+1).
def initial (m n : ℕ) : Configuration m n :=
  Finset.univ.filter (fun p => p.1.val + 1 < m ∧ p.2.val + 1 < n)

def legalMove (m n : ℕ) (s t : Configuration m n) : Prop :=
  ∃ i i' : Fin m, ∃ j j' : Fin n,
    i'.val = i.val + 1 ∧ j'.val = j.val + 1 ∧
    (i, j) ∈ s ∧
    (i', j) ∉ s ∧ (i, j') ∉ s ∧ (i', j') ∉ s ∧
    t = insert (i', j') (s.erase (i, j))

def reachable (m n : ℕ) : Set (Configuration m n) :=
  {s | Relation.ReflTransGen (legalMove m n) (initial m n) s}

noncomputable abbrev answer (m n : ℕ) : ℕ :=
  Nat.choose (m + n - 2) (m - 1)

theorem statement (m n : ℕ) (hm : 0 < m) (hn : 0 < n) :
    (reachable m n).Finite ∧ (reachable m n).ncard = answer m n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ m n : ℕ, 0 < m ∧ 0 < n := by
  exact ⟨1, 1, by decide, by decide⟩

end PA
