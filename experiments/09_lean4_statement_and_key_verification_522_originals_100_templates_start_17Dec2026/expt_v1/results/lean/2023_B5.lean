import Mathlib

namespace PA

-- @@core
/-- `n` has the property: for every integer `m` coprime to `n` there is a permutation
`π` of `{1, …, n}` with `π(π(j)) ≡ m j (mod n)` for all `j ∈ {1, …, n}`.
`{1, …, n}` is modelled by `Fin n` via `i ↦ i + 1`. -/
def HasProp (n : ℕ) : Prop :=
  ∀ m : ℤ, Int.gcd m n = 1 →
    ∃ π : Equiv.Perm (Fin n), ∀ i : Fin n,
      (((π (π i)).val + 1 : ℕ) : ℤ) ≡ m * ((i.val + 1 : ℕ) : ℤ) [ZMOD (n : ℤ)]

/-- The positive integers with the property. -/
def Good (n : ℕ) : Prop := 0 < n ∧ HasProp n

noncomputable abbrev answer : ℕ → ℤ := fun k => 2 * (k : ℤ) ^ 2 - 4 * k + 3

/-- The sum of the first `k` positive integers with the property (`Nat.nth Good i` is the
`(i+1)`-st one) equals `answer k`, for every `k ≥ 1`. -/
theorem statement : ∀ k : ℕ, 1 ≤ k →
    (∑ i ∈ Finset.range k, ((Nat.nth Good i : ℕ) : ℤ)) = answer k := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, 1 ≤ k := ⟨1, le_refl 1⟩

end PA
