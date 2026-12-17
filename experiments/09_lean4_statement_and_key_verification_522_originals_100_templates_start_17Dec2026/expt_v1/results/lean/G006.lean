import Mathlib

open Set

namespace PA

-- @@core

/-- Points of ℝ³ (as `Fin 3 → ℝ`) satisfying x⁴ - x² = y⁴ - y² = z⁴ - z². -/
def Locus : Set (Fin 3 → ℝ) :=
  {p | p 0 ^ 4 - p 0 ^ 2 = p 1 ^ 4 - p 1 ^ 2 ∧ p 1 ^ 4 - p 1 ^ 2 = p 2 ^ 4 - p 2 ^ 2}

/-- A straight line in ℝ³. -/
def IsLine (S : Set (Fin 3 → ℝ)) : Prop :=
  ∃ a v : Fin 3 → ℝ, v ≠ 0 ∧ S = {p | ∃ t : ℝ, p = a + t • v}

/-- A nondegenerate ellipse in ℝ³ (circles count as ellipses): c + cos θ • u + sin θ • w
with u, w linearly independent. -/
def IsEllipse (S : Set (Fin 3 → ℝ)) : Prop :=
  ∃ c u w : Fin 3 → ℝ, LinearIndependent ℝ ![u, w] ∧
    S = {p | ∃ θ : ℝ, p = c + Real.cos θ • u + Real.sin θ • w}

/-- The locus is exactly the union of `n` distinct lines and `m` distinct ellipses. -/
def Decomp (n m : ℕ) : Prop :=
  ∃ (ℓ : Fin n → Set (Fin 3 → ℝ)) (e : Fin m → Set (Fin 3 → ℝ)),
    Function.Injective ℓ ∧ Function.Injective e ∧
    (∀ i, IsLine (ℓ i)) ∧ (∀ j, IsEllipse (e j)) ∧
    Locus = (⋃ i, ℓ i) ∪ (⋃ j, e j)

/-- All template parameters (the letters m, n) are rename-only. -/
def Dom : Prop := True

noncomputable abbrev answer : ℕ := 10

theorem statement (h : Dom) :
    (∃ n m : ℕ, Decomp n m) ∧ ∀ n m : ℕ, Decomp n m → m + n = answer := by
  sorry

-- @@nonvac

theorem nonvacuity : Dom := trivial

end PA
