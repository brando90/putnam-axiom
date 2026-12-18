import Mathlib

namespace PA

-- @@core
/-- The set `P` of all products `x₁ a x₂ a ⋯ xₙ a` with `n ≥ 1` and all `xᵢ ∈ H`. -/
def Pset {G : Type} [Group G] (H : Subgroup G) (a : G) : Set G :=
  {g | ∃ l : List G, l ≠ [] ∧ (∀ x ∈ l, x ∈ H) ∧ g = (l.map (fun x => x * a)).prod}

noncomputable abbrev answer : ℕ → ℕ := fun h => 3 * h ^ 2

theorem statement (h : ℕ) (hh : 0 < h) :
    (∀ (G : Type) [Group G] (H : Subgroup G) (a : G),
        Nat.card H = h → (∀ x ∈ H, (x * a) ^ 3 = 1) → (Pset H a).Finite) ∧
    IsGreatest
      {n : ℕ | ∃ (G : Type) (_ : Group G) (H : Subgroup G) (a : G),
        Nat.card H = h ∧ (∀ x ∈ H, (x * a) ^ 3 = 1) ∧
        (Pset H a).Finite ∧ (Pset H a).ncard = n}
      (answer h) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ h : ℕ, 0 < h ∧
    ∃ (G : Type) (_ : Group G) (H : Subgroup G) (a : G),
      Nat.card H = h ∧ ∀ x ∈ H, (x * a) ^ 3 = 1 := by
  refine ⟨1, by norm_num, Multiplicative (ZMod 3), inferInstance, ⊥,
    Multiplicative.ofAdd 1, by simp, ?_⟩
  intro x hx
  rw [Subgroup.mem_bot] at hx
  subst hx
  rfl

end PA
