import Mathlib

open Finset

namespace PA

-- @@core
abbrev Distribution := Fin 2010 → ℕ

def LegalMove (a b : Distribution) : Prop :=
  ∃ i j : Fin 2010, i ≠ j ∧ i.val + 1 ≤ a i ∧
    b = fun k =>
      if k = i then a k - (i.val + 1)
      else if k = j then a k + (i.val + 1)
      else a k

def Works (n : ℕ) : Prop :=
  0 < n ∧ ∀ a : Distribution,
    (∑ i, a i) = 2010 * n →
      Relation.ReflTransGen LegalMove a (fun _ => n)

noncomputable abbrev answer : ℕ := 1005

theorem statement : IsLeast {n : ℕ | Works n} answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ (n : ℕ) (a : Distribution),
    0 < n ∧ (∑ i, a i) = 2010 * n := by
  refine ⟨1, fun _ => 1, by decide, ?_⟩
  simp

end PA
