import Mathlib

open Set

namespace PA

-- @@core
abbrev Point := EuclideanSpace ℝ (Fin 2)

def Nondegenerate (A B C : Point) : Prop :=
  (B 0 - A 0) * (C 1 - A 1) - (B 1 - A 1) * (C 0 - A 0) ≠ 0

def triangle (A B C : Point) : Set Point :=
  convexHull ℝ {A, B, C}

noncomputable def mid (B C : Point) : Point :=
  (1 / 2 : ℝ) • (B + C)

-- Exact coverage, allowing shared boundaries but no overlapping interiors.
def Partitions (n : ℕ) (pieces : Fin n → Set Point)
    (region : Set Point) : Prop :=
  (⋃ i, pieces i) = region ∧
    ∀ i j, i ≠ j →
      Disjoint (interior (pieces i)) (interior (pieces j))

def CanReassemble (n : ℕ) (source target : Set Point) : Prop :=
  ∃ (P Q R : Fin n → Point) (move : Fin n → (Point ≃ᵢ Point)),
    (∀ i, Nondegenerate (P i) (Q i) (R i)) ∧
    Partitions n (fun i => triangle (P i) (Q i) (R i)) source ∧
    Partitions n
      (fun i => (move i) '' triangle (P i) (Q i) (R i)) target

def WorksForAll (n : ℕ) : Prop :=
  ∀ A B C : Point, Nondegenerate A B C →
    CanReassemble n
      (triangle A (mid B C) B)
      (triangle A (mid B C) C)

noncomputable abbrev answer : ℕ := 2

theorem statement : IsLeast {n : ℕ | WorksForAll n} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ A B C : Point, Nondegenerate A B C := by
  refine ⟨WithLp.toLp 2 ![0, 1], WithLp.toLp 2 ![0, 0],
    WithLp.toLp 2 ![2, 0], ?_⟩
  norm_num [Nondegenerate]

example : True := trivial

end PA
