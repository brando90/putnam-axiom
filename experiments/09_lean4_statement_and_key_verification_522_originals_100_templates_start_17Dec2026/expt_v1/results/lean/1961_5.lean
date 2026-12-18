import Mathlib

namespace PA

-- @@core
/-- `Σ` is a nonempty family of subsets of `Ω = Fin n` closed under unions,
intersections and complements. -/
def IsClosedFamily (n : ℕ) (S : Finset (Finset (Fin n))) : Prop :=
  S.Nonempty ∧
  (∀ A ∈ S, ∀ B ∈ S, A ∪ B ∈ S) ∧
  (∀ A ∈ S, ∀ B ∈ S, A ∩ B ∈ S) ∧
  (∀ A ∈ S, Finset.univ \ A ∈ S)

/-- The set of possible values of `k = |Σ|`. -/
def possibleK (n : ℕ) : Set ℕ :=
  {k | ∃ S : Finset (Finset (Fin n)), IsClosedFamily n S ∧ S.card = k}

noncomputable abbrev answer : ℕ := 62

theorem statement (n : ℕ) (hn2 : 2 < n) (hn5 : 5 ≤ n) :
    possibleK n = {k | ∃ p : ℕ, 1 ≤ p ∧ p ≤ n ∧ k = 2 ^ p} ∧
    ∃ f : Fin 5 → ℕ, StrictMono f ∧ (∀ i, f i ∈ possibleK n) ∧
      (∀ k ∈ possibleK n, (∃ i, f i = k) ∨ ∀ i, f i < k) ∧
      ∑ i, f i = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 < n ∧ 5 ≤ n := ⟨5, by norm_num, by norm_num⟩

end PA
