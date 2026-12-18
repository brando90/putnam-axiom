import Mathlib

open Polynomial
open scoped Classical

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 4

noncomputable def P : Polynomial ℂ :=
  (X : Polynomial ℂ) ^ 6 + C (6 : ℂ) * (X : Polynomial ℂ) + C (10 : ℂ)

def inSecondQuadrant (z : ℂ) : Prop :=
  z.re < 0 ∧ 0 < z.im

def inThirdQuadrant (z : ℂ) : Prop :=
  z.re < 0 ∧ z.im < 0

theorem statement :
    Multiset.card (Multiset.filter inSecondQuadrant P.roots) +
      Multiset.card (Multiset.filter inThirdQuadrant P.roots) =
    answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
