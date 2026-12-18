import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def entry (i j : Fin 100) : ℤ :=
  ((i.val : ℤ) + 1) * ((j.val : ℤ) + 1)

def determinantTerm (σ : Equiv.Perm (Fin 100)) : ℤ :=
  (Equiv.Perm.sign σ : ℤ) * ∏ i : Fin 100, entry i (σ i)

def remainder (σ : Equiv.Perm (Fin 100)) : ℕ :=
  (determinantTerm σ).natAbs % 101

noncomputable abbrev answer : ℕ := 1

theorem statement : IsGreatest (Set.range remainder) answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : (Set.range remainder).Nonempty := by
  exact ⟨remainder (Equiv.refl (Fin 100)), ⟨Equiv.refl (Fin 100), rfl⟩⟩

end PA
