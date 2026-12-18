import Mathlib

namespace PA

-- @@core
/-- All parameters (p, q, r, s) are rename-only variable letters, so the template
has no Lean parameters. -/
def Dom : Prop := True

/-- The solution set: (p, q, r, s) with p, q prime, r, s > 1, |p^r - q^s| = 1. -/
def S : Set (ℕ × ℕ × ℕ × ℕ) :=
  {x | x.1.Prime ∧ x.2.1.Prime ∧ 1 < x.2.2.1 ∧ 1 < x.2.2.2 ∧
        |((x.1 : ℤ) ^ x.2.2.1 - (x.2.1 : ℤ) ^ x.2.2.2)| = 1}

noncomputable abbrev answer : ℕ × ℕ × ℕ × ℕ := (5, 5, 5, 5)

theorem statement (h : Dom) : S.Finite ∧ (∑ᶠ x ∈ S, x) = answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p q r s : ℕ, p.Prime ∧ q.Prime ∧ 1 < r ∧ 1 < s ∧
    |((p : ℤ) ^ r - (q : ℤ) ^ s)| = 1 :=
  ⟨3, 2, 2, 3, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

end PA
