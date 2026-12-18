import Mathlib

namespace PA

-- @@core
/-- Stored key: `p^2 + p`. -/
noncomputable abbrev answer (p : ℕ) : ℕ := p ^ 2 + p

/-- Matrices `[[a, b], [c, d]]` are encoded as `(a, b, c, d)`. Each entry is in `{0, …, p-1}`,
with `a + d ≡ 1 (mod p)` and `ad - bc ≡ 0 (mod p)`. The congruences are taken over `ℤ`
so that subtraction is exact. -/
theorem statement (p : ℕ) (hp : p.Prime) :
    Set.ncard {m : ℕ × ℕ × ℕ × ℕ |
      m.1 < p ∧ m.2.1 < p ∧ m.2.2.1 < p ∧ m.2.2.2 < p ∧
      ((m.1 : ℤ) + (m.2.2.2 : ℤ) ≡ 1 [ZMOD (p : ℤ)]) ∧
      ((m.1 : ℤ) * (m.2.2.2 : ℤ) - (m.2.1 : ℤ) * (m.2.2.1 : ℤ) ≡ 0 [ZMOD (p : ℤ)])}
      = answer p := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, p.Prime := ⟨2, Nat.prime_two⟩

end PA
