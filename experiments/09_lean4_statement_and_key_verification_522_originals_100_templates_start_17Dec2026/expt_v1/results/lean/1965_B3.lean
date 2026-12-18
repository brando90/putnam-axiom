import Mathlib

namespace PA

-- @@core
/-- Right triangles with integer legs `a ≤ b`, hypotenuse `c`, area = 2 · perimeter. -/
def triangles : Set (ℕ × ℕ × ℕ) :=
  {t | 0 < t.1 ∧ 0 < t.2.1 ∧ 0 < t.2.2 ∧ t.1 ≤ t.2.1 ∧
       t.1 ^ 2 + t.2.1 ^ 2 = t.2.2 ^ 2 ∧
       ((t.1 * t.2.1 : ℕ) : ℚ) / 2 = 2 * ((t.1 + t.2.1 + t.2.2 : ℕ) : ℚ)}

noncomputable abbrev answer : ℕ := 198

theorem statement :
    triangles.Finite ∧ (∑ᶠ t ∈ triangles, (t.1 + t.2.1 + t.2.2)) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℕ, 0 < a ∧ 0 < b ∧ 0 < c ∧ a ≤ b ∧
    a ^ 2 + b ^ 2 = c ^ 2 ∧
    ((a * b : ℕ) : ℚ) / 2 = 2 * ((a + b + c : ℕ) : ℚ) :=
  ⟨12, 16, 20, by norm_num⟩

end PA
