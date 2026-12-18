import Mathlib

namespace PA

-- @@core
def rect (a b w h : ℝ) : Set (ℝ × ℝ) :=
  {p | a ≤ p.1 ∧ p.1 ≤ a + w ∧ b ≤ p.2 ∧ p.2 ≤ b + h}

def IsTile (t : Set (ℝ × ℝ)) : Prop :=
  ∃ a b : ℝ,
    t = rect a b 2 2 ∨
    ∃ i j : Fin 2,
      t = {p | ∃ u v : Fin 2,
        (u ≠ i ∨ v ≠ j) ∧
        p ∈ rect (a + (u.val : ℝ)) (b + (v.val : ℝ)) 1 1}

def Tiling (m n : ℤ) (k : ℕ) : Prop :=
  ∃ t : Fin k → Set (ℝ × ℝ),
    (∀ i, IsTile (t i)) ∧
    (∀ i, t i ⊆ rect 0 0 (2 * (m : ℝ) - 1) (2 * (n : ℝ) - 1)) ∧
    (∀ i j, i ≠ j → Disjoint (interior (t i)) (interior (t j))) ∧
    (⋃ i, t i) = rect 0 0 (2 * (m : ℝ) - 1) (2 * (n : ℝ) - 1)

noncomputable abbrev answer (m n : ℤ) : ℤ := m * n

theorem statement (m n : ℤ) (hm : 4 ≤ m) (hn : 4 ≤ n) :
    IsLeast {z : ℤ | ∃ k : ℕ, (k : ℤ) = z ∧ Tiling m n k}
      (answer m n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ m n : ℤ, 4 ≤ m ∧ 4 ≤ n := by
  exact ⟨4, 4, le_rfl, le_rfl⟩

end PA
