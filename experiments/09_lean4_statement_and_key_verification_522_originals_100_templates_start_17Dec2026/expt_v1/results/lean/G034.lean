import Mathlib

open Finset

namespace PA

-- @@core

/-- Template G034 (1968 B5). The only meaningful parameter is the prime `p`.
`J` is only a name for the set, so it is not a Lean parameter.
A matrix [[a, b], [c, d]] is encoded as the tuple (a, b, c, d), with entries in {0, …, p-1}.
The congruences are taken over ℤ, so `a*d - b*c` does not truncate. -/
def Jset (p : ℕ) : Finset (ℕ × ℕ × ℕ × ℕ) :=
  (range p ×ˢ range p ×ˢ range p ×ˢ range p).filter
    (fun x => ((x.1 : ℤ) + (x.2.2.2 : ℤ) ≡ 1 [ZMOD (p : ℤ)]) ∧
      ((x.1 : ℤ) * (x.2.2.2 : ℤ) - (x.2.1 : ℤ) * (x.2.2.1 : ℤ) ≡ 0 [ZMOD (p : ℤ)]))

/-- The key as a closed form in the parameter `p`. -/
def answer (p : ℕ) : ℕ := p ^ 2 + p

/-- Domain: `p` is prime. -/
def Dom (p : ℕ) : Prop := Nat.Prime p

theorem statement (p : ℕ) (h : Dom p) : (Jset p).card = answer p := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, Dom p := ⟨2, Nat.prime_two⟩
