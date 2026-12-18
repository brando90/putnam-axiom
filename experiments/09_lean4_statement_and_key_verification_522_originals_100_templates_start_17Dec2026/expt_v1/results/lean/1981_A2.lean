import Mathlib

namespace PA

-- @@core
abbrev Square := Fin 8 × Fin 8

def Adjacent (p q : Square) : Prop :=
  p ≠ q ∧ Nat.dist p.1.val q.1.val ≤ 1 ∧ Nat.dist p.2.val q.2.val ≤ 1

def label (f : Square ≃ Fin 64) (p : Square) : ℝ :=
  (f p).val + 1

def IsCGap (g : ℝ) : Prop :=
  ∀ f : Square ≃ Fin 64, ∃ p q : Square,
    Adjacent p q ∧ g ≤ |label f p - label f q|

noncomputable abbrev answer : ℝ := 9

theorem statement : IsGreatest {g : ℝ | IsCGap g} answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ f : Square ≃ Fin 64, True := by
  exact ⟨finProdFinEquiv, trivial⟩

end PA
