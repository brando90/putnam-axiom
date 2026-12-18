import Mathlib

namespace PA

-- @@core
def IsNeighbor {n : ℕ} (p q : Fin n → ℤ) : Prop :=
  ∃ i : Fin n, |p i - q i| = 1 ∧ ∀ j : Fin n, j ≠ i → p j = q j

def IsValidSet {n : ℕ} (S : Set (Fin n → ℤ)) : Prop :=
  (∀ p : Fin n → ℤ, p ∈ S → ∀ q : Fin n → ℤ, IsNeighbor p q → q ∉ S) ∧
  (∀ p : Fin n → ℤ, p ∉ S → ∃! q, IsNeighbor p q ∧ q ∈ S)

def ValidDim (n : ℕ) : Prop :=
  1 ≤ n ∧ ∃ S : Set (Fin n → ℤ), IsValidSet S

def IsFirstKValid (k : ℕ) (T : Finset ℕ) : Prop :=
  T.card = k ∧
  (∀ n : ℕ, n ∈ T → ValidDim n) ∧
  (∀ n : ℕ, n ∈ T → ∀ m : ℕ, ValidDim m → m < n → m ∈ T)

abbrev Dom : Prop := True

noncomputable abbrev answer : ℕ → ℚ :=
  fun k => (k : ℚ) * ((k : ℚ) + 1) / 2

theorem statement (h : Dom) :
    ∀ k : ℕ, 1 ≤ k →
      (∃ T : Finset ℕ, IsFirstKValid k T) ∧
      (∀ T : Finset ℕ, IsFirstKValid k T → Finset.sum T (fun n => (n : ℚ)) = answer k) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, Dom ∧ 1 ≤ k :=
  ⟨1, True.intro, Nat.le_refl 1⟩

end PA
