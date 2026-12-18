import Mathlib

namespace PA

-- @@core
/-- Sequences a_1, a_2, ... reindexed as `a 0, a 1, ...` (a (n-1) = a_n). -/
def S (p : ℕ) : Set (ℕ → ℕ) :=
  {a | ∀ n, 1 ≤ a n ∧ a n ≤ p - 1 ∧ (a n * a (n + 2)) % p = (1 + a (n + 1)) % p}

/-- The set of residues mod 5 attained by f(p) over primes p > 5. -/
def V : Set ℕ :=
  {r | ∃ p, p.Prime ∧ 5 < p ∧ (S p).ncard % 5 = r}

noncomputable abbrev answer : ℕ := 2

theorem statement :
    (∀ p, p.Prime → 5 < p → (S p).Finite) ∧ (∑ᶠ r ∈ V, r) = answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, p.Prime ∧ 5 < p := ⟨7, by norm_num, by norm_num⟩

end PA
